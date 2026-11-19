#!/usr/bin/env python3
"""Export the LLM feed (llm_feed.jsonl) — the deliverable for feeding new LLM
models. Each line is a self-contained context chunk with fields:
text (self-contained), category, source.

Sources: learnings.sqlite3 (learnings) + scripts.sqlite3 (script purposes).
No training happens here — this file is the ingestion-ready feed.

Functions are importable so the test suite can exercise the real pipeline.
"""
import json
import sqlite3
from pathlib import Path

REQUIRED_FIELDS = ("text", "category", "source")


def chunk_text(kind, row):
    if kind == "learning":
        cat, stmt, source, date, conf = row
        return (f"[{cat}] {stmt} "
                f"(learned {date}; confidence {conf}; source: {source})")
    # script chunk
    path, language, purpose, project = row
    return (f"Script knowledge: {path} ({language}, project: {project}). "
            f"Purpose: {purpose}")


def export_feed(scripts_db, learnings_db, out_path):
    """Write JSONL feed. Returns number of lines written."""
    lines = []
    lcon = sqlite3.connect(learnings_db)
    for row in lcon.execute(
            "SELECT category,statement,source,learned_date,confidence FROM learnings ORDER BY id"):
        lines.append({"text": chunk_text("learning", row),
                      "category": f"learning:{row[0]}", "source": row[2]})
    lcon.close()
    scon = sqlite3.connect(scripts_db)
    for row in scon.execute(
            "SELECT path,language,purpose,project FROM scripts ORDER BY path"):
        lines.append({"text": chunk_text("script", row),
                      "category": "script:purpose", "source": row[0]})
    scon.close()
    with open(out_path, "w") as f:
        for entry in lines:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return len(lines)


def validate_feed(path):
    """Validate a JSONL feed line by line. Returns (ok_count, errors list).

    Never crashes on a corrupt line: records the error and continues."""
    ok, errors = 0, []
    with open(path) as f:
        for i, raw in enumerate(f, 1):
            line = raw.strip()
            if not line:
                errors.append(f"line {i}: empty line")
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"line {i}: invalid JSON ({e})")
                continue
            missing = [k for k in REQUIRED_FIELDS if k not in obj or not obj[k]]
            if missing:
                errors.append(f"line {i}: missing/empty fields {missing}")
                continue
            ok += 1
    return ok, errors


def main():
    base = Path.home() / "workspace" / "scripts-knowledge"
    out = base / "llm_feed.jsonl"
    n = export_feed(str(base / "scripts.sqlite3"),
                    str(base / "learnings.sqlite3"), str(out))
    ok, errors = validate_feed(str(out))
    print(f"llm_feed.jsonl: {n} lines written, {ok} valid, {len(errors)} errors")
    for e in errors[:10]:
        print("  ERR:", e)


if __name__ == "__main__":
    main()

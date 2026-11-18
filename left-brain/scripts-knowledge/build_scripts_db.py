#!/usr/bin/env python3
"""Build scripts.sqlite3 — a knowledge database of every script in the workspace.

Discovers *.py / *.sh (excluding venvs, node_modules, .git, __pycache__),
reads each file's docstring/header comments for its purpose (never guessing
blindly; unverified purposes are flagged), statically scans for inputs/outputs,
and records which project/goal area the script belongs to.

Functions are importable so the test suite can exercise the real pipeline.
"""
import ast
import json
import os
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

COPYRIGHT = "© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale."

EXCLUDE_DIRS = {"node_modules", ".git", "__pycache__", "venv", ".venv", ".venvs"}

# path fragment -> project/area label (first match wins)
PROJECT_MAP = [
    (".jarvis/contacts-dedupe", "contacts-dedupe"),
    ("contacts-build", "contacts"),
    ("contacts-enrichment", "contacts"),
    ("control-plane", "control-plane"),
    ("alpha-single-entry", "dev-lifecycle/alpha-single-entry"),
    ("apple-maintenance", "dev-lifecycle/apple-maintenance"),
    ("pdf-catalog", "dev-lifecycle/pdf-catalog"),
    ("vm-environments", "dev-lifecycle/vm-environments"),
    ("meta-data-import-to-github-and-pianomanuel-com", "meta-data-import"),
    ("monopoly-level-2", "monopoly"),
    ("release-docs", "release-docs"),
    ("social-two-way", "social-two-way"),
]


def discover(root):
    """Return sorted list of script paths (relative to root), exclusions applied."""
    root = Path(root)
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
        for fn in filenames:
            if fn.endswith(".py") or fn.endswith(".sh"):
                p = Path(dirpath) / fn
                out.append(str(p.relative_to(root)))
    return sorted(out)


def project_for(relpath):
    for frag, label in PROJECT_MAP:
        if frag in relpath:
            return label
    return "unclassified"


def _py_docstring(text):
    try:
        tree = ast.parse(text)
        doc = ast.get_docstring(tree)
        return doc.strip() if doc else None
    except (SyntaxError, ValueError):
        return None  # malformed python: handled, never crashes


def _sh_header(text):
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("#!"):
            continue
        if s.startswith("#"):
            lines.append(s.lstrip("#").strip())
        else:
            break
        if len(lines) >= 12:
            break
    return "\n".join(lines).strip() or None


def parse(path, root=None):
    """Parse one script file. Returns dict; never raises on bad input."""
    path = Path(path)
    try:
        text = path.read_text(errors="replace")
    except OSError as e:
        return {"path": str(path), "language": None, "purpose": "unreadable file",
                "inputs": [], "outputs": [], "project": "unclassified",
                "verified": 0, "note": f"read error: {e}"}
    if path.suffix == ".py":
        language = "python"
        purpose = _py_docstring(text)
    else:
        language = "shell"
        purpose = _sh_header(text)
    verified = 1 if purpose else 0
    if not purpose:
        purpose = "unverified — no readable docstring or header comment"
    inputs, outputs = extract_io(text)
    rel = str(path.relative_to(Path(root))) if root else str(path)
    return {"path": rel, "language": language, "purpose": purpose,
            "inputs": inputs, "outputs": outputs,
            "project": project_for(rel), "verified": verified, "note": ""}


def extract_io(text):
    """Static scan for input/output evidence. Heuristic, marked as such."""
    inputs, outputs = [], []
    # database / file opens (inputs)
    for m in re.finditer(r'''(?:sqlite3\.connect|open)\(\s*['"]([^'"]+)['"]''', text):
        v = m.group(1)
        if any(k in v for k in (".sqlite3", ".db", ".json", ".md", ".txt", ".csv")):
            inputs.append(v)
    for m in re.finditer(r'''glob\.glob\(\s*([^)]+)\)''', text):
        inputs.append("glob: " + m.group(1).strip()[:80])
    for tool in ("instagram-cli", "facebook-cli", "threads-cli", "device-data",
                 "hatch_gws_cli", "curl", "az "):
        if tool in text:
            inputs.append("external: " + tool.strip())
    # outputs: written files
    for m in re.finditer(r'''(?:OUT_\w+|DB|OUT_DB|OUT_SQL)\s*=\s*['"]([^'"]+)['"]''', text):
        v = m.group(1)
        if v and not v.startswith("$"):
            outputs.append(v)
    for m in re.finditer(r'''open\(\s*['"]([^'"]+)['"]\s*,\s*['"]w''', text):
        outputs.append(m.group(1))
    for m in re.finditer(r'''(?:sqlite3\.connect|to_sqlite|dump)\(\s*['"]([^'"]+\.sqlite3)['"]''', text):
        outputs.append(m.group(1))
    if "gmail +send" in text or "+send" in text:
        outputs.append("external: gmail send")
    if "openssl enc" in text:
        outputs.append("encrypted file (.enc)")
    # dedupe, keep order
    return list(dict.fromkeys(inputs)), list(dict.fromkeys(outputs))


SCHEMA = """
CREATE TABLE scripts(
  id INTEGER PRIMARY KEY,
  path TEXT UNIQUE NOT NULL,
  language TEXT,
  purpose TEXT,
  inputs_json TEXT,
  outputs_json TEXT,
  project TEXT,
  verified_flag INTEGER,
  note TEXT
);
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
"""


def build(db_path, root):
    """Full pipeline: discover -> parse -> write DB. Returns (inserted, skipped)."""
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.executescript("DROP TABLE IF EXISTS scripts; DROP TABLE IF EXISTS meta;" + SCHEMA)
    inserted = skipped = 0
    for rel in discover(root):
        rec = parse(Path(root) / rel, root=root)
        try:
            cur.execute(
                "INSERT INTO scripts(path,language,purpose,inputs_json,outputs_json,"
                "project,verified_flag,note) VALUES(?,?,?,?,?,?,?,?)",
                (rec["path"], rec["language"], rec["purpose"],
                 json.dumps(rec["inputs"]), json.dumps(rec["outputs"]),
                 rec["project"], rec["verified"], rec["note"]))
            inserted += 1
        except sqlite3.IntegrityError:
            skipped += 1  # duplicate path: idempotent, never crash
    cur.execute("INSERT INTO meta(key,value) VALUES('copyright',?)", (COPYRIGHT,))
    cur.execute("INSERT INTO meta(key,value) VALUES('built_at',?)",
                (datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),))
    cur.execute("INSERT INTO meta(key,value) VALUES('workspace_root',?)", (str(root),))
    con.commit()
    con.close()
    return inserted, skipped


def main():
    root = Path.home() / "workspace"
    out = Path.home() / "workspace" / "scripts-knowledge" / "scripts.sqlite3"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    ins, skip = build(str(out), str(root))
    print(f"scripts.sqlite3: {ins} inserted, {skip} duplicates skipped")


if __name__ == "__main__":
    main()

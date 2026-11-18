#!/usr/bin/env python3
"""Rebuild site/data/memory.json from a LOCAL markdown export of the "Robert Memoir Notes" doc.

PRIVATE DATA. memory.json must never be published to a public host; it is served only
behind the USS-NIMITZ-FURY login (hub session gate / NIMITZ_AUTH_ENABLED).

Usage:
  python3 scripts/refresh_memory.py path/to/robert-memoir-notes.md [--out site/data/memory.json]

The export is parsed by "## Era" heading and "- bullet" lines. When the parallel-life
version of the doc exists, put each bullet under "### Music & Creative" or
"### Engineering & SQA" subheadings and the column is taken from them; otherwise the
column is guessed from keywords. Entries whose source is not "memoir-notes" (e.g. the
curated Life Resume rows) are preserved. Anything matching EXCLUDE (health, medical,
financial, phone, e-mail, street addresses) is dropped and never written.
"""
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site" / "data" / "memory.json"

EXCLUDE = re.compile(
    r"\b(\d{1,5}\s+\w+(\s\w+)?\s+(st|street|ave|avenue|rd|road|dr|drive|ln|lane|blvd|ct|court|way)\b"
    r"|\d{3}[-. )]\d{3}[-.]\d{4}|@[a-z0-9-]+\.[a-z]{2,}|mri\b(?!\s*injector)|diagnos|medicat|prescri|"
    r"surgery|hospitali[sz]ed|therapy|clinical detail|pain|illness|disease|salary|income|bank|"
    r"account number|ssn|social security|mortgage|debt|credit card|net worth|drugs?\b)",
    re.I,
)
ENG = re.compile(r"\b(morse|teletype|cb radio|chemistry|sqa|v&v|qa\b|software|westinghouse|"
                 r"circuit|eaton|bryant|engineer|ham radio|device|fda|injector)", re.I)
OPEN_Q = re.compile(r"open questions", re.I)


def is_private(text: str) -> bool:
    return bool(EXCLUDE.search(text))


def parse(md: str):
    era, col, out = None, None, []
    for raw in md.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            era, col = line[3:].strip(), None
            continue
        if line.startswith("### "):
            h = line[4:].lower()
            col = "engineering" if ("engineer" in h or "sqa" in h) else "music" if "music" in h else None
            continue
        if not line.startswith("- ") or not era or OPEN_Q.search(era):
            continue
        text = line[2:].strip()
        if is_private(text):
            continue
        out.append({"era": era, "column": col or ("engineering" if ENG.search(text) else "music"),
                    "text": text, "uncertain": bool(re.search(r"\((inferred|uncertain)", text)),
                    "source": "memoir-notes"})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("export")
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    data = json.loads(Path(a.out).read_text(encoding="utf-8"))
    keep = [e for e in data["entries"] if e.get("source") != "memoir-notes"]
    new = parse(Path(a.export).read_text(encoding="utf-8"))
    for i, e in enumerate(new):
        e.setdefault("id", f"mn-{i+1:03d}"); e.setdefault("people", []); e.setdefault("places", [])
    data["entries"] = new + keep
    Path(a.out).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(data['entries'])} entries ({len(new)} from export)")


if __name__ == "__main__":
    sys.exit(main())

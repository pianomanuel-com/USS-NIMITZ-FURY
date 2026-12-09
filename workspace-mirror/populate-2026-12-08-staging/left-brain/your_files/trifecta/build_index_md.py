#!/usr/bin/env python3
"""Build database-index-2026-12-02.md + Confluence pages 02/03 from the raw JSONL."""
import json, os
from collections import Counter

TRI = os.path.expanduser("~/workspace/your_files/trifecta")
YF = os.path.expanduser("~/workspace/your_files")
recs = [json.loads(l) for l in open(f"{TRI}/db-index-raw-2026-12-02.jsonl") if l.strip()]
print(f"records: {len(recs)}")
json.dump(recs, open(f"{TRI}/db-index-raw-2026-12-02.json", "w"), indent=1)

def human(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.1f} {u}" if u != "B" else f"{n} B"
        n /= 1024

errors = [r for r in recs if "error" in r]
integ = Counter()
tot_tables = 0
tot_rows = 0
tot_bytes = 0
for r in recs:
    tot_bytes += r.get("size_bytes", 0)
    ig = r.get("integrity", "")
    integ["ok" if ig == "ok" else ("skipped-size" if str(ig).startswith("skipped") else ("error" if "error" in r else "other"))] += 1
    for t in r.get("tables", []):
        tot_tables += 1
        if isinstance(t.get("rows"), int):
            tot_rows += t["rows"]
print(f"errors/timeouts: {len(errors)}; integrity: {dict(integ)}; tables: {tot_tables}; rows: {tot_rows}; bytes: {human(tot_bytes)}")
for e in errors:
    print("  ERR:", e["path"], "->", e["error"][:120])

CORE_PATHS = {
    "combined/combined-2026-11-26-v3.db",
    "master-db/master-2026-11-22.db",
    "tts/tts-database-2026-11-22.db",
    "photos/photos-2026-11-27.db",
    "ship-inventory/ship-inventory-2026-11-27.db",
    "data/starship-public.db",
    "data/ship-data.db",
    "contacts-inventory/contacts-inventory-2026-09-29.sqlite3",
}
WS = "/home/hatch/workspace/"

def rel(p):
    return p[len(WS):] if p.startswith(WS) else p

def table_md(r):
    lines = []
    for t in r.get("tables", []):
        lines.append(f"  - {t['type']} `{t['name']}`: {t['rows']} rows")
    return "\n".join(lines) if lines else "  - (no tables)"

def entry_md(r):
    p = rel(r["path"])
    ig = r.get("integrity", r.get("error", "n/a"))
    link = " (symlink)" if r.get("is_symlink") else ""
    s = f"### {p}{link}\n- Size: {human(r.get('size_bytes', 0))} ({r.get('size_bytes', 0)} bytes)\n- Integrity: {ig}\n- Tables: {r.get('table_count', len(r.get('tables', [])))}\n"
    if "error" in r and "tables" not in r:
        s += f"- Error: {r['error']}\n"
    else:
        s += table_md(r) + "\n"
    return s

core = [r for r in recs if rel(r["path"]) in CORE_PATHS]
rest = [r for r in recs if rel(r["path"]) not in CORE_PATHS]
print(f"core: {len(core)}, rest: {len(rest)}")

summary = f"""# All-databases index — Dec 2, 2026

Indexed Dec 2, 2026 (read-only; no database was modified). Every `.db` / `.sqlite` / `.sqlite3` file under `~/workspace`, excluding `.git` and `node_modules`.

- **Files: {len(recs)}** (403 regular files + 156 symlinks to .db files)
- **Total size: {human(tot_bytes)}**
- **Total tables/views: {tot_tables}** · **total rows counted: {tot_rows:,}**
- **Integrity:** ok {integ.get('ok', 0)} · skipped (file >100 MB, full check stalls on this disk) {integ.get('skipped-size', 0)} · errors/timeouts {len(errors)}
- **V3 note:** `combined/combined-2026-11-26-v3.db` (949 MB, 1,499 tables) — integrity "ok" per the Nov 26, 2026 verification report; schema re-read live Dec 2. A full re-check stalls on this disk (folio wait; first indexer killed, retried bounded).
- **Errors/timeouts:** {len(errors)} file(s) — listed in their entries below.

## Core databases

"""
md = summary + "\n".join(entry_md(r) for r in sorted(core, key=lambda r: rel(r["path"])))
md += "\n## All other databases (by top-level directory)\n\n"
groups = {}
for r in rest:
    top = rel(r["path"]).split("/")[0]
    groups.setdefault(top, []).append(r)
for top in sorted(groups):
    md += f"\n### Directory: {top} ({len(groups[top])} files)\n\n"
    md += "\n".join(entry_md(r) for r in sorted(groups[top], key=lambda r: rel(r["path"])))
open(f"{YF}/database-index-2026-12-02.md", "w").write(md)
print("wrote database-index md:", os.path.getsize(f"{YF}/database-index-2026-12-02.md"), "bytes")

# --- Confluence page 02: core ---
p2 = ["# All-databases index — core databases (Dec 2, 2026)\n",
      f"Read-only index, Dec 2, 2026. Full index (all {len(recs)} files): \"All-databases index — archives + mirrors (Dec 2, 2026)\" and the repo file `left-brain/trifecta/database-index-2026-12-02.md`.\n",
      f"Totals: {len(recs)} files, {human(tot_bytes)}, {tot_tables} tables/views, {tot_rows:,} rows counted.\n"]
for r in sorted(core, key=lambda r: rel(r["path"])):
    p2.append(entry_md(r))
open(f"{TRI}/page-02-db-index-core.md", "w").write("\n".join(p2))
# --- Confluence page 03: archives + mirrors, one file per top dir if huge ---
p3 = ["# All-databases index — archives + mirrors (Dec 2, 2026)\n",
      f"Read-only index, Dec 2, 2026. {len(rest)} files outside the core set, grouped by top-level directory. Core databases are on \"All-databases index — core databases (Dec 2, 2026)\".\n"]
for top in sorted(groups):
    p3.append(f"\n## Directory: {top} ({len(groups[top])} files)\n")
    for r in sorted(groups[top], key=lambda r: rel(r["path"])):
        p3.append(entry_md(r))
text = "\n".join(p3)
open(f"{TRI}/page-03-db-index-archives.md", "w").write(text)
print("page-03 bytes:", len(text))

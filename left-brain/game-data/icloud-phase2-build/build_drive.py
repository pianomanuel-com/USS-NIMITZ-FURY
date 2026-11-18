#!/usr/bin/env python3
"""Build drive.sqlite3 (iCloud Phase 2, read-only mirror).

Merges the September 21 base (build/dbs/drive.db) with the September 30, 2026
live read-only capture. Metadata only: path, size, modified time, dir flag.
No file contents were ever read. No device or iCloud writes were made.
"""
import json, os, sqlite3, sys
from collections import Counter

ROOT = "/Users/pianomanuel/Library/Mobile Documents/com~apple~CloudDocs"
SNAP = ROOT + "/Documents/Documents from Sep 24, 2026 at 10.43.15 PM"
MIRROR = ROOT + "/ManuelOps-Mirror-2026-09-26"
BASE = os.path.expanduser("~/workspace/icloud-phase2/build/dbs/drive.db")
OUT = os.path.expanduser("~/workspace/game-data/icloud-phase2/drive.sqlite3")
COL = os.path.expanduser("~/workspace/icloud-phase2/collect-2026-09-30/drive")
IMPORTED_AT = "2026-09-30T04:00:00Z"  # approximate build timestamp (UTC)

def norm(p):
    p = p.replace("{S}", SNAP).replace("{M}", MIRROR)
    p = p.replace("10.43.15 PM", "10.43.15 PM").replace("1.55.37 PM", "1.55.37 PM")
    if not p.startswith("/"):
        p = ROOT + "/" + p
    return p

def load_fixture(name):
    with open(os.path.join(COL, name), encoding="utf-8") as f:
        return json.load(f)

rows = {}   # path -> (size_bytes, modified_at, is_directory)
dupes = []

src = sqlite3.connect(BASE)
base_count = 0
for path, size, mod, isdir in src.execute(
        "SELECT path,size_bytes,modified_at,is_directory FROM entries"):
    rows[path] = (size, mod, isdir)
    base_count += 1
base_log = list(src.execute("SELECT imported_at,source,row_count,note FROM import_log"))
src.close()
print(f"base rows loaded: {base_count}")

log = []  # (source, row_count, note)

def upsert(entries, source, note, replace_scopes=None):
    """Insert fixture entries. If replace_scopes is given, first delete all
    existing rows strictly under each scope dir (complete live scopes)."""
    n = 0
    if replace_scopes:
        for scope in replace_scopes:
            doomed = [p for p in rows if p.startswith(scope + "/")]
            for p in doomed:
                del rows[p]
            print(f"  replaced scope {scope[len(ROOT)+1:]}: removed {len(doomed)} stale rows")
    for e in entries:
        path = norm(e[0])
        if path in rows and rows[path] != (e[1], e[2], e[3]):
            dupes.append((source, path))
        rows[path] = (e[1], e[2], e[3])
        n += 1
    log.append((source, n, note))
    print(f"  {source}: +{n} ({note})")

def scope_dirs(entries):
    """Group fixture entries by their parent directory: each listed directory's
    contents are replaced wholesale (fixtures never contain their own scope-dir
    row, so the parent is always the scope that was completely listed)."""
    scopes = set()
    for e in entries:
        p = norm(e[0])
        scopes.add(p.rsplit("/", 1)[0])
    return sorted(scopes)

# ---- 1. purge ManuelOps-Secure-Store descendants (keep top-level dir row) ----
sec = ROOT + "/ManuelOps-Secure-Store"
purged = [p for p in rows if p.startswith(sec + "/")]
for p in purged:
    del rows[p]
print(f"purged {len(purged)} ManuelOps-Secure-Store descendant rows: {purged}")
log.append(("policy:secure-store-purge", len(purged),
            "removed all ManuelOps-Secure-Store descendants incl. contacts-encryption-key.txt; "
            "top-level directory metadata retained via live root refresh"))

# ---- 2. partial / capped scopes first (insert-only, no subtree deletion) ----
fx = load_fixture("fixtures_extracted.json")
meta = fx["_meta"]
partial_specs = [
    ("art_200", "Desktop/ART", "partial: captured 200 of live total 638"),
    ("pdfs_remarkable_200", "Desktop/PDFs from Remarkable", "partial: captured 200 of live total 474"),
    ("backup_documents_200", "ManuelOps-Backup-2026-09-12/Documents", "partial: captured 200 of live total 256"),
    ("documents_recursive_200", "Documents (recursive search)", "partial: 200 returned of 1000 scanned/matched (match_limit)"),
    ("snapshot_images_200", "snapshot/Images", "partial: captured 200 of live total 4204"),
    ("snapshot_pdfs_200", "snapshot/PDFs", "partial: captured 200 of live total 784"),
    ("snapshot_text_200", "snapshot/Text", "partial: captured 200 of live total 509"),
]
for key, label, note in partial_specs:
    upsert(fx[key], f"live:2026-09-30:capped:{key}", note + f" [{label}]")
# snapshot/Documents: fresh 2026-09-30 partial capture (200 of live total 9,427).
# The 2026-09-29 exclusion of this scope is superseded: the earlier "authoritative
# complete files.list (4 entries)" was stale cache; two independent live reads on
# 2026-09-30 (files.list total_count + files.search scanned_count) agree on 9,427.
# Complete enumeration is not obtainable: files.list has no offset argument and
# files.search caps matches at 1000. Insert-only (no subtree deletion); the 4 stale
# rows from the old capture were confirmed gone via targeted files.search.
# delete the 4 stale snapshot-Documents rows (confirmed gone 2026-09-30) BEFORE upsert
snap_doc_scope = SNAP + "/Documents"
stale_snap = [p for p in rows if p.startswith(snap_doc_scope + "/")]
for p in stale_snap:
    del rows[p]
print(f"  removed {len(stale_snap)} stale snapshot-Documents rows (confirmed gone on device)")
log.append(("policy:stale:snapshot-Documents", len(stale_snap),
            "removed stale rows under snapshot/Documents after live device confirmed "
            "the prior 4 entries no longer exist (0 matches across 9427 scanned)"))
snap_doc = load_fixture("live_snap_documents_partial.json")
assert len(snap_doc["entries"]) == 200, "snapshot Documents partial capture should hold 200 rows"
assert snap_doc["_meta"]["live_total_count"] == 9427
upsert(snap_doc["entries"], "live:2026-09-30:files.list:snapshot-Documents-partial",
       "partial: captured 200 of live total 9427 (page 1; no offset available); "
       "4 stale rows from prior capture confirmed deleted on device")

# ---- 3. root refresh (23 entries, complete) ----
root_raw = load_fixture("drive_root_2026-09-30.json")
assert root_raw["total_count"] == 23 and not root_raw["truncated"], "root listing not complete"
root_entries = [[e["path"], e["size_bytes"], e["modified_at"],
                 1 if e["is_directory"] else 0] for e in root_raw["entries"]]
assert len(root_entries) == 23
print("root entries:", ", ".join(e["path"].split("/")[-1] for e in root_raw["entries"]))
upsert(root_entries, "live:2026-09-30:files.list:root", "complete: 23/23 root entries refreshed")

# ---- 4. Desktop immediate level (123, complete) ----
desk = []
for f in ["live_desktop_top_p1.json", "live_desktop_top_p2.json", "live_desktop_top_p3.json"]:
    desk += load_fixture(f)
assert len(desk) == 123, f"Desktop immediate count {len(desk)} != 123"
# delete only immediate-level Desktop rows (deeper subtrees handled per-scope)
imm = [p for p in rows
       if p.startswith(ROOT + "/Desktop/") and "/" not in p[len(ROOT + "/Desktop/"):]]
for p in imm:
    del rows[p]
print(f"  Desktop immediate: removed {len(imm)} stale immediate rows (base had no Desktop rows)")
upsert(desk, "live:2026-09-30:files.list:Desktop",
       "complete at immediate level: 123/123; deeper subtrees replaced per complete sub-scope; "
       "unscanned subtrees absent (base had no Desktop rows)")

# ---- 5. Desktop complete sub-scopes ----
for f in ["live_desktop_sub_b1.json", "live_desktop_sub_b2.json",
          "live_desktop_sub_b3.json", "live_desktop_sub_b4.json"]:
    entries = load_fixture(f)
    scopes = scope_dirs(entries)
    upsert(entries, f"live:2026-09-30:files.list:{f}",
           f"complete sub-scopes: {', '.join(s.split('/')[-1] for s in scopes)}",
           replace_scopes=scopes)

# ---- 6. Downloads (6, complete) ----
dl = load_fixture("live_downloads.json")
assert len(dl) == 6
upsert(dl, "live:2026-09-30:files.list:Downloads", "complete: 6/6",
       replace_scopes=[ROOT + "/Downloads"])

# ---- 7. snapshot complete categories ----
# NOTE 2026-09-30 refresh: live_snap_b8.json (snapshot/Documents, 4 rows) is DELETED.
# Those 4 rows were confirmed gone on the live device (0 matches across 9427
# scanned); the scope is now a partial capture (200 of 9427) handled in section 2.
for f in ["live_snap_b5.json", "live_snap_b6a.json", "live_snap_b6b.json",
          "live_snap_b6c.json", "live_snap_b7.json"]:
    entries = load_fixture(f)
    scopes = scope_dirs(entries)
    upsert(entries, f"live:2026-09-30:files.list:{f}",
           f"complete categories: {', '.join(s.split('/')[-1] for s in scopes)}",
           replace_scopes=scopes)

# ---- 8. ManuelOps-Mirror-2026-09-26 (136, complete recursive search) ----
# 2026-09-30 refresh: the 2026-09-29 live_mirror_p1/p2/p3 fixtures are superseded
# and deleted. They contained path-mangled rows (snapshot-style {M}/Documents/...
# prefixes), not the live tree. The 34-call files.list traversal from earlier
# tonight served stale cached data (phantom README.md tree; phantom dirs
# ai/agents, ai/prompts, ai/system-prompts, apps/app-scaffold return not_found).
# Authoritative capture: files.search recursive query='*' limit=1000
# (scanned_count=136, match_count=136, truncated=false), cross-validated with
# fresh files.list on hub/server, site/favorites, ai, apps.
mir_raw = load_fixture("live_mirror_search.json")
mir = mir_raw["entries"]
assert len(mir) == 136, f"mirror count {len(mir)} != 136"
assert mir_raw["_meta"]["partial"] is False
upsert(mir, "live:2026-09-30:files.search:ManuelOps-Mirror-2026-09-26",
       "complete: 136/136 recursive (scanned_count=136, truncated=false); "
       "replaces path-mangled 2026-09-29 fixture; stale files.list traversal discarded",
       replace_scopes=[MIRROR])

# ---- 9. Manuel-Organized complete scopes ----
mo = load_fixture("live_mo_b8.json")
mo_deep = [e for e in mo if len(norm(e[0]).split("/")) > len(ROOT.split("/")) + 2]
mo_imm = [e for e in mo if len(norm(e[0]).split("/")) == len(ROOT.split("/")) + 2]
scopes = scope_dirs(mo_deep)
upsert(mo_deep, "live:2026-09-30:files.list:Manuel-Organized-subtrees",
       f"complete subtrees: {', '.join(s.split('/')[-1] for s in scopes)}; "
       "other Manuel-Organized subtrees retain Sep-21 base rows (stale)",
       replace_scopes=scopes)
# immediate-level replace
imm_mo = [p for p in rows if p.startswith(ROOT + "/Manuel-Organized/")
          and "/" not in p[len(ROOT + "/Manuel-Organized/"):]]
for p in imm_mo:
    del rows[p]
print(f"  Manuel-Organized immediate: removed {len(imm_mo)} stale immediate rows")
upsert(mo_imm, "live:2026-09-30:files.list:Manuel-Organized",
       "complete at immediate level: 16/16")

# ---- 10. Documents immediate level (2, complete) ----
doc_imm = [["Documents/CELSYS", 17, "2026-09-09T17:23:45Z", 0],
           ["Documents/Documents from Sep 24, 2026 at 10.43.15 PM", 0, "2026-09-28T18:14:53Z", 1]]
imm_d = [p for p in rows if p.startswith(ROOT + "/Documents/")
         and "/" not in p[len(ROOT + "/Documents/"):]]
for p in imm_d:
    del rows[p]
upsert(doc_imm, "live:2026-09-30:files.list:Documents",
       "complete at immediate level: 2/2 (CELSYS file + snapshot dir)")

# ---- write DB ----
if os.path.exists(OUT):
    os.remove(OUT)
db = sqlite3.connect(OUT)
db.execute("""CREATE TABLE entries(
  id INTEGER PRIMARY KEY,
  path TEXT UNIQUE,
  size_bytes INTEGER,
  modified_at TEXT,
  is_directory INTEGER)""")
db.execute("CREATE INDEX idx_entries_dir ON entries(is_directory)")
db.execute("""CREATE TABLE import_log(
  id INTEGER PRIMARY KEY, imported_at TEXT, source TEXT, row_count INTEGER, note TEXT)""")
db.executemany("INSERT INTO entries(path,size_bytes,modified_at,is_directory) VALUES(?,?,?,?)",
               [(p, s, m, d) for p, (s, m, d) in rows.items()])
for (iat, source, rc, note) in base_log:
    db.execute("INSERT INTO import_log(imported_at,source,row_count,note) VALUES(?,?,?,?)",
               (iat, source, rc, note))
for (source, rc, note) in log:
    db.execute("INSERT INTO import_log(imported_at,source,row_count,note) VALUES(?,?,?,?)",
               (IMPORTED_AT, source, rc, note))
db.commit()
n = db.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
nf = db.execute("SELECT COUNT(*) FROM entries WHERE is_directory=0").fetchone()[0]
nd = db.execute("SELECT COUNT(*) FROM entries WHERE is_directory=1").fetchone()[0]
integ = db.execute("PRAGMA integrity_check").fetchone()[0]
db.close()
os.chmod(OUT, 0o600)
print(f"wrote {OUT}: {n} entries ({nf} files, {nd} dirs), integrity={integ}")
print(f"path-upsert conflicts resolved (last-wins): {len(dupes)}")
for s, p in dupes[:10]:
    print("  dupe:", s, p[-80:])

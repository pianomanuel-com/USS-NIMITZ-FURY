#!/usr/bin/env python3
"""Build the master database off the Git trunk (local only).
Sources are all local and read-only. Copy-only inventory: paths, sizes,
sha256 (files < 4 MiB), counts. No contents, no contacts, no secrets.
"""
import hashlib
import json
import os
import re
import sqlite3
import sys

import openpyxl

WS = os.path.expanduser("~/workspace")
OUT_DIR = os.path.join(WS, "master-db")
DB_PATH = os.path.join(OUT_DIR, "master-2026-11-22.db")
STAGING = os.path.join(WS, "keeper-publish-staging")
YOUR_FILES = os.path.join(WS, "your_files")
XLSX = os.path.join(YOUR_FILES, "jira-uss-export-2026-11-04.xlsx")
STORIES_DIR = os.path.join(WS, "stories-board", "synced-2026-10-27")
DRIVE_JSONL = os.path.join(WS, "drive-reindex-2026-11-22", "INVENTORY-2026-11-22.jsonl")
DRIVE_REPORT = os.path.join(WS, "drive-reindex-2026-11-22", "REINDEX-REPORT.md")
BOOKMARKS = os.path.join(WS, "bookmarks", "bookmarks-canonical-2026-11-18.json")
SMART_LINKS = os.path.join(WS, "drive-reindex-2026-11-22", "SMART-LINKS.md")
SHIP_DB = os.path.join(WS, "data", "starship-public.db")
MAIN_COMMIT = "c433a533071b530ceb1d28f940387a22e925947c"
HASH_LIMIT = 4 * 1024 * 1024  # sha256 only for files < 4 MiB

# ---------------------------------------------------------------- classification
STRONG_TTS = re.compile(
    r"\b(tts|audio|listen|podcast|narration|floor[- ]?13|music[- ]room|two[- ]tts"
    r"|tts[- ]player|phoenix[- _]flare|trilogy|voice[- ]recorder|eve[- ]voice)\b",
    re.I,
)
TTS_EXTS = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".opus"}
BRIDGE_RE = re.compile(
    r"\b(bridges?|decks?|starships?|ships?|crews?|helms?|warps?|captains?|rooms?|floors?"
    r"|comms|communications|engineering|quarters|navigation)\b",
    re.I,
)
SURRENDER_RE = re.compile(r"\bsurrender\b", re.I)


def classify(text):
    """Return 'tts', 'bridge' or 'app' for a path / name / summary."""
    t = text or ""
    _, ext = os.path.splitext(t)
    if ext.lower() in TTS_EXTS:
        return "tts"
    if STRONG_TTS.search(t):
        return "tts"
    if BRIDGE_RE.search(t):
        return "bridge"
    if SURRENDER_RE.search(t):
        return "tts"
    return "app"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- db setup
os.makedirs(OUT_DIR, exist_ok=True)
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
con = sqlite3.connect(DB_PATH)
cur = con.cursor()

TABLE_SQL = """
CREATE TABLE IF NOT EXISTS {name} (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL,
    kind TEXT NOT NULL,
    name TEXT NOT NULL,
    detail TEXT,
    size_bytes INTEGER,
    sha256 TEXT,
    tag TEXT,
    extra TEXT
);
CREATE INDEX IF NOT EXISTS {name}_src ON {name}(source, kind);
CREATE INDEX IF NOT EXISTS {name}_tag ON {name}(tag);
"""
for t in ("trunk_app", "trunk_tts", "trunk_bridge"):
    cur.executescript(TABLE_SQL.format(name=t))
cur.execute("CREATE TABLE trunk (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
con.commit()

rows = {"app": [], "tts": [], "bridge": []}


def add(trunk, source, kind, name, detail=None, size=None, sha=None, tag=None, extra=None):
    rows[trunk].append((source, kind, name, detail, size, sha, tag, extra))


# ---------------------------------------------------------------- 1. Git trunk tree
n_hashed = 0
n_big = 0
n_links = 0
n_staging = 0
for root, dirs, files in os.walk(STAGING):
    dirs.sort()
    for fn in sorted(files):
        n_staging += 1
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, STAGING)
        if os.path.islink(p):
            n_links += 1
            add(classify(rel), "git-trunk", "symlink", rel,
                detail="symlink (target not followed)", tag=None)
            continue
        try:
            size = os.path.getsize(p)
        except OSError:
            continue
        sha = None
        if size < HASH_LIMIT:
            try:
                sha = sha256_of(p)
                n_hashed += 1
            except OSError:
                sha = None
        else:
            n_big += 1
        _, ext = os.path.splitext(fn)
        add(classify(rel), "git-trunk", "file", rel,
            detail="ext=%s" % (ext.lower() or "(none)"), size=size, sha=sha)

# ---------------------------------------------------------------- 2. Resume (life-resume drafts only)
RESUME_PATHS = [
    "resume", "resume-draft.md", "resume-dynamic", "resume-two-column",
    "resume-two-section-2026-09-20", "expanded-life-resume",
    "expanded-life-resume-pdf", "autobiography", "autobiography-draft.md",
    "photo-resume-2026-10-27", "resume-left-right-brain-2026-10-15.xlsx",
    "resume-picture-2026-09-20",
]
n_resume = 0
for rp in RESUME_PATHS:
    full = os.path.join(YOUR_FILES, rp)
    if not os.path.exists(full):
        continue
    if os.path.isfile(full):
        cands = [full]
    else:
        cands = [os.path.join(r, f) for r, _, fs in os.walk(full) for f in fs]
    for p in sorted(cands):
        if "my_resume" in os.path.basename(p).lower():
            continue  # Gulshan Nadaph's resume — never mix in
        rel = os.path.relpath(p, YOUR_FILES)
        try:
            size = os.path.getsize(p)
        except OSError:
            continue
        sha = None
        if size < HASH_LIMIT:
            try:
                sha = sha256_of(p)
            except OSError:
                sha = None
        add("app", "resume", "file", rel,
            detail="Robert's own life-resume draft material", size=size, sha=sha)
        n_resume += 1

# ---------------------------------------------------------------- 3. Jira: Nov 4 USS export (xlsx)
n_xlsx = 0
wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
ws = wb["USS Issues"]
iter_rows = ws.iter_rows(values_only=True)
header = next(iter_rows)
for row in iter_rows:
    key, summary, status, priority, created, updated, _assignee = row[:7]
    if not key:
        continue
    trunk = classify("%s %s" % (key, summary or ""))
    add(trunk, "jira-export-2026-11-04", "issue", str(key),
        detail="%s | status=%s | priority=%s | created=%s | updated=%s" % (
            summary or "", status or "", priority or "", created or "", updated or ""),
        tag=None)
    n_xlsx += 1

# ---------------------------------------------------------------- 4. Jira: stories-board synced 2026-10-27
def load_json_list(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    return d if isinstance(d, list) else []

conv = load_json_list(os.path.join(STORIES_DIR, "conversation-stories-synced-2026-10-27.json"))
n_filed = 0
for s in conv:
    number = s.get("number")
    summary = s.get("summary") or s.get("title") or ""
    labels = s.get("labels") or []
    is_draft = bool(s.get("is_draft"))
    if not is_draft:
        n_filed += 1
    trunk = classify("%s %s" % (summary, " ".join(labels)))
    add(trunk, "stories-board-2026-10-27", "story",
        "story-%s" % (number if number is not None else "?"),
        detail="%s | type=%s | status=%s | draft=%s | labels=%s" % (
            summary, s.get("type") or "", s.get("status") or "",
            is_draft, ",".join(labels)),
        tag=None)

macros = load_json_list(os.path.join(STORIES_DIR, "conversation-macros-synced-2026-10-27.json"))
for m in macros:
    trunk = classify("%s %s" % (m.get("name") or "", m.get("kind") or ""))
    add(trunk, "stories-board-2026-10-27", "macro", str(m.get("macro_id") or "?"),
        detail="%s | kind=%s | from_story=%s | status=%s" % (
            m.get("name") or "", m.get("kind") or "",
            m.get("from_story"), m.get("status") or ""))

idx = load_json_list(os.path.join(STORIES_DIR, "stories-macros-index-2026-10-27.json"))
add("app", "stories-board-2026-10-27", "registry",
    "stories-macros-index-2026-10-27.json",
    detail="%d story/macro index rows" % len(idx))
allstories = load_json_list(os.path.join(STORIES_DIR, "all-stories-v2-synced-2026-10-27.json"))
add("app", "stories-board-2026-10-27", "registry",
    "all-stories-v2-synced-2026-10-27.json",
    detail="%d entries (aggregate incl. the 601 conversation stories + PMC); "
           "not row-duplicated to avoid double-counting" % len(allstories))
add("app", "stories-board-2026-10-27", "registry",
    "SYNC-MANIFEST-2026-10-27.md",
    detail="sync manifest for the 2026-10-27 stories board export")

# Nov 17 tickets + USS-1771 (verified from notes, not re-fetched)
nov17 = [
    ("USS-1763", "P1 — Deck 13 3D (public) [BOTH]", "In Progress", "Assigned: Robert"),
    ("USS-1764", "Atlassian Organization Consolidation — Plan (2026-11-17)", "To Do",
     "Story, Unassigned, Medium | Confluence p.13697026"),
    ("USS-1765", "Jira Verification — Nov 17, 2026", "To Do",
     "Story, Unassigned, Medium | Confluence p.13729798"),
    ("USS-1766", "Meeting with Jim Radant — Nov 17, 2026 (Look-back)", "To Do",
     "Story, Unassigned, Medium | Confluence p.13860865"),
    ("USS-1767", "Ship's Log Publish — Nov 17, 2026 (Ship's Counselor)", "To Do",
     "Story, Unassigned, Medium | Confluence p.13729814 | Ship's Counselor is Jane Jetson (fictional)"),
    ("USS-1768", "Website for Jim Nov 17 — built from his ten photos", "To Do",
     "Story, Unassigned, Medium | Confluence p.13729822"),
    ("USS-1769", "Website for Jim Nov 17 — published at Robert's order.", "To Do",
     "Story, Unassigned, Medium | Confluence p.13959169"),
    ("USS-1770", "Website for Jim Nov 17 — Church and Life section added and re-shared", "To Do",
     "Story, Unassigned, Medium | Confluence p.13860877"),
    ("USS-1771", "Music Room — Daily build + Alpha (Day 1): production, creation, composition",
     "To Do", "Story, Unassigned | Team Star Ship Crew | labels music-room, daily-build, alpha"),
]
for key, summary, status, detail in nov17:
    trunk = classify(summary)
    tag = "uss-1771-music-room" if key == "USS-1771" else None
    add(trunk, "jira-nov17-plus-1771", "issue", key,
        detail="%s | status=%s | %s" % (summary, status, detail), tag=tag)

# ---------------------------------------------------------------- 5. Drive reindex
n_drive = 0
drive_mime = {}
with open(DRIVE_JSONL, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        d = json.loads(line)
        name = d.get("name") or ""
        mime = d.get("mimeType") or ""
        size = d.get("size")
        try:
            size = int(size) if size is not None else None
        except (TypeError, ValueError):
            size = None
        drive_mime[mime] = drive_mime.get(mime, 0) + 1
        trunk = classify("%s %s" % (name, mime))
        tag = None
        if mime.startswith("audio/") or name.lower().endswith((".mp3", ".wav", ".m4a")):
            tag = "tts-private"
        add(trunk, "drive-reindex-2026-11-22", "drive-entry", name,
            detail="mime=%s | drive_id=%s" % (mime, d.get("id") or ""),
            size=size, tag=tag)
        n_drive += 1
add("app", "drive-reindex-2026-11-22", "registry", "REINDEX-REPORT.md",
    detail="Google Drive reindex Nov 22: %d entries, 12 MP3s, consolidation lossless" % n_drive,
    tag="drive-reindex-2026-11-22")

# ---------------------------------------------------------------- 6. Bookmarks
with open(BOOKMARKS, encoding="utf-8") as f:
    bmarks = json.load(f)
n_bm = 0
for b in bmarks:
    title = b.get("title") or ""
    url = b.get("url") or ""
    folder = b.get("folder") or ""
    trunk = classify("%s %s %s" % (folder, title, url))
    add(trunk, "bookmarks-canonical-2026-11-18", "bookmark", url,
        detail="title=%s | folder=%s" % (title, folder))
    n_bm += 1

# ---------------------------------------------------------------- 7. Smart links (parsed from SMART-LINKS.md)
TAG_TRUNK = {
    "stories-bridge-alpha": "bridge",
    "uss-1771-music-room": "tts",
    "drive-reindex-2026-11-22": "app",
    "site-live": "bridge",
    "tts-private": "tts",
    "top-repo": "app",
}
n_links = 0
with open(SMART_LINKS, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 4 or cells[0].startswith("Tag"):
            continue
        tag = cells[0].strip("`").strip()
        target = cells[1]
        what = cells[2]
        labels = cells[3]
        add(TAG_TRUNK.get(tag, "app"), "smart-links-2026-11-22", "smart-link", tag,
            detail="%s | %s" % (what, labels), tag=tag, extra=target)
        n_links += 1

# ---------------------------------------------------------------- 8. Confluence stories page (reference only)
add("bridge", "confluence", "page",
    "Voice call 2026-11-22 — User stories (Bridge alpha)",
    detail="space USSNIMITZF, page ID 14516228, 14 stories + 3 open questions, published Nov 22, 2026",
    tag="stories-bridge-alpha",
    extra="https://pianomanuel.atlassian.net/wiki/spaces/USSNIMITZF/pages/14516228/Voice+call+2026-11-22+User+stories+Bridge+alpha")

# ---------------------------------------------------------------- 9. Ship DB (reference by table counts only)
ship_con = sqlite3.connect("file:%s?mode=ro" % SHIP_DB, uri=True)
ship_tables = [r[0] for r in ship_con.execute(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
ship_counts = {}
for t in ship_tables:
    n = ship_con.execute("SELECT COUNT(*) FROM \"%s\"" % t).fetchone()[0]
    ship_counts[t] = n
ship_con.close()
total_ship_rows = sum(ship_counts.values())
add("app", "ship-db", "database", "starship-public.db",
    detail="%d tables, %d rows total (reference only — contents not duplicated)" % (
        len(ship_tables), total_ship_rows))
for t, n in ship_counts.items():
    trunk = "tts" if t == "tts" else "app"
    add(trunk, "ship-db", "table", t,
        detail="%d rows (reference only)" % n,
        tag="tts-private" if t == "tts" else None)

# ---------------------------------------------------------------- insert + meta
for trunk, table in (("app", "trunk_app"), ("tts", "trunk_tts"), ("bridge", "trunk_bridge")):
    cur.executemany(
        "INSERT INTO %s (source, kind, name, detail, size_bytes, sha256, tag, extra) "
        "VALUES (?,?,?,?,?,?,?,?)" % table, rows[trunk])

counts = {t: len(rows[t]) for t in rows}
total = sum(counts.values())
meta = [
    ("main_trunk_repo", "pianomanuel/USS-NIMITZ-FURY"),
    ("main_commit", MAIN_COMMIT),
    ("main_verified", "2026-11-18 browser ZIP compare: 4,066 files, 0 mismatches"),
    ("built", "2026-11-22 (local only, copy-only inventory)"),
    ("structure", "MAIN trunk + 3 child trunks: app, tts, bridge (non-TTS)"),
    ("git_trunk_source", "local copy ~/workspace/keeper-publish-staging/ (read-only, no re-download)"),
    ("git_trunk_files", str(n_staging)),
    ("trunk_app_rows", str(counts["app"])),
    ("trunk_tts_rows", str(counts["tts"])),
    ("trunk_bridge_rows", str(counts["bridge"])),
    ("total_rows", str(total)),
    ("git_files_hashed_lt4mb", str(n_hashed)),
    ("git_files_over4mb_size_only", str(n_big)),
    ("git_symlinks", str(n_links)),
    ("jira_xlsx_issues", str(n_xlsx)),
    ("stories_filed_of_601", "%d of %d (is_draft=false)" % (n_filed, len(conv))),
    ("stories_macros", str(len(macros))),
    ("drive_entries", str(n_drive)),
    ("bookmarks", str(n_bm)),
    ("smart_link_tags", str(n_links)),
    ("resume_files", str(n_resume)),
    ("ship_db_rows_total", str(total_ship_rows)),
    ("exclusions", "no contact contents; no credentials/secrets/passphrases; no key material; "
                   "My_Resume.pdf (Gulshan Nadaph) excluded; ship-db referenced by counts only; "
                   "all-stories-v2 registry row only (no double-count of the 601)"),
    ("note", "LOCAL ONLY — never push this DB, or any database, to GitHub"),
]
cur.executemany("INSERT OR REPLACE INTO trunk (key, value) VALUES (?,?)",
                [(k, v) for k, v in meta if v != ""])
con.commit()

integrity = cur.execute("PRAGMA integrity_check").fetchone()[0]
ver = {t: cur.execute("SELECT COUNT(*) FROM %s" % t).fetchone()[0]
       for t in ("trunk_app", "trunk_tts", "trunk_bridge")}
con.close()

print("integrity:", integrity)
print("counts:", ver, "total:", sum(ver.values()))
print("sources: xlsx=%d filed=%d/%d macros=%d drive=%d bookmarks=%d smartlinks=%d resume=%d hashed=%d big=%d links=%d" % (
    n_xlsx, n_filed, len(conv), len(macros), n_drive, n_bm, n_links, n_resume, n_hashed, n_big, n_links))
print("ship tables:", ship_counts)
print("db bytes:", os.path.getsize(DB_PATH))

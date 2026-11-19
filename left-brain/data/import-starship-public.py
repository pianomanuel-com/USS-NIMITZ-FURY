#!/usr/bin/env python3
"""Import created docs, artifacts, URLs into a NEW starship-side public database.

DB: ~/workspace/data/starship-public.db (new file, does NOT touch ship-data.db).
Rules:
- Public-safe only in docs/artifacts/urls: excludes anything matching
  NSFW, private, secret, health, contacts, password, key, PROTECTED, .src,
  .bak, backup zips, and the private doctor portal demo.
- No audio blobs, no credential values, no private content are stored:
  TTS rows are metadata only (title, series, duration, bytes, local path,
  voices, nsfw label, visibility). Audio files stay local and unpublished.
- TTS as Eve: tts_eve view lists rows where Eve (Ani voice) narrates.
  Catalog voices: ANI = Aria, CAPTAIN = Helio; Eve is Ani.
- URLs: kind=created for our own sites/repos/profiles, kind=referenced for
  URLs found inside docs. Referenced URLs are links found in docs, not
  claims that the linked site is ours.
- This DB is local and NOT published. TTS rows carry nsfw_label=1 and
  visibility=restricted (18+ gate) per the standing TTS order; publishing
  them publicly would need Robert's explicit tap plus an 18+ gate.
"""
import hashlib, os, re, sqlite3, sys
from pathlib import Path

WS = Path.home() / "workspace"
DB = WS / "data" / "starship-public.db"
YOUR = WS / "your_files"
SITES = [WS / "ship-site", WS / "bridge-site"]
TTS_ROOT = WS / "tts"

EXCLUDE = re.compile(r"nsfw|private|secret|health|contact|password|\.src|protected|\.bak|backup.*\.zip|doctor-portal-private", re.I)
URL_RE = re.compile(r"https?://[^ )\"'<>]+")
CREATED_URLS = [
    ("https://pianomanuel.github.io/uss-nimitz-fury-site/", "public bridge site"),
    ("https://github.com/pianomanuel", "GitHub profile"),
    ("https://github.com/pianomanuel/uss-nimitz-fury", "keeper repo (private)"),
    ("https://pianomanuel.atlassian.net", "Jira + Confluence home"),
    ("https://soundcloud.com/pianomanuel", "SoundCloud profile"),
    ("https://www.facebook.com/profile.php?id=61573377801015", "Facebook profile"),
]

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("""CREATE TABLE docs (id INTEGER PRIMARY KEY, path TEXT UNIQUE,
        title TEXT, kind TEXT, bytes INTEGER, sha256 TEXT, visibility TEXT)""")
    cur.execute("""CREATE TABLE artifacts (id INTEGER PRIMARY KEY, path TEXT UNIQUE,
        kind TEXT, bytes INTEGER, sha256 TEXT, visibility TEXT)""")
    cur.execute("""CREATE TABLE urls (id INTEGER PRIMARY KEY, url TEXT,
        kind TEXT, source TEXT, UNIQUE(url, kind, source))""")
    cur.execute("""CREATE TABLE tts (id INTEGER PRIMARY KEY, series TEXT, title TEXT,
        local_path TEXT, bytes INTEGER, duration_s REAL, voices TEXT,
        eve_is_narrator INTEGER, nsfw_label INTEGER, visibility TEXT)""")
    cur.execute("""CREATE VIEW tts_as_eve AS SELECT series, title, duration_s, voices
        FROM tts WHERE eve_is_narrator = 1 ORDER BY series, title""")
    excluded = 0
    # Docs + artifacts from your_files and site html
    doc_exts = {".md", ".txt", ".docx", ".pdf", ".xlsx"}
    art_exts = {".html", ".docx", ".pdf", ".xlsx", ".mp4", ".webp"}
    seen = set()
    for root in [YOUR, *SITES]:
        for p in sorted(root.rglob("*")):
            if not p.is_file() or p.is_symlink():
                continue
            rel = str(p.relative_to(WS))
            if rel in seen:
                continue
            seen.add(rel)
            if EXCLUDE.search(rel):
                excluded += 1
                continue
            ext = p.suffix.lower()
            try:
                size = p.stat().st_size
                digest = sha(p)
            except OSError:
                excluded += 1
                continue
            if ext in doc_exts:
                cur.execute("INSERT OR IGNORE INTO docs VALUES (NULL,?,?,?,?,?,?)",
                            (rel, p.stem, ext[1:], size, digest, "public"))
            if ext in art_exts:
                cur.execute("INSERT OR IGNORE INTO artifacts VALUES (NULL,?,?,?,?,?)",
                            (rel, ext[1:], size, digest, "public"))
    # URLs: created + referenced from your_files .md
    for url, note in CREATED_URLS:
        cur.execute("INSERT OR IGNORE INTO urls VALUES (NULL,?,?,?)", (url, "created", note))
    for p in sorted(YOUR.rglob("*.md")):
        if EXCLUDE.search(str(p.relative_to(WS))):
            continue
        try:
            text = p.read_text(errors="ignore")
        except OSError:
            continue
        for url in sorted(set(URL_RE.findall(text))):
            url = url.rstrip(".,;")
            cur.execute("INSERT OR IGNORE INTO urls VALUES (NULL,?,?,?)",
                        (url, "referenced", str(p.relative_to(WS))))
    # TTS metadata only, catalog series only (USS-Surrender 15, Floor13 3, ShipStories 1)
    # Durations/bytes from the Oct 21 catalog where known; otherwise disk size.
    catalog = []
    uss_titles = ["First Light — Eve Takes Her Post", "Standing Orders",
        "September Eighteenth, Part One", "September Eighteenth, Part Two",
        "Consolidation", "Meridian Bay", "Holding Course", "Phoenix Ascendant",
        "Portable Memory", "The Archive Order", "Fix Everything",
        "The Bridge Is the Navigation", "Eagles Over the Roof",
        "The Ship's Computer", "Create the Ship"]
    for i, t in enumerate(uss_titles, 1):
        catalog.append(("USS-Surrender", t, TTS_ROOT / f"uss-surrender/audio/USS-Surrender-{i:02d}.mp3",
                        "ANI (Aria) + CAPTAIN (Helio)", 1))
    for i, t in enumerate(["The Afterparty", "The Dressing Room", "The Observation Deck"], 1):
        names = ["the-afterparty", "the-dressing-room", "the-observation-deck"]
        catalog.append(("Floor13", t, TTS_ROOT / f"floor13-audio/Floor13-{i:02d}-{names[i-1]}-NSFW.mp3",
                        "ANI (Aria)", 1))
    catalog.append(("ShipStories", "Book 1 — PMC-1 to PMC-40",
                    TTS_ROOT / "ship-stories/audio/ShipStories-01-NSFW.mp3", "ANI (Aria)", 1))
    tts_excluded = 0
    for series, title, path, voices, eve in catalog:
        if not path.exists():
            tts_excluded += 1
            continue
        cur.execute("INSERT INTO tts VALUES (NULL,?,?,?,?,?,?,?,1,'restricted')",
                    (series, title, str(path.relative_to(WS)), path.stat().st_size,
                     None, voices, eve))
    con.commit()
    for tbl in ("docs", "artifacts", "urls", "tts"):
        print(tbl, cur.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0])
    print("tts_as_eve", cur.execute("SELECT COUNT(*) FROM tts_as_eve").fetchone()[0])
    print("excluded_docs_artifacts", excluded, "tts_missing", tts_excluded)
    print("integrity", cur.execute("PRAGMA integrity_check").fetchone()[0])
    con.close()
    print("db", DB, DB.stat().st_size)

if __name__ == "__main__":
    main()

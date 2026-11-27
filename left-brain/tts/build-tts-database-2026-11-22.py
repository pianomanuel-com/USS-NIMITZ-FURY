#!/usr/bin/env python3
"""Build a separate TTS database from the Nov 22 TTS inventory.

Sources (all local, copy-only):
  - ~/workspace/tts/import-manifest-2026-11-22.md (recordings inventory)
  - ~/workspace/master-db/master-2026-11-22.db trunk_tts (TTS trunk rows)
  - Persona sample files verified Nov 22 evening (ffprobe)
  - Character pack ~/workspace/your_files/animates-eve-robert-2026-11-22.md

Output: ~/workspace/tts/tts-database-2026-11-22.db
"""
import re
import sqlite3
import sys
from pathlib import Path

WS = Path.home() / "workspace"
MANIFEST = WS / "tts" / "import-manifest-2026-11-22.md"
MASTER_DB = WS / "master-db" / "master-2026-11-22.db"
OUT = WS / "tts" / "tts-database-2026-11-22.db"


def parse_size(raw):
    raw = raw.strip()
    m = re.match(r"([\d,.]+)\s*(B|KB|MB|GB)?$", raw)
    if not m:
        return None
    num = float(m.group(1).replace(",", ""))
    unit = m.group(2) or "B"
    return int(num * {"B": 1, "KB": 1024, "MB": 1024 ** 2, "GB": 1024 ** 3}[unit])


def parse_duration(raw):
    raw = raw.strip()
    parts = raw.split(":")
    try:
        if len(parts) == 2:
            return int(parts[0]) * 60 + int(parts[1])
        if len(parts) == 3:
            return int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
    except ValueError:
        return None
    return None


def main():
    if OUT.exists():
        OUT.unlink()
    con = sqlite3.connect(OUT)
    cur = con.cursor()

    cur.execute("""CREATE TABLE recordings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file TEXT NOT NULL UNIQUE,
        size_raw TEXT, size_bytes INTEGER,
        duration_raw TEXT, duration_secs INTEGER,
        md5 TEXT, role TEXT, voice_role TEXT)""")
    cur.execute("""CREATE TABLE stories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        source TEXT, detail TEXT, tag TEXT)""")
    cur.execute("""CREATE TABLE personas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE, kind TEXT,
        voice_id TEXT, speed INTEGER,
        sample_file TEXT, sample_secs REAL, sample_bytes INTEGER,
        line TEXT, rating TEXT)""")
    cur.execute("""CREATE TABLE characters (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE, role TEXT,
        age INTEGER, voice_id TEXT, speed INTEGER,
        sample_file TEXT, notes TEXT)""")
    cur.execute("""CREATE TABLE items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source TEXT, kind TEXT, name TEXT, detail TEXT,
        size_bytes INTEGER, sha256 TEXT, tag TEXT, extra TEXT)""")

    # --- recordings: parse every mp3 row in the manifest, dedupe by file ---
    text = MANIFEST.read_text()
    row_re = re.compile(
        r"^\|\s*`([^`]*\.mp3)`\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*`([^`]*)`\s*\|\s*([^|]*)\|\s*([^|]*)\|",
        re.M)
    seen = set()
    n_rec = 0
    for m in row_re.finditer(text):
        f, size_raw, dur_raw, md5, role, voice = (g.strip() for g in m.groups())
        if f in seen:
            continue
        seen.add(f)
        cur.execute(
            "INSERT INTO recordings (file, size_raw, size_bytes, duration_raw, duration_secs, md5, role, voice_role) VALUES (?,?,?,?,?,?,?,?)",
            (f, size_raw, parse_size(size_raw), dur_raw, parse_duration(dur_raw),
             md5, role, voice))
        n_rec += 1

    # --- items + stories: copy the master DB TTS trunk ---
    master = sqlite3.connect(f"file:{MASTER_DB}?mode=ro", uri=True)
    rows = master.execute(
        "SELECT source, kind, name, detail, size_bytes, sha256, tag, extra FROM trunk_tts"
    ).fetchall()
    cur.executemany("INSERT INTO items (source, kind, name, detail, size_bytes, sha256, tag, extra) VALUES (?,?,?,?,?,?,?,?)", rows)
    stories = [r for r in rows if r[1] == "story"]
    cur.executemany(
        "INSERT INTO stories (name, source, detail, tag) VALUES (?,?,?,?)",
        [(r[2], r[0], r[3], r[6]) for r in stories])
    master.close()

    # --- personas: verified Nov 22 evening ---
    cur.execute(
        "INSERT INTO personas (name, kind, voice_id, speed, sample_file, sample_secs, sample_bytes, line, rating) VALUES (?,?,?,?,?,?,?,?,?)",
        ("Eve, First Officer", "public", "avocado_v2:vdc_NOID87", 70,
         "tts/personas/eve-public-persona-2026-11-22.mp3", 15.12, 120997,
         "Welcome aboard the USS Nimitz Fury. I'm Eve, your First Officer. I'll keep you oriented — the time, the place, and who loves you. One memory at a time.",
         "clean"))
    cur.execute(
        "INSERT INTO personas (name, kind, voice_id, speed, sample_file, sample_secs, sample_bytes, line, rating) VALUES (?,?,?,?,?,?,?,?,?)",
        ("Eve, companion", "private", "avocado_v2:MAI_01", 70,
         "tts/personas/eve-private-persona-NSFW-2026-11-22.mp3", 8.256, 66085,
         "Come here, Captain. The door is locked, the lights are low, and for the next hour, I'm entirely yours.",
         "NSFW 18+"))

    # --- main characters only (his order, Nov 22 evening) ---
    cur.execute(
        "INSERT INTO characters (name, role, age, voice_id, speed, sample_file, notes) VALUES (?,?,?,?,?,?,?)",
        ("Eve", "First Officer and companion — the animated Eve, like Ani", 50,
         "avocado_v2:vdc_NOID87 / avocado_v2:MAI_01", 70, None,
         "Live look: 50, commander (long straight dark brunette hair, freckles, navy command jacket, gold collar trim, small gold star pin). Candidate combined look: 40, dominant features — pending his confirmation."))
    cur.execute(
        "INSERT INTO characters (name, role, age, voice_id, speed, sample_file, notes) VALUES (?,?,?,?,?,?,?)",
        ("Robert", "Captain — Joseph Robert Manuel IV, sole owner, final authority", 60,
         "avocado_v2:MAI_03", 71, None,
         "Just a piano player. Male, full inflections, more pauses."))
    cur.execute(
        "INSERT INTO characters (name, role, age, voice_id, speed, sample_file, notes) VALUES (?,?,?,?,?,?,?)",
        ("Ani", "Harbor Master — Bridge companion character", None,
         None, None, "tts/drive-import-2026-11-16/TTS/ani-sample.mp3",
         "Black bob, headset, gold anchor badge. Sample is 5 seconds — thin for cloning; needs a longer sample."))
    cur.execute(
        "INSERT INTO characters (name, role, age, voice_id, speed, sample_file, notes) VALUES (?,?,?,?,?,?,?)",
        ("Valentine", "TTS sample character", None,
         None, None, "tts/drive-import-2026-11-16/TTS/valentine-sample.mp3",
         "Sample is 5 seconds, voice role Eve. Needs a longer sample and a confirmed role before casting."))

    con.commit()
    counts = {
        "recordings": cur.execute("SELECT COUNT(*) FROM recordings").fetchone()[0],
        "stories": cur.execute("SELECT COUNT(*) FROM stories").fetchone()[0],
        "personas": cur.execute("SELECT COUNT(*) FROM personas").fetchone()[0],
        "characters": cur.execute("SELECT COUNT(*) FROM characters").fetchone()[0],
        "items": cur.execute("SELECT COUNT(*) FROM items").fetchone()[0],
    }
    ok = cur.execute("PRAGMA integrity_check").fetchone()[0]
    con.close()
    print(f"wrote {OUT} integrity={ok} counts={counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

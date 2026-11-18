#!/usr/bin/env python3
"""Phase 2 photos inventory — read-only scan of the VM-side media library.

Sources (all local, read-only; nothing on any device or iCloud is touched):
  1. ~/workspace/user/media_library/** disk originals (sha256, EXIF, size)
  2. /opt/hatch/bin/media-library index (descriptions, dates, GPS) for enrichment

iCloud Photos proper has no device API in the connector set, so full iCloud
blobs were NOT pulled. What is stored: metadata + sha256 for every reachable
local file, plus media-library descriptions. Derived thumbnail dirs
(image/, video/) are counted in the manifest.

Output: ~/workspace/game-data/icloud-phase2/photos.sqlite3 (mode 600 set by caller).
"""
import hashlib, json, os, sqlite3, subprocess, sys
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
WS = os.path.join(HOME, "workspace")
MEDIA_ROOT = os.path.join(WS, "user/media_library")
DB_PATH = os.path.join(WS, "game-data/icloud-phase2/photos.sqlite3")
ML_BIN = "/opt/hatch/bin/media-library"
MEDIA_EXTS = {".jpg", ".jpeg", ".png", ".heic", ".mov", ".mp4", ".webp", ".gif"}

NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def image_meta(path):
    width = height = None; date_taken = camera = None; glat = glon = None
    try:
        from PIL import Image, ExifTags
        with Image.open(path) as im:
            width, height = im.size
            exif = im.getexif()
            if exif:
                tags = {ExifTags.TAGS.get(k, k): v for k, v in exif.items()}
                dt = tags.get("DateTimeOriginal") or tags.get("DateTime")
                if dt: date_taken = str(dt).strip()
                camera = str(tags.get("Model", "") or "").strip() or None
                gps = exif.get(34853)
                if gps:
                    def conv(v):
                        return float(v[0]) + float(v[1]) / 60.0 + float(v[2]) / 3600.0
                    try:
                        lat, lon = conv(gps[2]), conv(gps[4])
                        if gps[1] == "S": lat = -lat
                        if gps[3] == "W": lon = -lon
                        glat, glon = lat, lon
                    except Exception:
                        pass
    except Exception as e:
        print(f"  [warn] PIL {path}: {e}", file=sys.stderr)
    return width, height, date_taken, camera, glat, glon

def video_meta(path):
    try:
        out = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json",
                              "-show_format", "-show_streams", path],
                             capture_output=True, text=True, timeout=60)
        data = json.loads(out.stdout)
        vs = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
        dur = data.get("format", {}).get("duration")
        return vs.get("width"), vs.get("height"), (float(dur) if dur else None)
    except Exception as e:
        print(f"  [warn] ffprobe {path}: {e}", file=sys.stderr)
        return None, None, None

def mime_for(path):
    return {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
            ".heic": "image/heic", ".webp": "image/webp", ".gif": "image/gif",
            ".mp4": "video/mp4", ".mov": "video/quicktime"}.get(
                os.path.splitext(path)[1].lower(), "application/octet-stream")

def ml_index():
    """basename -> full media-library record via `recent`+`get` (local PG lookups)."""
    out = subprocess.run([ML_BIN, "recent", "--limit", "50"],
                         capture_output=True, text=True, timeout=60)
    recs = {}
    for line in out.stdout.splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 2 and parts[0] and "/" in parts[1]:
            mid = parts[0]
            try:
                g = subprocess.run([ML_BIN, "get", mid], capture_output=True,
                                   text=True, timeout=30)
                rec = json.loads(g.stdout) if g.returncode == 0 else {}
            except Exception:
                rec = {}
            recs[os.path.basename(parts[1])] = (mid, rec)
    return recs

SCHEMA = """
CREATE TABLE photos(
  id INTEGER PRIMARY KEY,
  media_id TEXT,
  rel_path TEXT UNIQUE NOT NULL,
  filename TEXT,
  source TEXT NOT NULL,
  mime TEXT,
  size_bytes INTEGER,
  sha256 TEXT,
  width INTEGER,
  height INTEGER,
  duration_secs REAL,
  date_taken TEXT,
  camera_model TEXT,
  gps_lat REAL,
  gps_lon REAL,
  location_text TEXT,
  summary_short TEXT,
  description TEXT,
  imported_at TEXT NOT NULL
);
CREATE INDEX idx_photos_sha ON photos(sha256);
CREATE TABLE import_log(
  id INTEGER PRIMARY KEY, imported_at TEXT, source TEXT, row_count INTEGER, note TEXT);
"""

def main():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    disk = []
    for root, dirs, files in os.walk(MEDIA_ROOT):
        for fn in sorted(files):
            if os.path.splitext(fn)[1].lower() in MEDIA_EXTS:
                disk.append(os.path.join(root, fn))
    print(f"disk media files: {len(disk)}", flush=True)
    index = ml_index()
    print(f"media-library index records: {len(index)}", flush=True)

    con = sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA)
    n = 0
    for path in disk:
        rel = os.path.relpath(path, HOME)
        fn = os.path.basename(path)
        stat = os.stat(path)
        mime = mime_for(path)
        sha = sha256_of(path)
        width = height = dur = None
        date_taken = camera = glat = glon = None
        loc = short = desc = media_id = None
        if mime.startswith("image/"):
            width, height, date_taken, camera, glat, glon = image_meta(path)
        elif mime.startswith("video/"):
            width, height, dur = video_meta(path)
        hit = index.get(fn)
        if hit:
            media_id, rec = hit
            d = rec.get("description") or {}
            short = d.get("summary_short")
            desc = d.get("summary_full") or short
            date_taken = date_taken or rec.get("taken_at_local")
            if glat is None: glat = rec.get("gps_latitude")
            if glon is None: glon = rec.get("gps_longitude")
            loc = rec.get("location_text")
        con.execute(
            """INSERT INTO photos(media_id,rel_path,filename,source,mime,size_bytes,sha256,
               width,height,duration_secs,date_taken,camera_model,gps_lat,gps_lon,
               location_text,summary_short,description,imported_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (media_id, rel, fn, "disk:user_media_library", mime, stat.st_size, sha,
             width, height, dur, date_taken, camera, glat, glon, loc, short, desc, NOW))
        n += 1
    # thumbnail dirs inventory
    thumbs = {}
    for sub in ("image", "video"):
        d = os.path.join(MEDIA_ROOT, sub)
        if os.path.isdir(d):
            c = sum(1 for _r, _ds, fs in os.walk(d) for _f in fs)
            thumbs[sub] = c
    note = ("Metadata + sha256 inventory of VM-side media library originals "
            "(read-only; originals untouched). iCloud Photos blobs NOT pulled: "
            "no device API exposes the iCloud Photos library. "
            f"Derived thumbnail dirs: {thumbs}. media-library index enrichment applied where basenames matched.")
    con.execute("INSERT INTO import_log(imported_at,source,row_count,note) VALUES(?,?,?,?)",
                (NOW, "VM media_library disk scan + media-library index, 2026-09-29", n, note))
    con.commit()
    rows = con.execute("SELECT COUNT(*) FROM photos").fetchone()[0]
    integ = con.execute("PRAGMA integrity_check").fetchone()[0]
    print(f"rows={rows} integrity={integ}")
    con.close()

if __name__ == "__main__":
    main()

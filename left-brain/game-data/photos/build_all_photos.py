#!/usr/bin/env python3
"""Import ALL reachable photos/videos into a NEW database: all-photos.sqlite3.

Sources: ~/workspace/user/media_library/** (disk originals, authoritative).
Enrichment: media-library CLI index (camera/* descriptions), mind-box manifest
(groups/descriptions for the 11 previously catalogued files).
Nothing is modified or deleted; originals untouched.
"""
import hashlib, json, os, sqlite3, subprocess, sys
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
WS = os.path.join(HOME, "workspace")
MEDIA_ROOT = os.path.join(WS, "user/media_library")
DB_PATH = os.path.join(WS, "game-data/photos/all-photos.sqlite3")
MANIFEST_PATH = os.path.join(WS, "builds/mind-box/photo-manifest.json")
ML_BIN = "/opt/hatch/bin/media-library"

MEDIA_EXTS = {".jpg", ".jpeg", ".png", ".mp4", ".heic", ".mov", ".webp", ".gif"}

def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def image_meta(path):
    """width, height, date_taken, camera_model, gps_lat, gps_lon from EXIF."""
    from PIL import Image, ExifTags
    width = height = None
    date_taken = camera = None
    gps_lat = gps_lon = None
    try:
        with Image.open(path) as im:
            width, height = im.size
            exif = im.getexif()
            if exif:
                tags = {ExifTags.TAGS.get(k, k): v for k, v in exif.items()}
                dt = tags.get("DateTimeOriginal") or tags.get("DateTime")
                if dt:
                    date_taken = str(dt).strip()
                camera = str(tags.get("Model", "") or "").strip() or None
                gps = exif.get(34853)
                if gps:
                    def conv(v):
                        d = float(v[0]); m = float(v[1]); s = float(v[2])
                        return d + m / 60.0 + s / 3600.0
                    try:
                        lat = conv(gps[2]); lon = conv(gps[4])
                        if gps[1] == "S": lat = -lat
                        if gps[3] == "W": lon = -lon
                        gps_lat, gps_lon = lat, lon
                    except Exception:
                        pass
    except Exception as e:
        print(f"  [warn] PIL failed for {path}: {e}", file=sys.stderr)
    return width, height, date_taken, camera, gps_lat, gps_lon

def video_meta(path):
    """width, height, duration via ffprobe."""
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "quiet", "-print_format", "json",
             "-show_format", "-show_streams", path],
            capture_output=True, text=True, timeout=60)
        data = json.loads(out.stdout)
        vs = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
        dur = data.get("format", {}).get("duration")
        return (vs.get("width"), vs.get("height"),
                float(dur) if dur else None)
    except Exception as e:
        print(f"  [warn] ffprobe failed for {path}: {e}", file=sys.stderr)
        return None, None, None

def mime_for(path):
    ext = os.path.splitext(path)[1].lower()
    return {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
            ".heic": "image/heic", ".webp": "image/webp", ".gif": "image/gif",
            ".mp4": "video/mp4", ".mov": "video/quicktime"}.get(ext, "application/octet-stream")

def ml_get(media_id):
    """Full media-library record for a camera upload (descriptions)."""
    try:
        out = subprocess.run([ML_BIN, "get", media_id],
                             capture_output=True, text=True, timeout=30)
        return json.loads(out.stdout) if out.returncode == 0 else None
    except Exception:
        return None

def ml_id_by_basename():
    """map disk basename -> media_id from the uploaded index."""
    out = subprocess.run([ML_BIN, "recent", "--limit", "50"],
                         capture_output=True, text=True, timeout=30)
    mapping = {}
    for line in out.stdout.splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 2 and parts[0] and "/" in parts[1]:
            mapping[os.path.basename(parts[1])] = parts[0]
    return mapping

SCHEMA = """
CREATE TABLE IF NOT EXISTS photos(
  id INTEGER PRIMARY KEY,
  rel_path TEXT UNIQUE NOT NULL,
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
  group_name TEXT,
  tags TEXT,
  description TEXT,
  summary_short TEXT,
  media_id TEXT,
  imported_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS duplicate_flags(
  id INTEGER PRIMARY KEY,
  group_id TEXT,
  rel_path TEXT,
  basis TEXT,
  status TEXT
);
CREATE INDEX IF NOT EXISTS idx_photos_sha ON photos(sha256);
CREATE INDEX IF NOT EXISTS idx_photos_group ON photos(group_name);
"""

def main():
    if os.path.exists(DB_PATH):
        print(f"Refusing: {DB_PATH} already exists (new-database rule).", file=sys.stderr)
        sys.exit(1)
    with open(MANIFEST_PATH) as f:
        manifest = json.load(f)
    manifest_files = {}
    for g in manifest.get("groups", []):
        for fl in g["files"]:
            manifest_files[fl["rel_path"]] = (g["name"], fl)

    # gather disk files
    disk = []
    for root, dirs, files in os.walk(MEDIA_ROOT):
        if ".meta" in root:
            continue
        for fn in sorted(files):
            if os.path.splitext(fn)[1].lower() in MEDIA_EXTS:
                disk.append(os.path.join(root, fn))
    print(f"disk media files: {len(disk)}")

    idmap = ml_id_by_basename()
    con = sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA)
    now = datetime.now(timezone.utc).isoformat()
    n = 0
    for path in disk:
        rel = os.path.relpath(path, HOME)  # e.g. workspace/user/media_library/...
        stat = os.stat(path)
        mime = mime_for(path)
        sha = sha256_of(path)
        width = height = dur = None
        date_taken = camera = None
        glat = glon = None
        group, tags, desc, short = None, None, None, None
        media_id = idmap.get(os.path.basename(path))

        if mime.startswith("image/"):
            width, height, date_taken, camera, glat, glon = image_meta(path)
        elif mime.startswith("video/"):
            width, height, dur = video_meta(path)

        if rel in manifest_files:
            group, mfl = manifest_files[rel]
            tags = mfl.get("tags")
            desc = mfl.get("description")
            short = desc
            if mfl.get("date_taken") and not date_taken:
                date_taken = mfl["date_taken"]
            if mfl.get("camera_model") and not camera:
                camera = mfl["camera_model"]
            if mfl.get("gps_lat") is not None and glat is None:
                glat, glon = mfl["gps_lat"], mfl["gps_lon"]
        elif rel.startswith("workspace/user/media_library/camera/"):
            group = "camera-uploads-sep-2026"
            tags = "camera-upload"
            if media_id:
                rec = ml_get(media_id)
                if rec:
                    d = rec.get("description") or {}
                    short = d.get("summary_short")
                    desc = d.get("summary_full") or short
                    date_taken = date_taken or rec.get("taken_at_local")
                    glat = glat if glat is not None else rec.get("gps_latitude")
                    glon = glon if glon is not None else rec.get("gps_longitude")
                    tags = "camera-upload," + (rec.get("source") or "camera")
        else:
            group = "new-uploads"
            tags = "unreviewed"

        con.execute(
            """INSERT OR REPLACE INTO photos(rel_path, source, mime, size_bytes, sha256,
               width, height, duration_secs, date_taken, camera_model, gps_lat, gps_lon,
               group_name, tags, description, summary_short, media_id, imported_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (rel, "disk:user_media_library", mime, stat.st_size, sha,
             width, height, dur, date_taken, camera, glat, glon,
             group, tags, desc, short, media_id, now))
        n += 1
    for d in manifest.get("duplicate_flags", []):
        con.execute("INSERT INTO duplicate_flags(group_id, rel_path, basis, status) VALUES(?,?,?,?)",
                    (d.get("group_id"), d.get("rel_path"), d.get("basis"), d.get("status")))
    con.commit()
    # verify
    rows = con.execute("SELECT COUNT(*) FROM photos").fetchone()[0]
    nulls = con.execute("SELECT COUNT(*) FROM photos WHERE sha256 IS NULL OR size_bytes IS NULL").fetchone()[0]
    groups = con.execute("SELECT group_name, COUNT(*) FROM photos GROUP BY group_name ORDER BY 2 DESC").fetchall()
    integ = con.execute("PRAGMA integrity_check").fetchone()[0]
    print(f"imported: {n} | rows: {rows} | null-hash/size: {nulls}")
    for gname, cnt in groups:
        print(f"  {gname}: {cnt}")
    print(f"integrity_check: {integ}")
    # verify hashes round-trip on 3 random rows
    sample = con.execute("SELECT rel_path, sha256 FROM photos ORDER BY RANDOM() LIMIT 3").fetchall()
    for rel, sha in sample:
        disk_sha = sha256_of(os.path.join(HOME, rel))
        print(f"  hash-verify {os.path.basename(rel)[:40]}: {'OK' if disk_sha == sha else 'MISMATCH'}")
    con.close()
    print(f"database: {DB_PATH}")

if __name__ == "__main__":
    main()

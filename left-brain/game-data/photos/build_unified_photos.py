#!/usr/bin/env python3
"""Build ONE new unified photos database at unified-photos.sqlite3.
READ/COPY ONLY: never deletes, moves, renames, or modifies any source file.
Dedupe is database-level (canonical record per SHA-256; others -> duplicates).
"""
import os, sys, json, sqlite3, hashlib, re, subprocess
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
WS = os.path.join(HOME, "workspace")
DB = os.path.join(WS, "game-data", "photos", "unified-photos.sqlite3")

IMG_EXTS = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp", ".gif",
            ".tif", ".tiff", ".bmp", ".mp4", ".mov"}
PRUNE_DIRS = {"backups", ".hatch-browser", "agents", ".venvs", ".jarvis",
              ".scratch", "node_modules"}
PRUNE_NAME_RE = re.compile(r"gloria|spitfire|vocals", re.I)
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
        ".heic": "image/heic", ".heif": "image/heif", ".webp": "image/webp",
        ".gif": "image/gif", ".tif": "image/tiff", ".tiff": "image/tiff",
        ".bmp": "image/bmp", ".mp4": "video/mp4", ".mov": "video/quicktime"}

STOPWORDS = {"the","and","with","from","that","this","for","are","was","were",
             "has","have","had","not","but","what","all","can","will","would",
             "there","their","they","them","then","than","into","over","under",
             "about","image","photo","picture","shows","shown","showing",
             "visible","appears","featuring","includes","including","using",
             "used","like","just","very","more","most","such","also","its",
             "his","her","our","your","you","one","two","three","out","off",
             "may","been","being","between","both","each","few","front",
             "side","top","bottom","center","left","right","area","part",
             "file","files","media","photos","images","new","old","copy",
             "final","small","large","color","white","black"}

PATH_TAG_MAP = {"social": "social", "handel": "handel", "media_library": "media-library",
                "media-library": "media-library", "camera": "camera",
                "imagine_media": "imagine-media", "imagine-media": "imagine-media",
                "mac-home-mirror": "mac-mirror", "pianomanuel-hub": "pianomanuel-hub",
                "goals": "goals", "feature-request": "feature-request",
                "demo-video": "demo-video", "your_files": "your-files",
                "your-files": "your-files", "drawing": "drawing", "book": "book",
                "feed": "feed", "artifacts": "artifacts", "space_data": "space-data",
                "ts-spaces": "ts-spaces", "remarkable-art": "remarkable-art",
                "investor-package": "investor-package", "screenshots": "screenshot",
                "screenshot": "screenshot", "podcast": "podcast", "music": "music"}

def collect_files():
    out = []
    for root, dirs, files in os.walk(WS, followlinks=False):
        # prune by directory name (any level)
        dirs[:] = [d for d in dirs
                   if d not in PRUNE_DIRS and not PRUNE_NAME_RE.search(d)]
        rel_root = os.path.relpath(root, WS)
        if PRUNE_NAME_RE.search(rel_root):
            dirs[:] = []
            continue
        for fn in files:
            if fn.endswith(".enc") or fn.endswith("-wal") or fn.endswith("-shm"):
                continue
            ext = os.path.splitext(fn)[1].lower()
            if ext not in IMG_EXTS:
                continue
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, WS)
            if PRUNE_NAME_RE.search(rel):
                continue
            out.append(full)
    return sorted(out)

def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def exif_of(path, ext):
    """Best-effort EXIF via PIL. Returns dict or {}."""
    info = {}
    if ext in {".mp4", ".mov", ".heic", ".heif"}:
        return info
    try:
        from PIL import Image
        with Image.open(path) as im:
            info["width"], info["height"] = im.size
            try:
                ex = im.getexif()
            except Exception:
                ex = None
            if ex:
                def clean(v):
                    if isinstance(v, bytes):
                        try: return v.decode("utf-8", "ignore").strip("\x00 ")
                        except Exception: return None
                    return str(v).strip()
                dto = ex.get(36867) or ex.get(306)
                if dto:
                    s = clean(dto)
                    m = re.match(r"(\d{4}):(\d{2}):(\d{2})[ T](\d{2}):(\d{2}):(\d{2})", s or "")
                    if m:
                        info["date_taken"] = (f"{m.group(1)}-{m.group(2)}-{m.group(3)} "
                                              f"{m.group(4)}:{m.group(5)}:{m.group(6)}")
                mk = ex.get(271)
                if mk: info["camera_make"] = clean(mk)
                mo = ex.get(272)
                if mo: info["camera_model"] = clean(mo)
                gps = ex.get(34853)
                if isinstance(gps, dict):
                    try:
                        def dms(v):
                            return float(v[0]) + float(v[1]) / 60 + float(v[2]) / 3600
                        lat = dms(gps[2]) * (1 if str(gps.get(1, "N")) == "N" else -1)
                        lon = dms(gps[4]) * (1 if str(gps.get(3, "E")) == "E" else -1)
                        info["gps_lat"], info["gps_lon"] = lat, lon
                    except Exception:
                        pass
    except Exception:
        pass
    return info

def fetch_media_library():
    """Return {basename: record} for the 156 uploaded library photos."""
    lib = {}
    try:
        out = subprocess.run(["/opt/hatch/bin/media-library", "search",
                              "--limit", "500"], capture_output=True, text=True,
                             timeout=120)
        ids = []
        for line in out.stdout.splitlines():
            line = line.strip()
            if "|" in line:
                ids.append(line.split("|")[0].strip())
        for mid in ids:
            try:
                r = subprocess.run(["/opt/hatch/bin/media-library", "get", mid],
                                   capture_output=True, text=True, timeout=60)
                rec = json.loads(r.stdout)
                bn = os.path.basename(rec.get("rel_path", ""))
                if bn:
                    lib[bn] = rec
            except Exception:
                continue
    except Exception as e:
        print("media-library fetch failed:", e, file=sys.stderr)
    return lib

def keywords(text, limit=10):
    words = re.findall(r"[a-z]{4,}", (text or "").lower())
    seen, out = set(), []
    for w in words:
        if w in STOPWORDS or w in seen:
            continue
        seen.add(w)
        out.append(w)
        if len(out) >= limit:
            break
    return out

def make_schema(con):
    cur = con.cursor()
    cur.executescript("""
    PRAGMA foreign_keys = ON;
    CREATE TABLE IF NOT EXISTS files(
      id INTEGER PRIMARY KEY,
      sha256 TEXT UNIQUE NOT NULL,
      path TEXT NOT NULL,
      filename TEXT NOT NULL,
      size_bytes INTEGER,
      mtime TEXT,
      source TEXT,
      date_taken TEXT,
      camera_make TEXT,
      camera_model TEXT,
      gps_lat REAL,
      gps_lon REAL,
      width INTEGER,
      height INTEGER,
      mime TEXT,
      organized_ym TEXT
    );
    CREATE TABLE IF NOT EXISTS duplicates(
      id INTEGER PRIMARY KEY,
      canonical_file_id INTEGER NOT NULL REFERENCES files(id),
      dup_path TEXT NOT NULL,
      dup_filename TEXT,
      dup_size_bytes INTEGER,
      dup_mtime TEXT,
      dup_source TEXT,
      reason TEXT
    );
    CREATE TABLE IF NOT EXISTS tags(
      id INTEGER PRIMARY KEY,
      file_id INTEGER NOT NULL REFERENCES files(id),
      tag TEXT NOT NULL,
      tag_source TEXT,
      UNIQUE(file_id, tag, tag_source)
    );
    CREATE INDEX IF NOT EXISTS idx_files_sha ON files(sha256);
    CREATE INDEX IF NOT EXISTS idx_files_ym ON files(organized_ym);
    CREATE INDEX IF NOT EXISTS idx_tags_tag ON tags(tag);
    CREATE INDEX IF NOT EXISTS idx_dup_canon ON duplicates(canonical_file_id);
    CREATE VIEW IF NOT EXISTS organized_by_month AS
      SELECT organized_ym,
             COUNT(*) AS photos,
             COUNT(DISTINCT source) AS sources,
             COALESCE(SUM(size_bytes),0) AS bytes
      FROM files GROUP BY organized_ym ORDER BY organized_ym;
    """)
    con.commit()

def main():
    files = collect_files()
    total_bytes = sum(os.path.getsize(p) for p in files)
    print(f"SCANNED {len(files)} files, {total_bytes} bytes "
          f"({total_bytes/1e9:.3f} GB)")
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON;")
    make_schema(con)

    print("Fetching media-library descriptions...")
    lib = fetch_media_library()
    print(f"  got {len(lib)} library records")

    # First pass: gather metadata, group by sha
    groups = {}
    n_fail = 0
    for i, full in enumerate(files):
        if i and i % 500 == 0:
            print(f"  hashing {i}/{len(files)}...")
        try:
            rel = os.path.relpath(full, WS)
            st = os.stat(full)
            sha = sha256_of(full)
            ext = os.path.splitext(full)[1].lower()
            ex = exif_of(full, ext)
            mtime = datetime.fromtimestamp(st.st_mtime, tz=timezone.utc) \
                .strftime("%Y-%m-%d %H:%M:%S")
            parts = rel.split(os.sep)
            source = "/".join(parts[:2]) if len(parts) > 2 else parts[0]
            dt = ex.get("date_taken")
            ym = dt[:7] if dt else mtime[:7]
            rec = dict(path=rel, filename=os.path.basename(full),
                       size_bytes=st.st_size, mtime=mtime, source=source,
                       date_taken=dt, camera_make=ex.get("camera_make"),
                       camera_model=ex.get("camera_model"),
                       gps_lat=ex.get("gps_lat"), gps_lon=ex.get("gps_lon"),
                       width=ex.get("width"), height=ex.get("height"),
                       mime=MIME.get(ext), organized_ym=ym)
            groups.setdefault(sha, []).append(rec)
        except Exception as e:
            n_fail += 1
            print(f"  SKIP {full}: {e}", file=sys.stderr)

    cur = con.cursor()
    n_unique = n_dup = n_tags = 0
    for sha, recs in groups.items():
        recs.sort(key=lambda r: (r["mtime"], r["path"]))
        canon = recs[0]
        cur.execute("""INSERT INTO files(sha256,path,filename,size_bytes,mtime,source,
                       date_taken,camera_make,camera_model,gps_lat,gps_lon,
                       width,height,mime,organized_ym)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (sha, canon["path"], canon["filename"], canon["size_bytes"],
                     canon["mtime"], canon["source"], canon["date_taken"],
                     canon["camera_make"], canon["camera_model"],
                     canon["gps_lat"], canon["gps_lon"], canon["width"],
                     canon["height"], canon["mime"], canon["organized_ym"]))
        fid = cur.lastrowid
        n_unique += 1
        for d in recs[1:]:
            cur.execute("""INSERT INTO duplicates(canonical_file_id,dup_path,
                           dup_filename,dup_size_bytes,dup_mtime,dup_source,reason)
                           VALUES (?,?,?,?,?,?,?)""",
                        (fid, d["path"], d["filename"], d["size_bytes"],
                         d["mtime"], d["source"], "exact-sha256"))
            n_dup += 1
        # ---- tags for the canonical record ----
        tagset = set()
        def add(tag, src):
            t = tag.strip().lower()
            if t and len(t) <= 80 and t not in STOPWORDS:
                tagset.add((t, src))
        # path context
        for comp in canon["path"].lower().split(os.sep):
            for tok in re.split(r"[-_ .]+", comp):
                if tok in PATH_TAG_MAP:
                    add(PATH_TAG_MAP[tok], "path-context")
        # folder-name cues in filename
        fn_low = canon["filename"].lower()
        if "screenshot" in fn_low or "screen-shot" in fn_low:
            add("screenshot", "filename")
        if "pano" in fn_low and "panorama" not in fn_low:
            add("panorama", "filename")
        if "thumb" in fn_low:
            add("thumbnail", "filename")
        # EXIF-derived
        if canon["date_taken"]:
            add("year-" + canon["date_taken"][:4], "exif")
            add("month-" + canon["date_taken"][:7], "exif")
        if canon["camera_make"]:
            add(re.sub(r"[^a-z0-9]+", "-", canon["camera_make"].lower()).strip("-"),
                "exif")
        if canon["camera_model"]:
            add(re.sub(r"[^a-z0-9]+", "-", canon["camera_model"].lower()).strip("-"),
                "exif")
        if canon["gps_lat"] is not None:
            add("geotagged", "exif")
        # dimensions
        w, h = canon["width"], canon["height"]
        if w and h:
            if w >= 2.5 * h:
                add("panorama", "dimensions")
            if h >= 2.5 * w:
                add("tall-portrait", "dimensions")
        # media-library description match (basename match, confident via embedded media id)
        rec = lib.get(canon["filename"])
        if rec:
            d = rec.get("description", {}) or {}
            for field in ("summary_short", "objects_text", "people_text",
                          "activity_text"):
                for kw in keywords(d.get(field), limit=8):
                    add(kw, "media-description")
            if "screenshot" in (d.get("summary_short") or "").lower():
                add("screenshot", "media-description")
            add("media-library-uploaded", "media-description")
        for tag, src in sorted(tagset):
            cur.execute("INSERT OR IGNORE INTO tags(file_id,tag,tag_source) "
                        "VALUES (?,?,?)", (fid, tag, src))
            n_tags += 1
    con.commit()

    print(f"UNIQUE {n_unique}  DUPLICATES {n_dup}  TAGS {n_tags}  "
          f"SKIPPED {n_fail}")
    print("integrity:", con.execute("PRAGMA integrity_check").fetchone()[0])
    print("months:", con.execute(
        "SELECT COUNT(*) FROM organized_by_month").fetchone()[0])
    con.close()
    print("DB:", DB)

if __name__ == "__main__":
    main()

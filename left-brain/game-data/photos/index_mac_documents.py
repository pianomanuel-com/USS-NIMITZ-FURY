#!/usr/bin/env python3
"""Index the Mac Documents archive pull into unified-photos.sqlite3.

READ/COPY ONLY: never deletes, moves, renames, or modifies any source file.
Only writes go to the SQLite DB (files + duplicates + tags rows).
Dedupe is database-level: canonical record per SHA-256; conflicts -> duplicates.

Run: python3 index_mac_documents.py
"""
import os, sys, re, sqlite3, hashlib, time
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
WS = os.path.join(HOME, "workspace")
DB = os.path.join(WS, "game-data", "photos", "unified-photos.sqlite3")
PULL_ROOT = os.path.join(WS, ".jarvis", "mac-archive-pull", "Documents")
SOURCE = "mac-tailscale-documents"

# task-specified media extensions + task list
IMG_EXTS = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".gif", ".webp",
            ".tif", ".tiff", ".bmp",
            ".mov", ".mp4", ".m4v", ".avi", ".3gp",
            ".dng", ".cr2", ".cr3", ".nef", ".arw", ".rw2", ".orf",
            ".raf", ".srw", ".pef", ".rwl"}
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
        ".heic": "image/heic", ".heif": "image/heif", ".gif": "image/gif",
        ".webp": "image/webp", ".tif": "image/tiff", ".tiff": "image/tiff",
        ".bmp": "image/bmp",
        ".mov": "video/quicktime", ".mp4": "video/mp4", ".m4v": "video/x-m4v",
        ".avi": "video/x-msvideo", ".3gp": "video/3gpp",
        ".dng": "image/x-adobe-dng", ".cr2": "image/x-canon-cr2",
        ".cr3": "image/x-canon-cr3", ".nef": "image/x-nikon-nef",
        ".arw": "image/x-sony-arw", ".rw2": "image/x-panasonic-rw2",
        ".orf": "image/x-olympus-orf", ".raf": "image/x-fuji-raf",
        ".srw": "image/x-samsung-srw", ".pef": "image/x-pentax-pef",
        ".rwl": "image/x-leica-rwl"}
# builder convention: never catalog Gloria/Spitfire/Vocals
PRUNE_NAME_RE = re.compile(r"gloria|spitfire|vocals", re.I)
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
PATH_TAG_MAP = {"screenshots": "screenshot", "screenshot": "screenshot",
                "drawing": "drawing", "book": "book", "podcast": "podcast",
                "music": "music", "remarkable-art": "remarkable-art",
                "artifacts": "artifacts", "feed": "feed", "social": "social",
                "demo-video": "demo-video", "camera": "camera"}

EXIF_ONLY_EXTS = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"}
# NOTE: pillow_heif is NOT installed here, so HEIC/HEIF files get basic
# fields only (sha256, size, mtime, filename) — recorded anyway, no EXIF.

def collect():
    out, pruned = [], 0
    for root, dirs, files in os.walk(PULL_ROOT, followlinks=False):
        dirs[:] = [d for d in dirs if not PRUNE_NAME_RE.search(d)]
        for fn in files:
            full = os.path.join(root, fn)
            if PRUNE_NAME_RE.search(full):
                pruned += 1
                continue
            if fn.endswith("-wal") or fn.endswith("-shm"):
                pruned += 1
                continue
            ext = os.path.splitext(fn)[1].lower()
            if ext in IMG_EXTS:
                out.append(full)
    return sorted(out), pruned

def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def exif_of(path, ext):
    info = {}
    if ext not in EXIF_ONLY_EXTS:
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
                    m = re.match(r"(\d{4}):(\d{2}):(\d{2})[ T](\d{2}):(\d{2}):(\d{2})",
                                 s or "")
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

def make_rec(full):
    st = os.stat(full)
    sha = sha256_of(full)
    ext = os.path.splitext(full)[1].lower()
    ex = exif_of(full, ext)
    mtime = datetime.fromtimestamp(st.st_mtime, tz=timezone.utc) \
        .strftime("%Y-%m-%d %H:%M:%S")
    rel_pull = os.path.relpath(full, PULL_ROOT)
    path = os.path.join(".jarvis", "mac-archive-pull", "Documents", rel_pull)
    dt = ex.get("date_taken")
    ym = dt[:7] if dt else mtime[:7]
    return dict(sha=sha, path=path, filename=os.path.basename(full),
                size_bytes=st.st_size, mtime=mtime, source=SOURCE,
                date_taken=dt, camera_make=ex.get("camera_make"),
                camera_model=ex.get("camera_model"),
                gps_lat=ex.get("gps_lat"), gps_lon=ex.get("gps_lon"),
                width=ex.get("width"), height=ex.get("height"),
                mime=MIME.get(ext), organized_ym=ym)

def tagset_for(rec):
    out = set()
    def add(tag, src):
        t = tag.strip().lower()
        if t and len(t) <= 80 and t not in STOPWORDS:
            out.add((t, src))
    for comp in rec["path"].lower().split(os.sep):
        for tok in re.split(r"[-_ .]+", comp):
            if tok in PATH_TAG_MAP:
                add(PATH_TAG_MAP[tok], "path-context")
    fn_low = rec["filename"].lower()
    if "screenshot" in fn_low or "screen-shot" in fn_low:
        add("screenshot", "filename")
    if "pano" in fn_low and "panorama" not in fn_low:
        add("panorama", "filename")
    if "thumb" in fn_low:
        add("thumbnail", "filename")
    if rec["date_taken"]:
        add("year-" + rec["date_taken"][:4], "exif")
        add("month-" + rec["date_taken"][:7], "exif")
    if rec["camera_make"]:
        add(re.sub(r"[^a-z0-9]+", "-", rec["camera_make"].lower()).strip("-"), "exif")
    if rec["camera_model"]:
        add(re.sub(r"[^a-z0-9]+", "-", rec["camera_model"].lower()).strip("-"), "exif")
    if rec["gps_lat"] is not None:
        add("geotagged", "exif")
    w, h = rec["width"], rec["height"]
    if w and h:
        if w >= 2.5 * h:
            add("panorama", "dimensions")
        if h >= 2.5 * w:
            add("tall-portrait", "dimensions")
    add("mac-tailscale-documents", "source")
    return sorted(out)

def main():
    t0 = time.time()
    if not os.path.isdir(PULL_ROOT):
        print(f"ERROR: pull root missing: {PULL_ROOT}", file=sys.stderr)
        sys.exit(2)
    files, n_pruned = collect()
    print(f"SCANNED {len(files)} media candidates (pruned {n_pruned} "
          f"gloria/spitfire/vocals or wal/shm)")
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON;")
    cur = con.cursor()
    n_unique = n_dup = n_tags = n_fail = 0
    seen = {}          # sha -> canonical id (this run)
    errors = []
    for i, full in enumerate(files):
        if i and i % 500 == 0:
            print(f"  {i}/{len(files)}...")
        try:
            rec = make_rec(full)
            sha = rec["sha"]
            fid = seen.get(sha)
            if fid is None:
                row = cur.execute("SELECT id FROM files WHERE sha256=?",
                                  (sha,)).fetchone()
                fid = row[0] if row else None
            if fid is None:
                cur.execute("""INSERT INTO files(sha256,path,filename,size_bytes,
                               mtime,source,date_taken,camera_make,camera_model,
                               gps_lat,gps_lon,width,height,mime,organized_ym)
                               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                            (rec["sha"], rec["path"], rec["filename"],
                             rec["size_bytes"], rec["mtime"], rec["source"],
                             rec["date_taken"], rec["camera_make"],
                             rec["camera_model"], rec["gps_lat"], rec["gps_lon"],
                             rec["width"], rec["height"], rec["mime"],
                             rec["organized_ym"]))
                fid = cur.lastrowid
                n_unique += 1
                for tag, src in tagset_for(rec):
                    cur.execute("INSERT OR IGNORE INTO tags(file_id,tag,tag_source)"
                                " VALUES (?,?,?)", (fid, tag, src))
                    n_tags += 1
            else:
                cur.execute("""INSERT INTO duplicates(canonical_file_id,dup_path,
                               dup_filename,dup_size_bytes,dup_mtime,dup_source,reason)
                               VALUES (?,?,?,?,?,?,?)""",
                            (fid, rec["path"], rec["filename"],
                             rec["size_bytes"], rec["mtime"], rec["source"],
                             "exact-sha256"))
                n_dup += 1
            seen[sha] = fid
        except Exception as e:
            n_fail += 1
            errors.append((full, str(e)))
        if i and i % 500 == 0:
            con.commit()
    con.commit()
    print("integrity:", con.execute("PRAGMA integrity_check").fetchone()[0])
    n_src = con.execute("SELECT COUNT(*) FROM files WHERE source=?",
                        (SOURCE,)).fetchone()[0]
    n_total = con.execute("SELECT COUNT(*) FROM files").fetchone()[0]
    n_dup_src = con.execute("SELECT COUNT(*) FROM duplicates WHERE dup_source=?",
                            (SOURCE,)).fetchone()[0]
    con.close()
    dt = time.time() - t0
    print(f"NEW_UNIQUE {n_unique}  DUPLICATES {n_dup}  TAGS {n_tags}  "
          f"FAILED {n_fail}  PRUNED {n_pruned}")
    for full, e in errors[:25]:
        print(f"  ERROR {full}: {e}", file=sys.stderr)
    print(f"source={SOURCE} now: files={n_src}, dups={n_dup_src}, "
          f"db_total_files={n_total}")
    print(f"elapsed {dt:.1f}s")

if __name__ == "__main__":
    main()

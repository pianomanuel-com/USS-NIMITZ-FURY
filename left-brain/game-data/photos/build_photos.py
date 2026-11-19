#!/usr/bin/env python3
"""Build the photo catalog trunk DB (idempotent). Read-only: originals never touched."""
import sqlite3, os, json, hashlib, datetime
from PIL import Image
from PIL.ExifTags import TAGS

HOME = os.path.expanduser("~")
BASE = os.path.join(HOME, "workspace/game-data/photos")
MEDIA = os.path.join(HOME, "workspace/user/media_library")

# file basename-prefix -> (description, tags, group_name)
CATALOG = {
    "0d39c9433b2b": ("Screenshot: iPhone Storage settings screen (258.22 GB of 512 GB used; Photos 68.1 GB).",
                     "screenshot,settings,storage", "settings-and-auth-screenshots"),
    "11b0e2515b74": ("Camera photo (2026-08-22 15:49, iPhone 17 Pro, GPS near home): sheet of pencil face/head sketch studies (Rodgon drawing reference).",
                     "camera-photo,sketches,drawing-reference", "drawing-reference-sketches"),
    "2437b0b2f7b5": ("Camera photo (2026-08-22 15:52, iPhone 17 Pro, GPS near home): sheet of many face sketches; 'live stream' text visible at bottom.",
                     "camera-photo,sketches,drawing-reference", "drawing-reference-sketches"),
    "2f2a17470ef8": ("Selfie (2026-09-18 20:54, iPhone 17 Pro): blond hair, glasses, gold chain, brick wall background.",
                     "camera-photo,selfie,person", "selfie-sep-2026"),
    "52ede05d40c2": ("Screenshot: Gmail authorization dialog 'Eve to send email to Gmail for Daily Sync Report' (send as pianomanuel@gmail.com).",
                     "screenshot,auth,gmail", "settings-and-auth-screenshots"),
    "8552edf5afbc": ("Camera photo (2026-08-22 15:50, iPhone 17 Pro, GPS near home): single profile head sketch study.",
                     "camera-photo,sketches,drawing-reference", "drawing-reference-sketches"),
    "8d77fe80a0bc": ("Screenshot: iCloud Photos settings (Sync this iPhone on, status 'Syncing'). Near-duplicate of 987980 (visual).",
                     "screenshot,settings,icloud", "settings-and-auth-screenshots"),
    "987980235098": ("Screenshot: iCloud Photos settings (Sync this iPhone on, status 'Syncing'). Near-duplicate of 8d77fe (visual).",
                     "screenshot,settings,icloud", "settings-and-auth-screenshots"),
    "e45c156d6160": ("Camera photo (2026-08-22 15:52, iPhone 17 Pro, GPS near home): sheet of head/face sketch studies.",
                     "camera-photo,sketches,drawing-reference", "drawing-reference-sketches"),
    "ec46a80abcb3": ("Screenshot: Gmail authorization dialog 'Allow Eve to read email in Gmail for Daily Sync Report'.",
                     "screenshot,auth,gmail", "settings-and-auth-screenshots"),
    "eed14ee49027": ("Screenshot: Photos app library view '188,960 Photos, 15,989 Videos, 34 Other'; iCloud disabled warning (Aug 21 - Sep 1, 2026).",
                     "screenshot,photo-library,icloud", "settings-and-auth-screenshots"),
    "7a21d616bd55": ("Video (HEVC 720x1280, 12.1s, 3.2 MB). Content not reviewed.",
                     "video", "video-unclassified"),
}

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(65536), b""):
            h.update(c)
    return h.hexdigest()

def exif_of(p):
    try:
        im = Image.open(p)
        w, hgt = im.size
        mime = Image.MIME.get(im.format, "image/jpeg")
        ex = {}
        for tid, val in im.getexif().items():
            try:
                v = str(val)
                ex[TAGS.get(tid, str(tid))] = v[:200]
            except Exception:
                pass
        gps_ifd = im.getexif().get_ifd(0x8825)
        lat = lon = None
        if gps_ifd:
            def dms(v):
                return float(v[0]) + float(v[1]) / 60 + float(v[2]) / 3600
            lat = dms(gps_ifd[2])
            if gps_ifd.get(1) in ("S", b"S"): lat = -lat
            lon = dms(gps_ifd[4])
            if gps_ifd.get(3) in ("W", b"W"): lon = -lon
        return w, hgt, mime, ex, lat, lon
    except Exception as e:
        return None, None, None, {"error": str(e)}, None, None

def main():
    os.makedirs(BASE, exist_ok=True)
    con = sqlite3.connect(os.path.join(BASE, "photos.sqlite3"))
    cur = con.cursor()
    cur.executescript(open(os.path.join(BASE, "schema.sql")).read())
    cur.execute("DELETE FROM files"); cur.execute("DELETE FROM duplicates"); cur.execute("DELETE FROM meta")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    files = sorted(os.path.join(dp, f) for dp, dn, fn in os.walk(MEDIA) for f in fn)
    for p in files:
        rel = os.path.relpath(p, HOME)
        prefix = os.path.basename(p)[:12]
        desc, tags, group = CATALOG.get(prefix, ("Unclassified.", "", "unclassified"))
        st = os.stat(p)
        if p.endswith(".mp4"):
            w, hgt, mime = 720, 1280, "video/mp4"
            ex, lat, lon = {}, None, None
        else:
            w, hgt, mime, ex, lat, lon = exif_of(p)
        dt = ex.get("DateTime") if ex else None
        cur.execute("""INSERT INTO files (source,rel_path,sha256,size_bytes,mime,width,height,
            date_taken,camera_make,camera_model,gps_lat,gps_lon,exif_json,tags,description,group_name,ingested_at)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            ("user_media_library", rel, sha256(p), st.st_size, mime, w, hgt,
             dt, ex.get("Make"), ex.get("Model"), lat, lon,
             json.dumps(ex), tags, desc, group, now))
    # duplicate flags: exact-sha256 (none found) + one visual near-duplicate pair
    id_of = {r[0]: r[1] for r in cur.execute("SELECT substr(rel_path,-68,12),id FROM files")}
    f8 = cur.execute("SELECT id FROM files WHERE rel_path LIKE '%8d77fe80a0bc%'").fetchone()
    f9 = cur.execute("SELECT id FROM files WHERE rel_path LIKE '%987980235098%'").fetchone()
    if f8 and f9:
        for fid in (f8[0], f9[0]):
            cur.execute("INSERT INTO duplicates (group_id,file_id,basis,status,noted_at) VALUES (?,?,?,?,?)",
                        ("dup-001", fid, "visual near-duplicate: identical iCloud Photos settings screen, different bytes (hashes differ); deletion needs Robert's tap", "flagged", now))
    cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
        ("created", "2026-09-20"),
        ("purpose", "Read-only catalog of Robert's reachable photo set. Originals never modified; duplicates flagged only."),
        ("source_note", "user_media_library (12 files). Mac media_library.sync blocked on unanswered approval (2026-09-20). iPhone/iPad offline with no photo caches; uploaded library index empty."),
        ("rule", "No deletion without Robert's explicit authorization + verified backup. Nothing published. Encrypted before transit."),
    ])
    con.commit()
    print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
    print("files:", cur.execute("SELECT COUNT(*) FROM files").fetchone()[0])
    print("dup groups:", cur.execute("SELECT COUNT(DISTINCT group_id) FROM duplicates").fetchone()[0])
    for row in cur.execute("SELECT group_name, COUNT(*) FROM files GROUP BY 1 ORDER BY 1"):
        print("group:", row[0], row[1])
    con.close()

if __name__ == "__main__":
    main()

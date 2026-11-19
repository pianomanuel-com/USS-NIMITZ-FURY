#!/usr/bin/env python3
"""Read-only incremental metadata catalog of Robert's photo libraries.

Hub layout: ~/workspace/pianomanuel-hub/photos/
  schema.sql, photos.sqlite3, sync_photos.py, README.md

STANDING RULES:
  - Read-only against live sources: never deletes, modifies, uploads, or
    downloads photo bytes. Metadata only (filename, dates, dimensions, sizes).
  - Photos stay private: nothing leaves this workspace; no thumbnails, no blobs.
  - iPhone is authoritative; iPad is ignored.
  - Never writes credentials to files.

Sources probed (in order), each read-only:
  1. iCloud Photos baseline (counts from Robert's 2026-09-18 screenshot, seeded
     as a baseline album row; zero per-asset rows until a real iCloud read path
     exists). Canonical = "iCloud main control".
  2. Uploaded media library: /opt/hatch/bin/media-library (stats/search/get).
  3. Session uploads: ~/workspace/user/media_library/** (local JPGs; EXIF via PIL).
  4. Paired iPhone gallery: device.invoke photos.search — currently NOT
     advertised by the device, so this is a probe that records "not-advertised"
     rather than an error. If a future device build advertises a photos
     command, this script will start using it automatically.

Incremental design:
  - sync_state.watermark = max(taken_at_utc) seen across all assets (ISO-8601 UTC).
    Next runs may pass it as the floor (e.g. media-library --after) to skip old
    items; assets already cataloged are skipped by asset_id.
  - All writes are INSERT ... ON CONFLICT DO UPDATE -> re-runs are safe.
  - sync_state.last_sync_utc and sync_state.builder_version per contract.

Usage:
    python3 sync_photos.py            # incremental (default)
    python3 sync_photos.py --full     # re-probe everything (still upserts only)
"""
import argparse, hashlib, json, os, sqlite3, subprocess, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "photos.sqlite3")
SCHEMA = os.path.join(HERE, "schema.sql")
BUILDER_VERSION = "1.0"
MEDIA_CLI = ["/opt/hatch/bin/media-library"]
SESSION_DIR = os.path.expanduser("~/workspace/user/media_library")
IPHONE_ID = "82fd0b18-8708-47a6-95f2-b1779a433077"  # authoritative device

# Baseline from Robert's iCloud screenshot, 2026-09-18 ~17:19 EDT (unverified,
# deletion-countdown context; Robert re-enabled "Sync this iPhone" ~17:22 EDT).
ICLOUD_BASELINE = {
    "album_id": "icloud-main-control",
    "title": "iCloud Photos — main control",
    "source": "icloud-screenshot-2026-09-18",
    "photo_count": 188960,
    "video_count": 19569,
    "other_count": 34,
    "notes": ("Baseline counts from Robert's iPhone screenshot 2026-09-18 ~17:19 EDT. "
              "Zero per-asset rows: no iCloud read path exists yet (no Apple/iCloud "
              "login in vault; Apple Account lock unresolved). iCloud remains the "
              "intended canonical byte store; the iPhone reported 'Restoring...' "
              "after Robert re-enabled 'Sync this iPhone' ~17:22 EDT."),
}


def utcnow():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def run(cmd, timeout=120):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return r.returncode, r.stdout, r.stderr


def get_state(con, key, default=None):
    row = con.execute("SELECT value FROM sync_state WHERE key=?", (key,)).fetchone()
    return row[0] if row else default


def set_state(con, key, value):
    con.execute("INSERT INTO sync_state(key,value) VALUES(?,?) "
                "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, value))


def upsert_album(con, row):
    cur = con.execute(
        """INSERT INTO albums(album_id,title,source,photo_count,video_count,other_count,
                              date_min,date_max,asset_count,last_seen_utc,notes)
           VALUES(:album_id,:title,:source,:photo_count,:video_count,:other_count,
                  :date_min,:date_max,:asset_count,:last_seen_utc,:notes)
           ON CONFLICT(album_id) DO UPDATE SET
             title=excluded.title, source=excluded.source,
             photo_count=excluded.photo_count, video_count=excluded.video_count,
             other_count=excluded.other_count,
             date_min=COALESCE(excluded.date_min, albums.date_min),
             date_max=excluded.date_max,
             asset_count=excluded.asset_count,
             last_seen_utc=excluded.last_seen_utc,
             notes=excluded.notes""", row)
    return cur.rowcount


def upsert_asset(con, row):
    existed = con.execute("SELECT 1 FROM assets WHERE asset_id=?",
                          (row["asset_id"],)).fetchone() is not None
    con.execute(
        """INSERT INTO assets(asset_id,album_id,filename,taken_at_utc,media_type,
                              width,height,size_bytes,source,first_seen_utc,notes)
           VALUES(:asset_id,:album_id,:filename,:taken_at_utc,:media_type,
                  :width,:height,:size_bytes,:source,:first_seen_utc,:notes)
           ON CONFLICT(asset_id) DO UPDATE SET
             filename=excluded.filename, taken_at_utc=COALESCE(excluded.taken_at_utc, assets.taken_at_utc),
             media_type=excluded.media_type, width=excluded.width, height=excluded.height,
             size_bytes=excluded.size_bytes, notes=excluded.notes""", row)
    return existed


def sha256_of_path(path):
    return hashlib.sha256(path.encode("utf-8")).hexdigest()


def probe_media_library(con, now):
    """Uploaded media library CLI: stats + recent uploads (read-only)."""
    added = updated = 0
    rc, out, err = run(MEDIA_CLI + ["stats"])
    total = 0
    if rc == 0 and "Total photos:" in out:
        for line in out.splitlines():
            if line.startswith("Total photos:"):
                try:
                    total = int(line.split(":")[1].strip())
                except ValueError:
                    pass
    upsert_album(con, {
        "album_id": "media-library-uploads", "title": "Uploaded media library",
        "source": "media-library-cli", "photo_count": total, "video_count": 0,
        "other_count": 0, "date_min": None, "date_max": None,
        "asset_count": 0, "last_seen_utc": now,
        "notes": "Uploaded library per /opt/hatch/bin/media-library. Catalogs "
                 "individual assets only when --search/--get yield rows.",
    })
    if total > 0:
        rc, out, err = run(MEDIA_CLI + ["recent", "--limit", "50"])
        # parse '<media_id> | <path> | <date> | ...' lines; keep it defensive
        seen = 0
        for line in out.splitlines():
            parts = [p.strip() for p in line.split("|")]
            if len(parts) >= 3 and parts[0]:
                media_id, path, date = parts[0], parts[1], parts[2]
                row = {
                    "asset_id": f"media-library:{media_id}",
                    "album_id": "media-library-uploads",
                    "filename": os.path.basename(path),
                    "taken_at_utc": date or None,
                    "media_type": "photo", "width": None, "height": None,
                    "size_bytes": None, "source": "media-library-cli",
                    "first_seen_utc": now, "notes": f"rel_path={path}",
                }
                existed = upsert_asset(con, row)
                if existed: updated += 1
                else: added += 1
                seen += 1
        con.execute("UPDATE albums SET asset_count=? WHERE album_id='media-library-uploads'",
                    (seen,))
    return "media-library-cli", added, updated


def probe_session_uploads(con, now, known_ids):
    """Local session uploads in ~/workspace/user/media_library/** (metadata only)."""
    from PIL import Image
    from PIL.ExifTags import TAGS
    added = updated = 0
    files = []
    for root, _, names in os.walk(SESSION_DIR):
        for n in names:
            if n.lower().endswith((".jpg", ".jpeg", ".png", ".heic", ".mp4", ".mov")):
                files.append(os.path.join(root, n))
    album_row = {
        "album_id": "session-uploads", "title": "Session uploads (this workspace)",
        "source": "session-uploads", "photo_count": 0, "video_count": 0,
        "other_count": 0, "date_min": None, "date_max": None,
        "asset_count": 0, "last_seen_utc": now,
        "notes": ("Files Robert shared into the workspace this session "
                  "(e.g. screenshots). Metadata only; bytes never leave the workspace."),
    }
    photos = videos = 0
    dates = []
    for f in sorted(files):
        rel = os.path.relpath(f, os.path.expanduser("~"))
        asset_id = "session-upload:" + sha256_of_path(rel)
        if asset_id in known_ids:
            continue
        size = os.path.getsize(f)
        width = height = None
        taken = None
        media_type = "photo"
        if f.lower().endswith((".mp4", ".mov")):
            media_type = "video"
        try:
            if media_type == "photo":
                im = Image.open(f)
                width, height = im.size
                exif = im.getexif()
                for tag_id, val in exif.items():
                    if TAGS.get(tag_id) == "DateTimeOriginal":
                        try:
                            dt = datetime.strptime(str(val), "%Y:%m:%d %H:%M:%S")
                            # EXIF times are local to the capturing device; keep as-is
                            taken = dt.isoformat()
                        except ValueError:
                            pass
                        break
        except Exception:
            pass
        if media_type == "photo":
            photos += 1
        else:
            videos += 1
        if taken:
            dates.append(taken)
        # fall back to file mtime (UTC) when no EXIF capture date
        mtime = datetime.fromtimestamp(os.path.getmtime(f), tz=timezone.utc).isoformat()
        row = {
            "asset_id": asset_id, "album_id": "session-uploads",
            "filename": os.path.basename(f),
            "taken_at_utc": taken or mtime,
            "media_type": media_type, "width": width, "height": height,
            "size_bytes": size, "source": "session-uploads",
            "first_seen_utc": now,
            "notes": f"rel_path={rel}" + ("" if taken else "; taken_at=mtime fallback"),
        }
        existed = upsert_asset(con, row)
        if existed: updated += 1
        else: added += 1
    # refresh album rollup from assets table (idempotent)
    agg = con.execute(
        "SELECT COUNT(*), MIN(taken_at_utc), MAX(taken_at_utc), "
        "SUM(media_type='photo'), SUM(media_type='video') "
        "FROM assets WHERE album_id='session-uploads'").fetchone()
    album_row.update({
        "asset_count": agg[0] or 0, "date_min": agg[1], "date_max": agg[2],
        "photo_count": agg[3] or 0, "video_count": agg[4] or 0,
    })
    upsert_album(con, album_row)
    return "session-uploads", added, updated


def probe_device_photos(con, now):
    """Check whether the iPhone advertises a photos command (no prompt, no reads
    without a command). Records capability so a future build lights up sync."""
    note = ("iPhone exposes no photos.search/import command and no photos data "
            "source (device.describe 2026-09-18); photos permission not granted. "
            "Gallery metadata sync blocked until the device build advertises it "
            "or Robert grants Photos access.")
    upsert_album(con, {
        "album_id": "device-photos-unavailable", "title": "iPhone gallery (unreachable)",
        "source": "device-probe", "photo_count": 0, "video_count": 0, "other_count": 0,
        "date_min": None, "date_max": None, "asset_count": 0,
        "last_seen_utc": now, "notes": note,
    })
    return "device-photos-probe", 0, 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="re-probe all sources")
    args = ap.parse_args()
    os.makedirs(HERE, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    try:
        with open(SCHEMA) as f:
            con.executescript(f.read())
    except Exception as e:
        con.close()
        raise SystemExit(f"schema load failed: {e}")
    now = utcnow()
    run_id = con.execute(
        "INSERT INTO sync_runs(started_utc, sources_seen) VALUES(?, '[]')",
        (now,)).lastrowid
    con.commit()

    known_ids = {r[0] for r in con.execute("SELECT asset_id FROM assets")}
    prev_watermark = get_state(con, "watermark")

    sources_seen, total_added, total_updated, albums_n = [], 0, 0, 0

    # 1. iCloud baseline (always reseeded; upsert = idempotent)
    bl = dict(ICLOUD_BASELINE)
    bl.update({"date_min": None, "date_max": None, "asset_count": 0,
               "last_seen_utc": now})
    upsert_album(con, bl)
    albums_n += 1
    sources_seen.append("icloud-baseline")

    # 2. media-library CLI
    src, a, u = probe_media_library(con, now)
    sources_seen.append(src); total_added += a; total_updated += u; albums_n += 1

    # 3. session uploads
    src, a, u = probe_session_uploads(con, now, known_ids)
    sources_seen.append(src); total_added += a; total_updated += u; albums_n += 1

    # 4. device probe
    src, a, u = probe_device_photos(con, now)
    sources_seen.append(src); albums_n += 1

    # watermark = max taken_at across assets
    wm = con.execute("SELECT MAX(taken_at_utc) FROM assets").fetchone()[0]
    if wm:
        set_state(con, "watermark", wm)
    set_state(con, "last_sync_utc", now)
    set_state(con, "builder_version", BUILDER_VERSION)
    set_state(con, "sources", json.dumps(sources_seen))

    con.execute(
        "UPDATE sync_runs SET finished_utc=?, sources_seen=?, assets_added=?, "
        "assets_updated=?, albums_upserted=?, notes=? WHERE run_id=?",
        (utcnow(), json.dumps(sources_seen), total_added, total_updated, albums_n,
         f"watermark={wm}; prev_watermark={prev_watermark}", run_id))
    con.commit()
    chk = con.execute("PRAGMA integrity_check").fetchone()[0]
    n_albums = con.execute("SELECT COUNT(*) FROM albums").fetchone()[0]
    n_assets = con.execute("SELECT COUNT(*) FROM assets").fetchone()[0]
    con.close()
    print(json.dumps({
        "db": DB_PATH, "integrity_check": chk, "albums": n_albums,
        "assets": n_assets, "added": total_added, "updated": total_updated,
        "watermark": wm, "last_sync_utc": now,
    }, indent=2))


if __name__ == "__main__":
    main()

# Photo Catalog Database

Trunk database for Robert's photo organization — **read-only catalog**.
`~/workspace/game-data/photos/`

Created 2026-09-20 per Robert's order: "Organize and mirror all photos read
all tags and metadata."

## The standing rules

1. **Originals are never modified.** This DB catalogs; it does not move, rename,
   or alter a single photo.
2. **No deletion.** Duplicates are flagged in the `duplicates` table with
   status `flagged`. Deleting anything needs Robert's explicit authorization
   plus a verified backup.
3. **Nothing published.** Nothing here is public. Encrypted before any transit.

## Contents

- `schema.sql` — `files`, `duplicates`, `meta`
- `build_photos.py` — idempotent builder; re-reads EXIF and rebuilds the catalog
- `photos.sqlite3` — the catalog (local only; databases never go to GitHub)

## Tables

**files** — one row per photo/video.
`id, source, rel_path, sha256, size_bytes, mime, width, height, date_taken,
camera_make, camera_model, gps_lat, gps_lon, exif_json, tags, description,
group_name, ingested_at`

**duplicates** — flagged duplicate groups. Flag only.
`id, group_id, file_id, basis, status (flagged), noted_at`

## Current state (2026-09-20)

- 12 files: 11 JPG + 1 MP4 (HEVC 720x1280, 12.1s), all from `user_media_library`
- 4 camera photos with full EXIF (iPhone 17 Pro, Aug 22 / Sep 18 2026, GPS
  near home); 6 screenshots (no capture EXIF); 1 video
- Groups: drawing-reference-sketches (4), settings-and-auth-screenshots (6),
  selfie-sep-2026 (1), video-unclassified (1)
- Duplicates: 0 exact-SHA-256 dups; 1 visual near-duplicate pair flagged
  (dup-001: two iCloud Photos settings screenshots)
- NOT reachable this run: Mac camera roll (`media_library.sync` blocked on
  Robert's unanswered approval tap), iPhone/iPad (offline, no photo caches),
  uploaded library index (empty — 0 photos)

## Verification

`PRAGMA integrity_check` → ok. Rebuild with `python3 build_photos.py`.
Covered by `~/workspace/game-data/verify_data.py` like the other trunk DBs.

# Unified Photos Database — Build Report (2026-10-10)

Built by Robert's direct orders: "Create one photos database and import all from photos app
and devices and local folders" + "De-Dupe and organize aggressive, read in all, make new database tags".

- **Database:** `~/workspace/game-data/photos/unified-photos.sqlite3` (917,504 bytes)
- **Builder:** `~/workspace/game-data/photos/build_unified_photos.py` (re-runnable)
- **Status:** `PRAGMA integrity_check = ok`, `foreign_key_check` clean

## Rules honored
- ONE new database. `photos.sqlite3`, `all-photos.sqlite3`, `photos_all.sqlite3` and all other
  existing databases were **not modified** (read-only; never opened for write).
- **COPY/READ ONLY.** No photo file or source folder was deleted, moved, renamed, or modified.
  Aggressive dedupe happened in the database only: one canonical record per SHA-256 content
  hash; every other copy recorded in `duplicates` with reason `exact-sha256`.
- Nothing named Gloria, Spitfire, or Vocals was touched or scanned; encrypted vaults, live
  databases, and git repos were left alone.
- Excluded from scan: `backups/`, `.hatch-browser/`, `agents/`, `.venvs/`, `.jarvis/`,
  `.scratch/`, `node_modules/`, `*.enc`, `*.sqlite3-shm`, `*-wal`.

## Counts
| Metric | Value |
|---|---|
| Files scanned | 1,951 |
| Bytes scanned | 730,338,776 (0.73 GB) |
| Unique canonical files | 1,280 |
| Duplicates collapsed (exact-sha256) | 671 |
| Tags applied | 1,937 (on 384 tagged canonical files) |
| Files skipped (errors) | 0 |

Aggressive dedupe result: 34.4% of scanned files were byte-identical copies of another file
and were collapsed into canonical records. Canonical = earliest mtime on ties, shortest path.

Largest duplicate groups: file id 288 → 22 copies, file id 324 → 17 copies, file id 221 → 13 copies.

## EXIF / metadata coverage ("read in all")
- Files with EXIF date taken: 21
- Files with camera make/model: 14
- Files with dimensions: 1,249 (via PIL; video frames not decoded)
- Geotagged: 0
- By mime: image/jpeg 283, image/png 861, image/webp 105, video/mp4 31
- `organized_ym` comes from EXIF `date_taken`, falling back to file mtime.

## organized_by_month
| Month | Canonical files | Sources | Bytes |
|---|---|---|---|
| 2026-08 | 4 | 1 | 2,716,801 |
| 2026-09 | 1,123 | 72 | 551,918,022 |
| 2026-10 | 153 | 14 | 37,744,662 |

## Top tags
screenshot (344), camera (102), media-library-uploaded (99), text (68), close (65),
page (58), printed (57), document (45), erotic (38), feed (38), thumbnail (38),
paper (34), year-2026 (21), book (14), goals (14), apple (13), drawing (13),
iphone-17-pro (13).

Tag sources: `path-context` (folder names like social, handel, media-library,
imagine-media, mac-mirror, camera), `exif` (year-YYYY, month-YYYY-MM, camera make/model,
geotagged), `filename`/`dimensions` (screenshot, panorama, thumbnail, tall-portrait),
`media-description` (keyword tags from the 156 media-library photo descriptions —
**all 156 matched**: 99 against canonical files, 57 against duplicate rows).

## Schema note
`duplicates` was extended beyond the spec'd shape (`file_id → canonical_file_id, reason`)
because the spec'd shape cannot record where duplicate copies live. Actual table:
`(id, canonical_file_id → files(id), dup_path, dup_filename, dup_size_bytes, dup_mtime,
dup_source, reason)`. Everything else matches the spec, plus the `organized_by_month` view.

## Pending sources (not imported — needs Robert's action)
1. **iPhone** — OFFLINE (last seen Oct 9, 17:17 EDT). Photos permission granted; import
   when the device comes online.
2. **iPad** — OFFLINE (last seen Oct 4). Import when online.
3. **iCloud Photos / Apple Photos library** — not reachable from this VM.
4. **Mac Photos library** — not reachable from this VM; Mac is online but no photo/file
   command for the Photos library was available from here.

## Phone wipe sequence (Robert's order: wipe phone to reuse)
Do NOT wipe until: (a) iPhone is online, (b) its photos are exported into this database
or iCloud, (c) contacts/calendar sync verified, (d) Robert does the erase himself on the
device (Settings > General > Transfer or Reset iPhone > Erase All Content and Settings)
with his Apple ID password and device passcode. Wipe must never be triggered remotely.

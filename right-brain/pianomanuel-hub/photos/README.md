# Photos Catalog — pianomanuel-hub/photos

Read-only incremental **metadata-only** catalog of Robert's photo libraries.
Never stores photo bytes, thumbnails, or EXIF blobs — filenames, dates,
dimensions, and sizes only. Photos stay private: nothing here ever leaves this
workspace or goes into public artifacts.

## Files

- `schema.sql` — tables: `albums`, `assets`, `sync_state`, `sync_runs`.
- `photos.sqlite3` — the catalog database.
- `sync_photos.py` — incremental sync script (see below).
- `README.md` — this file.

## Sources (read-only, iPhone authoritative, iPad ignored)

1. **iCloud Photos — main control** (`icloud-main-control`): the canonical
   library. Not directly reachable from here yet, so the album row is a
   **baseline**: 188,960 photos + 19,569 videos + 34 other = 208,563 items,
   from Robert's iPhone screenshot on 2026-09-18 ~17:19 EDT. Zero per-asset
   rows until a real iCloud read path exists.
2. **Uploaded media library** (`/opt/hatch/bin/media-library`): currently
   `Total photos: 0` — nothing cataloged. The script will pick up any future
   uploads via `stats`/`recent` automatically.
3. **Session uploads** (`~/workspace/user/media_library/**`): 4 iPhone
   screenshots (1206x2622) Robert shared this session — the only individual
   assets cataloged, with PIL EXIF + file-stat metadata.
4. **iPhone gallery probe**: the iPhone exposes **no** `photos.search` command
   and no photos data source (checked 2026-09-18); photos permission is not
   granted. The script records this as a capability marker each run so gallery
   sync lights up automatically if a future device build advertises it.

## Re-sync

```bash
cd ~/workspace/pianomanuel-hub/photos
python3 sync_photos.py          # incremental (default)
python3 sync_photos.py --full   # re-probe everything (upserts only — still safe)
```

All writes are `INSERT ... ON CONFLICT DO UPDATE`; re-runs are safe.
`sync_state` rows: `last_sync_utc`, `watermark`, `builder_version`, `sources`.

## Watermark / cadence

- **Watermark**: `MAX(taken_at_utc)` across `assets` (currently
  `2026-09-18T21:22:13+00:00`, the newest session screenshot). Future runs can
  use it as the floor for new-asset queries (e.g. media-library `--after`) and
  to skip known `asset_id`s.
- **Recommended cadence: weekly** (e.g. Sunday evening). Rationale: the catalog
  is a slow-moving mirror, not a backup — iCloud is the byte store; this DB
  only tracks album counts and reachable asset metadata. Weekly re-runs keep
  the baseline and capability probes fresh without polling a 208K-item library.
  Move to daily once an iCloud read path exists (per-asset backfill will be the
  first long run; weekly after that).

## Limits — what was NOT reachable and why

- **iCloud Photos (208,563 items)**: no read path. No Apple/iCloud login in
  the Secure Vault, Apple Account lock status unresolved (locked since
  2026-09-16), and a live browser iCloud session is unavailable. Also
  2026-09-18 context: iCloud Photos showed a deletion countdown (~13 days);
  Robert re-enabled "Sync this iPhone" ~17:22 EDT and the iPhone reported
  "Restoring…". Re-check the library state when a session exists.
- **iPhone gallery**: no `photos.search` command advertised; photos permission
  not granted. Per policy, capability is *not* requested unprompted.
- **iPad**: ignored by design (iPhone authoritative).
- **~188K bulk download**: explicitly out of scope; this catalog is metadata
  only and never downloads photo bytes.

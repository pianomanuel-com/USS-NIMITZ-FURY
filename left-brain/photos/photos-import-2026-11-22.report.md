# Photos import — report 2026-11-22

**Order:** "Import all photos" (voice call, Nov 22, 2026) — continuing the standing
goal *Save all photos to new database* (`goal_f10a62b93eb7`).
**Database:** [photos-2026-11-22.db](sandbox://workspace/photos/photos-2026-11-22.db)
(4.5 MB, `PRAGMA integrity_check` = ok)
**Consolidated copies:** `~/workspace/photos/imported/` (4.41 GiB, 4,493 files)
**Builders:** `~/workspace/photos/build-photos-db.py`,
`~/workspace/photos/supplement-photos-dirs.py` (re-runnable)
**Rules kept:** copy-only, local-only, nothing deleted anywhere, nothing published.

## Totals

| | Rows | Size |
|---|---|---|
| Photos | 11,463 | ~3.0 GiB |
| Videos | 191 | ~10.9 GiB |
| **Total indexed** | **11,654** | **~13.9 GiB** |
| Copied into `photos/imported/` (hash-verified) | 4,493 | 4.41 GiB |
| Indexed by reference only (already local) | 7,161 | ~9.5 GiB |
| Distinct content hashes | 8,207 | — |
| Duplicate rows (same bytes, recorded only) | 3,447 | — |

## Per-source inventory

| Source | Photos | Videos | Size | Status |
|---|---|---|---|---|
| MacBook Pro M1 (Documents/Desktop pull, already local) | 4,053 | 32 | 11.4 GiB | Imported except 7 big Desktop videos (7.8 GiB, reference only) |
| Local workspace (site/app assets, generated) | 7,048 | 90 | 1.7 GiB | Indexed by reference |
| iPhone uploads (media-library store, 156 camera photos) | 215 | 29 | 178 MB | Imported |
| User uploads (`user/files/`) | 46 | 31 | 145 MB | Imported |
| Your files (resumes, docs) | 74 | 7 | 54 MB | Imported except artifact validation shots |
| Google Drive (Nov 22 reindex) | 27 | 2 | 443 MB | Downloaded + imported |
| iCloud Photos | 188,960 photos + 19,569 videos + 34 other (Sep 18 last known) | — | — | **PENDING — his hands (see below)** |
| iPad Pro 12.9 | unknown | unknown | — | Offline since Nov 17 — pending |
| OneDrive | unknown | unknown | — | No route on this machine — pending |

## Stages run

1. **Stage 1 — local workspace:** walked 7,723 files, copied all personal-category
   files (4,464 files, 4.08 GiB) into `imported/`, each copy re-hashed to match.
   7 Mac Desktop videos over 500 MB stayed referenced in place.
2. **Stage 2 — Google Drive:** downloaded all 29 Drive media files via the Drive
   connector CLI (27 images, 5.6 MB; 2 videos, 437 MB — incl. the 458 MB
   "Copy of Builder - Session 01.mp4"), size-checked against the reindex, imported.
   Only 3 are personal (IMG_1814 page, TTS ROOM.png, Surrender Hours Ch.2 page);
   the rest are dashboard chart PNGs and project renders.
3. **Stage 3 — supplemental (bug fix):** see below — added 3,902 rows.

## Bug found and fixed during this import

The first build's skip list pruned every directory *named* `photos` at any depth,
not just the new output dir. That silently dropped `bridge-site/photos`,
`bridge-site-preview/photos`, and `ship-site/photos` — 3,828 site-asset images.
Caught by reconciling the walk count (7,723) against the earlier inventory
(11,376 photos). Fixed in `supplement-photos-dirs.py` (skips only the exact
top-level output path) and re-ran: +3,902 rows, total now 11,654. All three
site photo sets are now indexed.

## Dedupe findings (recorded only — nothing deleted)

- 1,743 hash groups; 3,447 rows are byte-duplicates of another row.
- Biggest repeat: `look.0.jpg` ×1,042 copies, plus audit screenshots
  (`screenshot-full.png` ×134, `screenshot-mobile.png` ×122,
  `screenshot.png` ×103) and `space-preview-card-og_1200x630.jpg` ×85.
  Nearly all duplicates are generated site thumbnails repeated across
  `bridge-site`, `bridge-site-preview`, `ship-site`, and `ts-spaces` audits —
  not his personal photos. Dedupe/delete is a separate goal; no action taken.
- 512 rows carry an EXIF date taken (range 2000-12-31 → 2026-11-21).
  70 rows have no dimensions (mostly HEIC files PIL cannot open, plus a few videos).
- One image is 97 megapixels (PIL decompression-bomb warning, handled, indexed fine).

## Capacity math — why the full iCloud library is NOT here

- iCloud Photos, last known Sep 18, 2026: **188,960 photos + 19,569 videos +
  34 other items = 208,563 items.** Size was never measured; the iPhone's
  optimized local copy alone was 68.4 GB. Conservative full-original estimate:
  photos ~2 MB avg → ~380 GB; videos far larger. Realistic total: **500 GB–1.5 TB**.
- This VM: **60 GB free** (90 GB used of 150 GB). The full library exceeds it
  by roughly 10×. It cannot live here. It needs a home on his Mac's drive,
  OneDrive (2 TB), or to stay canonical in iCloud with this DB indexing it by
  reference. **That destination pick is his call.**
- What fits here and is done: all local + Drive personal media (4.41 GiB copied).

## iCloud status — the Sep 18 deadline is STALE, do not treat it as live

- Sep 18, 2026: iCloud Photos was disabled with a 13-day deletion countdown.
  Robert re-enabled "Sync this iPhone" ~17:22 that day; status was "Restoring...",
  originals downloading. The countdown should have cancelled on re-enable.
- **Current status is unverified, 65 days later.** No iCloud Photos route exists
  from this machine, and the iPhone exposes no Photos command
  (`photos.search` is not advertised; the `photos` permission is granted but
  there is no photo-listing command). Live status needs his hands:
  iPhone Settings → Photos, or iCloud.com → Photos.
- Standing strategy (Sep 18, unchanged): iCloud Photos is the MAIN CONTROL
  (canonical library); other stores mirror into it.

## Pending — needs his tap / his hands

1. **iCloud Photos live check** — confirm sync is on, the library is intact,
   and the current item count (iPhone Settings → Photos, or iCloud.com).
2. **Mac file server back up (port 8445)** — resume the Desktop pull; 154 photos
   + 24 videos already local from the partial pull, the remainder uncounted.
   The resume hook was disabled Nov 22 on his order.
3. **iPad online** — pull its photos (or via iCloud once it syncs).
4. **OneDrive route** — no connector/CLI on this machine; needs his browser sign-in.
5. **7 big Mac Desktop videos (7.8 GiB)** — copy into the photos store or leave
   referenced? Space allows it (60 GB free).
6. **Full iCloud library destination** — pick where the ~500 GB–1.5 TB lives
   (Mac drive / OneDrive 2 TB / stay in iCloud indexed by reference).
7. **"Delete the photos library and start new?"** (his Sep 20 question) —
   still PAUSED, no action taken. Needs his explicit confirmation of which
   library, plus proof a complete backup exists first. Deletion cannot be
   executed from here in any case.
8. **Dedupe/delete** — separate goal; 3,447 duplicate rows are recorded in the
   DB, nothing deleted.

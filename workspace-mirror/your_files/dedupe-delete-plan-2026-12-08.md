# Dedupe + Delete Plan — Lean Space Machine

**Dec 8, 2026. PREPARATION ONLY — nothing has been deleted.** This plan is ready for Robert's tap on the specific list. No file is deleted until he taps the list.

## Summary

| | Groups | Keepers | Delete candidates | Space recovered |
|---|---|---|---|---|
| **Videos (workspace files)** | 65 | 65 | 153 files | **3.53 GiB** |
| **Photos (workspace files)** | 69 | 69 | 72 files | **21.1 MiB** |
| **Total workspace** | 134 | 134 | **225 files** | **3.55 GiB** |
| **iCloud Photos** | — | — | device-side (see §5) | unknown until he opens the Duplicates album |

**Rule:** a file is a duplicate only if its bytes are identical (same sha256). Near-duplicates (same subject, different bytes) are NOT duplicates and are NOT in this plan. Every keeper survives — one copy per group, verified to exist on disk. Nothing is deleted whose only copy is the one being deleted.

## 1. What was found

### Videos — 65 duplicate groups, 153 extra copies, 3.53 GiB
- Source: the video inventory staging DB (`~/workspace/combined/video-inventory-staging-2026-12-08.db`), built Dec 8 by scanning real files. 282 files, 129 unique by sha256, 15.42 GB total, 11.89 GiB unique. The 153 extra copies are the ~3.55 GiB of duplicate bytes.
- Duplicate group sizes: 2 copies in 30 groups, 3 in 1, 4 in 24, 5 in 5, 6 in 3, 8 in 2.
- Top mirrors: `photos/imported/` (95 rows) mirrors `user/` (67) and `.jarvis/` (33). The largest duplicate is a 476 MB MP4 — one copy in `./.jarvis/mac-archive-pull/...` and one in `./photos/imported/macbook_pro_m1/.jarvis/mac-archive-pull/...`. The `photos/imported/` copy is the keeper; the raw-pull copy is the delete candidate.
- All 153 delete candidates and all 65 keepers were verified to exist on disk (0 missing).

### Photos — 69 duplicate groups with 2+ workspace files, 72 extra copies, 21.1 MiB
- Source: the photos DB (`~/workspace/photos/photos-2026-11-27.db`). All 11,661 rows are hashed; 8,211 distinct sha256; 1,743 duplicate groups by hash; 5,193 rows in duplicate groups; 3,450 "extra copies" by row count.
- **The row count overstates the files.** 4,956 of the 5,193 duplicate rows have an EMPTY `imported_path` — they are index entries only (the file was never copied into the workspace; the original lives on the Mac, in iCloud, or in a browser temp dir). Only 237 duplicate rows are real workspace files. Of those, 69 groups have 2+ workspace files (72 deletable extras, 21.1 MiB). The other 27 groups have exactly 1 workspace file — that file is the keeper and is NOT deletable (it is the only workspace copy).
- By source, the 72 photo delete candidates: iPhone uploads 57, MacBook Pro 5, user uploads 6, local workspace 4.
- All 72 delete candidates and all 69 keepers were verified to exist on disk (0 missing).

### The naive number is wrong — and this plan uses the real one
- Naive (row count): 3,450 extra photo copies / ~649 MB + 153 video copies / 3.53 GiB.
- Real (files on disk): 72 extra photo files / 21.1 MiB + 153 extra video files / 3.53 GiB = **225 files / 3.55 GiB**.
- The difference is index entries, not files. This plan deletes files, not index entries.

## 2. Keeper rule (what survives)

**One keeper per duplicate group — the copy in the most canonical location.**
- Videos: (1) `photos/imported/` (the organized import tree), (2) `.jarvis/mac-archive-pull/` (the raw Mac pull), (3) `user/media_library/` (uploads), (4) `your_files/`, (5) other. Ties broken by path (deterministic).
- Photos: the workspace file under `photos/imported/`; ties broken by path (deterministic).
- Every keeper was verified to exist on disk before this plan was written. If a keeper is missing at deletion time, that group's deletion is skipped, not forced.

## 3. Delete lists (the exact files — review before tapping)

These CSVs are the tap list. Each row is one file to permanently delete, with its keeper.

- **Videos to delete (153):** [video-delete-list.csv](sandbox://workspace/your_files/dedupe-2026-12-08/video-delete-list.csv) — columns: path, size_bytes, sha256, keeper_path.
- **Video keepers (65):** [video-keeper-list.csv](sandbox://workspace/your_files/dedupe-2026-12-08/video-keeper-list.csv)
- **Photos to delete (72):** [photo-delete-list.csv](sandbox://workspace/your_files/dedupe-2026-12-08/photo-delete-list.csv) — columns: path, size_bytes, sha256, keeper_path, source, filename.
- **Photo keepers (69):** [photo-keeper-list.csv](sandbox://workspace/your_files/dedupe-2026-12-08/photo-keeper-list.csv)

Largest video delete candidates (all raw-pull copies whose keeper is the `photos/imported/` copy):
- `./.jarvis/mac-archive-pull/.../Desktop/IMG_2417.MOV` — 328 MB
- `./.jarvis/mac-archive-pull/.../Desktop/My Eagles.MOV` — 282 MB (see §6 flag)
- `./.jarvis/mac-archive-pull/.../Desktop/IMG_2518.MOV` — 274 MB
- `./.jarvis/mac-archive-pull/.../Desktop/IMG_2644.MOV` — 253 MB
- `./.jarvis/mac-archive-pull/.../Desktop/IMG_2441.MOV` — 219 MB

Largest photo delete candidates (all Mac-pull copies whose keeper is an iPhone-upload or Google-Drive copy):
- `photos/imported/macbook_pro_m1/.../image_BAF972C1-...PNG` — 2.9 MB (keeper: iPhone upload)
- `photos/imported/macbook_pro_m1/.../Home on board USS-PHOENIX-FURY.PNG` — 2.9 MB (same photo, keeper: iPhone upload)
- `photos/imported/macbook_pro_m1/.../TTS ROOM.png` — 2.7 MB ×2 copies (keeper: Google Drive copy)

## 4. Backup — what covers the keepers

**The full mirror does NOT back up the photos/videos.** `space-versions/` (22 GB) + `ts-spaces/` (6.0 GB) are Muse space snapshots (the site, the TTS Room, the dev server), not a file mirror of `photos/` or the video files. Only one video-related dir is in the mirror (`ts-spaces/bubble-of-life-level-three-video`). Do not rely on the mirror for the keepers.

**What does cover the keepers:**
- **Mac / iCloud originals** — for Mac- and iPhone-sourced files (the large majority: 62 of 72 photo delete candidates are iPhone/Mac-sourced, and the largest video duplicates are Mac-pull copies). The original lives on his Mac and, where iCloud Photos sync is on, in iCloud. Deleting a workspace extra copy does not touch the Mac/iCloud original.
- **The workspace itself** — the keeper survives in the workspace (verified to exist). That is the primary surviving copy after deletion.
- **External drives (Mac 1TB Fast)** — the photo store by design, but not reachable from this VM to verify. The Mac originals above are the verifiable copy.

**Pre-deletion check (before any tap is executed):** re-verify every keeper still exists on disk, and confirm the Mac/iCloud originals for the 4 local-workspace-sourced photo groups (those are the only delete candidates whose source is workspace-only). If any keeper is missing or any local-workspace group has no surviving copy elsewhere, that group is skipped.

## 5. iCloud Photos — the part this VM cannot do

**The iCloud photo library (~208,563 items, last known Sep 18, 2026: 188,960 photos + 19,569 videos + 34 other) lives on his devices, not on this VM. The VM cannot see it, cannot enumerate its duplicates, and cannot delete from it.**

The iCloud duplicate deletion is a device-side step, by his hands:

**Route A (iPhone or Mac — Photos app, recommended):**
1. Open Photos → Albums → scroll to Utilities → **Duplicates**. (iOS/macOS auto-detects duplicates here.)
2. Review the list. Tap **Merge** to keep the highest-quality version and delete the rest, or select and **Delete** to remove the chosen copies.
3. To make the deletion **permanent** (not just moved to Recently Deleted): Albums → **Recently Deleted** → **Delete All**. Otherwise the deleted photos sit for 30 days before they are permanently removed.

**Route B (browser — iCloud.com):**
1. Sign in at iCloud.com → Photos → Albums → **Duplicates**.
2. Select and delete; then empty **Recently Deleted** for permanent deletion.

**Cross-reference (what the workspace tells us about iCloud):** 57 of the 72 photo delete candidates came from iPhone uploads and 5 from the MacBook Pro — those photos originated on iCloud-synced devices, so the same images are in iCloud. Deleting the workspace extra copies does NOT delete the iCloud originals (separate files, separate store). If the same image is duplicated *inside* iCloud itself, only the Photos Duplicates album (Route A/B) will show it — the VM cannot tell him how many iCloud duplicates there are or how much space they take. That number is only visible on the device.

**iCloud status note:** the photos DB records iCloud Photos as "pending_his_hands" — last known Sep 18, 2026, iCloud Photos was disabled with a 13-day deletion countdown and Robert re-enabled Sync on his iPhone ~5:22 PM Sep 18 (status "Restoring..."). The deadline in the goal file is stale (Sep 18–20). Current iCloud sync status is unverified — check iPhone Settings → [his name] → iCloud → Photos before deleting from iCloud, so a deletion does not land while sync is still restoring.

## 6. What is NOT deleted, and why

- **Near-duplicates** — same subject, different bytes (different sha256). Not duplicates. Not in this plan. (Example: two photos of the same scene taken a second apart are two different files.)
- **Single-copy files** — 64 video singletons and 27 photo groups with exactly 1 workspace file. There is nothing to delete; the single copy is the keeper.
- **Index-only rows** — 4,956 photo duplicate rows with no workspace file. There is no file to delete; the row is an index entry. Do not delete the DB row (the index is the record of where the original lives).
- **The 2 Unreadable videos / My Eagles.MOV (flagged)** — `My Eagles.MOV` (~269 MB) is unreadable in BOTH copies (ffprobe returns no parseable metadata; likely truncated/corrupt). Both copies are the same broken bytes, so **no good copy exists anywhere**. The plan lists one broken copy as a delete candidate (freeing 282 MB) and keeps the other broken copy — but the keeper is also broken, so the video remains lost either way. Deleting the extra broken copy loses nothing (both are broken), but do not expect the keeper to play. Flagged here so the tap is informed.
- **The private plane-cockpit video** — it is in the video inventory (a duplicate group) and its workspace copies follow the same keeper rule, but it is marked **PRIVATE — never for public marketing**. Deleting a duplicate *file* copy is a storage action, not a publication, and the keeper survives; the privacy marking is unaffected. It is listed in the delete list only if it is a true byte-duplicate; its private status is not changed by this plan.
- **The 6 marketing videos (Nov 6, 2026)** — they are in the inventory; only true byte-duplicates among them are in the delete list. The theater selfie (Dec 8, new) is a singleton.
- **Contacts** — untouched. The protected three (Aaron Wharton, Christopher Snyder, Lindsay Sembrat) are unrelated to this plan.
- **The linked DB, the photos DB, the video staging DB** — the DBs are not deleted. After the file deletion, the DB rows for deleted files are marked (not silently dropped) so the record stays consistent.

## 7. Route for each deletion

| Target | Route | Who |
|---|---|---|
| 153 duplicate video files (workspace) | Delete the file on disk, then mark the row in the video staging DB / linked DB | Eve, after Robert's tap on the list |
| 72 duplicate photo files (workspace) | Delete the file on disk, then mark the row in the photos DB / linked DB | Eve, after Robert's tap on the list |
| Duplicate photos *inside* iCloud | Photos app → Duplicates (Route A) or iCloud.com → Duplicates (Route B), then empty Recently Deleted | Robert's hands (device / browser) |
| Anything else | Not in this plan — no other deletion is authorized by it | — |

## 8. The tap needed

Robert taps the list (or a part of it) before any deletion. The tap can be:
- **"Delete all 225 workspace duplicates (3.55 GiB)"** — the full list.
- **"Delete the 153 videos only (3.53 GiB)"** — videos are 99% of the space.
- **"Delete the 72 photos only (21.1 MiB)"** — photos are a small win.
- Any subset by group (the CSVs are the line items).

After the tap, Eve re-verifies every keeper exists, deletes the listed files, marks the DB rows, and reports the actual space recovered. The iCloud side stays his hands (Routes A/B above) — Eve cannot do it from the VM.

---
*Plan prepared Dec 8, 2026, 4:11 PM EST. Sources: photos DB (`~/workspace/photos/photos-2026-11-27.db`), video staging DB (`~/workspace/combined/video-inventory-staging-2026-12-08.db`), live audit (`~/workspace/your_files/live-audit-2026-12-08.md`). Nothing deleted in preparing this plan.*

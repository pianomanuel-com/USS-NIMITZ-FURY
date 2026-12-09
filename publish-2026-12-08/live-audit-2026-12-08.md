# Live Audit — USS-NIMITZ-FURY / ManuelOps

**A living audit, not a snapshot.** This file refreshes from the linked database. Every count below names when it was read and from which table, so it can be re-verified by re-running the same query.

- **Last refreshed:** December 8, 2026, 3:58 PM EST (20:58 UTC) — video staging inventory complete (282 files, 129 unique). Counts below were read from the linked DB at 3:51 PM EST; the video figures are from the staging inventory completed 3:58 PM EST.
- **Previous audit:** the one-time full audit, `~/workspace/your_files/full-audit-2026-12-08.md` (Dec 8, 2026). This live audit supersedes it as the tracking document; the full audit remains the dated baseline.
- **Auditor:** Eve (agent) — read-only. Nothing was pushed, published, committed, deleted, renamed, or sent to make this audit.

## How it refreshes (the live engine)

Two engines keep this audit live:

1. **The linked-DB sync runs** (`dbmgmt_sync_runs` in the linked DB). The hourly light sync and the daily full sync (change detection on path + size + mtime + sha256, read-only on sources) are the revision-history engine for the whole data layer. Every sync run writes a row to `dbmgmt_sync_runs` and every Insert/Update/Retire/Merge writes to `dbmgmt_catalog_change_log` (never Delete). After each sync run, the live audit refreshes by re-querying the linked DB and rewriting the counts below.
2. **The release book.** Each release-book edition (Edition 64 next) carries this audit's headline counts. The live audit and the release book cross-reference: the audit is the checkable detail, the book is the dated record.

**Refresh triggers:**
- After every hourly light sync run (counts re-read, `Last refreshed` updated).
- After every daily full sync run (full re-read + a dated change note appended to §7).
- On demand (manual refresh — re-run the queries in §8 and rewrite the counts).
- **Not yet running:** `dbmgmt_sync_runs` is 0 rows and `dbmgmt_catalog_change_log` is 0 rows — the sync script and cron are not yet created (they follow the linked-DB build verification). Until the first sync run lands, this audit refreshes manually. The build is at stage 6_md (see §3).

**Refresh script (to be wired to the sync job):** a script that opens the linked DB read-only, runs the queries in §8, rewrites the counts in §1–§2 and the `Last refreshed` line, and appends a dated change note to §7 when any count moves. It never writes to the linked DB, never touches sources, and never sends anything.

## 1. Live counts (read Dec 8, 2026, 3:51 PM EST from the linked DB)

| Measure | Live value | Linked-DB source | Status |
|---|---|---|---|
| Markdown files imported | 9,462 (9,451 Imported, 1 Missing, 10 SecretSkipped) | `dbmgmt_markdown_files` | Done (stage 6_md) |
| PDF files imported | 0 | `dbmgmt_pdf_files` | Pending — coordinator's next stage |
| Document files imported | 0 | `dbmgmt_document_files` | Pending |
| Music files imported | 0 | `dbmgmt_music_files` | Pending |
| Video files imported | 0 in linked DB; staging complete: 282 files, 129 unique | `dbmgmt_video_files` (0) / staging `video-inventory-staging-2026-12-08.db` (282) | Staging done — coordinator merges it (see §2) |
| Created sites imported | 0 | `dbmgmt_sites` | Pending |
| File content (deduped by sha256) | 4,843 | `dbmgmt_file_content` | Done |
| Source databases catalogued | 185 DBs, 2,653 tables | `dbmgmt_source_files` / `dbmgmt_managed_tables` | Done (stage 1_catalog) |
| Cross-tags / locations | 3,062 tags, 3,788 locations | `dbmgmt_cross_tags` / `dbmgmt_cross_tag_locations` | Done (stage 2_crosstags) |
| LPM user stories | 1,200 (US-0001–US-1200) | `dbmgmt_user_stories` | Done (stage 3_lpm) |
| Photos linked | 11,661 (11,470 photo, 191 video) | `photos__photos` | Done — linked, not copied |
| Photo EXIF metadata rows | 4,651 | `photos__photo_meta` | Done — linked |
| Photo-to-memory matches | 1,053 | `photos__memory_match` | Done — linked |
| Photos with a date taken | 512 (range 2000-12-31 to 2026-11-21) | `photos__photos` | Done — linked |
| Jira issues indexed | 1,803 | `jira_index__issues` | Done (core copy) |
| TTS stories / recordings / items | 41 / 108 / 1,024 | `tts__stories` / `tts__recordings` / `tts__items` | Done (core copy) |
| Conversations / messages | 13 / 0 | `conversations__conversations` / `conversations__messages` | Messages not yet copied (0 rows) — flagged |
| Sync runs | 0 | `dbmgmt_sync_runs` | Not yet running |
| Catalog change log rows | 0 | `dbmgmt_catalog_change_log` | Not yet running |
| Macro snapshot rows | 0 | `dbmgmt_macro_snapshot` | Pending — dynamic Level 2 view not yet built |

**Note on the .md count:** the full audit said 9,450 `.md` files on disk; the linked DB holds 9,462 rows (9,451 Imported + 1 Missing + 10 SecretSkipped). The 12-row difference is the import's own accounting (11 skipped/missing + 1 extra found by the import scan). The import scan is the authority; the disk count was the estimate.

**Note on conversations/messages:** the conversation import store holds 13 conversations and 6,550 messages (Oct 14–Dec 1, with a gap needing paging), but the linked DB's `conversations__messages` is 0 rows — the messages were not copied in the core copy (stage 4_core_copy: 61 tables, 43,036 rows, 4 skipped). Flagged for the coordinator: the messages are the gap.

## 2. Photos + videos import (metadata only — Dec 8, 2026)

**Rule:** metadata only (dates, times, ID3/EXIF tags, file paths, file sizes). No photo/video bytes are copied. Files stay in place. The photo/video bytes live on the external drives by design, and the disk quota is a blocker.

### Photos — DONE (linked, verified Dec 8, 3:51 PM EST)
- **Source:** `~/workspace/photos/photos-2026-11-27.db` (12 MB) — 4 tables.
- **Linked into the linked DB** as `photos__photos` (11,661), `photos__photo_meta` (4,651), `photos__memory_match` (1,053), `photos__sources` (8). Verified: the linked counts match the source exactly (11,661 / 4,651 / 1,053 / 8).
- **Breakdown:** kind photo 11,470, video 191. Category: generated 6,953, personal 4,481, artifact 171, other 56. Source: local_workspace 7,138, macbook_pro_m1 4,085, iphone_uploads 244, user_uploads 84, your_files 81, google_drive 29.
- **Date coverage:** 512 photos have `date_taken` (2000-12-31 to 2026-11-21). 562 photo_meta rows have an EXIF date. 268 have GPS. 156 have a description (most are "Screenshot"; only the YWAM pair carry a real description). 4 have keywords.
- **What was NOT imported:** the photo/video bytes (by design — metadata only). 11,149 photos have no `date_taken` (they carry only a filename/mtime date, if any). Nothing was deleted or moved.

### Videos — DONE (staging inventory complete, Dec 8, 2026, 3:58 PM EST)
- **On disk:** 282 video files found in `~/workspace` (excluding node_modules/.git), 16,556,565,867 bytes (15.42 GB). The full audit said 275 videos / 16 GB — the 282 count is the complete on-disk scan.
- **Unique videos (by sha256): 129.** Unique-content bytes: 12,769,984,251 (~11.89 GiB). So ~3.55 GiB is duplicate copies.
- **Duplicates:** 65 duplicate groups covering 218 files; 153 extra copies beyond one per unique video; 64 singletons. Group sizes: 30 pairs, 1 triple, 24 groups of 4, 5 groups of 5, 3 groups of 6, 2 groups of 8. Largest groups (8 copies each): the 52 s marketing video (`c50ea51a…`, 14,173,159 bytes) and `6e7237f4…`.
- **Top mirrored locations:** `photos/imported/` holds 96 files (user_uploads 31, iphone_uploads 29, macbook_pro_m1 25, your_files 7, google_drive 2, local_workspace 2) mirroring `user/` (68 files: `user/files/` + `user/media_library/video/`) and `.jarvis/` (40 files, incl. the mac-archive-pull tree). Other clusters: avatars 17, tts-player 15, demo-video 8, ship-build 8, ship-layout-v1 7, your_files 7, imagine_media 5.
- **Status:** 280 Imported, 2 Unreadable, 0 Missing. Total duration: 48,277.6 s (~13.4 h) across all copies; 38,100.3 s (~10.6 h) unique. Codecs: h264 168, hevc 107, prores 3, vp9 2. Audio: aac 219, none 60, pcm_s32le 3. Top resolutions: 1280×720 (74), 1920×1080 (50), 2816×1584 (31), 720×544 (19), 720×1280 (19).
- **Unreadable (2 files, one unique video, both copies broken):** `My Eagles.MOV` (282,229,020 bytes, ~269 MB) in `.jarvis/mac-archive-pull/100.119.222.75:8445/Desktop/` and in `photos/imported/macbook_pro_m1/.jarvis/mac-archive-pull/...` — ffprobe returned no parseable metadata (likely truncated/corrupt). Both copies are the same broken bytes, so **no good copy exists anywhere in the workspace. This is the only lost video found.** Flagged for Robert.
- **Staging inventory:** complete. `~/workspace/combined/video-inventory-staging-2026-12-08.db`, table `video_files`, 282 rows, `PRAGMA integrity_check` = ok. Schema mirrors `dbmgmt_video_files` (path, size_bytes, mtime_utc, sha256, format, duration_seconds, width, height, video_codec, audio_codec, status, first_seen_utc, last_seen_utc). Merge via `INSERT OR IGNORE ... SELECT` keyed on path. The 2 Unreadable rows carry sha256 + size but NULL format/duration/dimensions/codecs — keep them as-is (they are real files with a known hash), do not drop them. The linked DB's `dbmgmt_video_files` is still 0 rows — the linked-DB coordinator owns that table and merges the staging inventory when it reaches the video stage. **This avoided duplicating or racing the coordinator's build.** The linked DB was not touched by the inventory (no writes, no opens for write).
- **The 191 video rows already in the photos DB** (kind='video', 190 with duration_sec, 0 with date_taken) are the photos DB's video records. They are linked in the linked DB as part of `photos__photos`. The staging inventory covers all 282 on-disk video files (including the 191 and the ~91 not in the photos DB).
- **The 6 marketing videos** (`~/workspace/user/media_library/video/` — theater selfie, plane cockpit, Level Three, starship ×2, Bridge by Me) are in the staging inventory. **Dating correction:** the pack dates to **Nov 6, 2026, 02:37–04:21 UTC** (five of the six, in two tight clusters ~02:37–02:44 and 04:21) — not Dec 8. Only the theater selfie (`2a48e83a…`, 1.7 s, 720×1280) is new, created **Dec 8, 20:44 UTC**. Four `user/files/` re-uploads at 20:43 UTC today suggest the pack was re-staged today, but the underlying assets are Nov 6. Note: the plane-cockpit video is PRIVATE — never for public marketing.
- **What was NOT imported:** the video bytes (by design — metadata only). No video was copied, moved, or deleted.

## 3. Linked-DB build progress (stages completed)

| Stage | Completed (UTC) | Detail |
|---|---|---|
| 0_schema | Dec 8, 20:41 | 20 dbmgmt tables from V3 + story + new tables |
| 1_catalog | Dec 8, 20:41 | 185 DBs, 2,653 tables, 0 failed |
| 2_crosstags | Dec 8, 20:41 | 3,062 tags, 3,788 locs, 409 provenance links |
| 3_lpm | Dec 8, 20:44 | 1,200 LPM inserted, 0 duplicates, 0 validation failures |
| 4_core_copy | Dec 8, 20:49 | 61 tables, 43,036 rows, 4 skipped |
| 5_v3_content | Dec 8, 20:49 | Copied V3 dbmgmt content tables |
| 6_md | Dec 8, 20:50 | 9,451 imported, 10 secret, 1 missing |

**Pending stages (coordinator):** PDF import, document import, music import, video import (merges the staging inventory), created-sites import, dynamic second-level macro view (`dbmgmt_macro_snapshot`), sync script, verification, hourly light + daily full sync cron. No sync runs yet.

## 4. New timeline points (from photo/video metadata — Dec 8, 2026)

Two new, verifiable timeline points were created from the photos/videos metadata. Each is dated, sourced, and marked NEW. They are filed in the timeline (`~/memory/robert-manuel-timeline-2026-12-08.md`, "New points — from photo/video metadata, Dec 8, 2026") and mirrored in the Timeline section of `~/MEMORY.md`.

1. **Feb 1, 2014 — YWAM mission trip to Juárez, Mexico (year now dated).** Two mission-team photos (`ywam-juarez-el-paso-team-close.jpg`, `ywam-juarez-el-paso-team-wide.jpg`) carry EXIF `2014:02:01 15:46:43` and `2014:02:01 15:46:32`, with the description "Youth With A Mission - El Paso-Juarez Office / Outreach Center, 4444 Edgar Park Ave. Mission team photograph from the library of Joseph Robert Manuel IV." The memory-match is filename, high confidence (8 rows across duplicate copies). **This fills the OPEN bracket question "the Juárez trip year" in the timeline.** The timeline's OPEN item is updated to "Juárez trip year: Feb 2014 (dated from the YWAM team photos' EXIF)."
2. **Nov 27, 2026 — Rodgon TV stills sent (SketchBook Club Vol 3; Brain Farts Vol 4 in Clip Studio Paint).** Seven photos, filename_context, high confidence, dated 2026-11-27. Sent by Robert in chat Nov 27, 2026. Same day as Autobiography Draft 1 distilled into memory.

**What was NOT made into timeline points (and why):** 1,038 of the 1,053 memory-match rows are LOW-confidence `date_range` buckets (SQA career from 2011: 486; Bayer Indianola from 2014: 457; St. Stephen's: 26; Computer Housecall: 26; Geneva College: 24; Grace Church Edgeworth: 11; Christ Church at Grove Farm: 8). A date-range bucket only says "this photo falls inside the years of that role" — it is not an event, so it does not become a timeline point. The 512 dated photos are mostly screenshots (descriptions are "Screenshot") and unnamed bursts (e.g. IMG_2346–IMG_2442, Oct 9, 2026, ~40 photos in 30 minutes; IMG_2346–IMG_2442 is a photo session whose subject is not named in the metadata). A dated photo without a named event is photo evidence, not a timeline event — it is recorded in the import (§2) and in the photo-evidence index (§5), not as a timeline point. Only named, dated, sourced events become timeline points.

## 5. Photo-evidence index (dated clusters, for the timeline to reference)

Dated-photo clusters the timeline can point to (photo evidence, not events). Counts are from `photos.date_taken`.

| Date / cluster | Photos | What the metadata says |
|---|---|---|
| Dec 31, 2000, 19:10 | 1 | Earliest dated photo. Canon PowerShot S100. |
| Dec 25, 2006, 04:53 | 1 | Christmas Day 2006. |
| Dec 24, 2008, 20:38 | 1 | Christmas Eve 2008. |
| Jul 15, 2011, 19:19–19:21 | 4 | Burst of 4. |
| May 17, 2007, 17:13–17:37 | 4 | Burst of 4. |
| Dec 4, 2004, 16:26–16:35 | 3 | Burst of 3. |
| Oct 9, 2026, 15:00–15:30 | ~40 | IMG_2346–IMG_2442. A photo session (subject not named in metadata). |
| Aug 22, 2026, 15:49–15:52 | 4 | head-studies, profile-study, sheet, closeup — at home (GPS 40.5319, -80.1942). Avatar/head-study session. |
| Sep 27, 2026, 14:44–14:56 | 8 | At home (GPS 40.5319, -80.1942). |
| Oct 13, 2026, 18:13–18:14 | 3 | GPS 40.4780, -80.1935 (off home — Coraopolis/Moon Township area). |
| Oct 27, 2026, 17:47 | 1 | At home. |
| Nov 18, 2026, 18:42 | 1 | At home. |
| Nov 21, 2026, 17:51 | 1 | Latest dated photo. |

Most GPS-tagged photos are at home (40.5319, -80.1942, Moon Township). The Oct 13, 2026 cluster is the only dated set off home in this index.

## 6. The timeline as the tracker

The timeline (`~/memory/robert-manuel-timeline-2026-12-08.md`, mirrored in `~/MEMORY.md`) is now the single place that tracks all of it:

- **Life events (1966–2026):** the two-column music/engineering timeline, with the two new points above (YWAM Feb 2014, Rodgon Nov 27, 2026) filed under "New points — from photo/video metadata, Dec 8, 2026."
- **The import:** the timeline records Dec 8, 2026 as the photos/videos metadata import (11,661 photos linked, 282 videos inventoried, metadata only, bytes on the external drives).
- **The live audit:** the timeline records Dec 8, 2026 as the live audit's start (this file), with its refresh engine (hourly light + daily full sync, release book Edition 64 next).
- **Open questions the metadata answered:** the Juárez trip year (Feb 2014) is now dated; the remaining OPEN items (St. Stephen's years, degree title, master's completion/title, how/when he met and married Maggie, the third piano teacher, the Lutheran church name in Miami, which SQA job meant the most) stay open — they are his to answer, not the metadata's.

**Rule:** the timeline only gains points that are dated, sourced, and named. A photo date alone is evidence (§5), not an event (§4). Corrections are new versions with dated notes — history is never rewritten or deleted.

## 7. Change log (dated notes — appended on every refresh)

- **Dec 8, 2026, 3:51 PM EST — Live audit created.** Baseline counts read from the linked DB (stage 6_md). Photos linked (11,661). Video staging inventory being built (282 files, 15.42 GB, metadata only). Two new timeline points filed (YWAM Feb 1, 2014; Rodgon Nov 27, 2026). Sync engine not yet running (0 sync runs) — refresh is manual until the sync script + cron land.
- **Dec 8, 2026, 3:58 PM EST — Video staging inventory complete.** 282 files, 129 unique (by sha256), 12.77 GB unique, ~3.55 GB duplicates; 280 Imported, 2 Unreadable (My Eagles.MOV, both copies broken, no good copy anywhere — the only lost video found); 65 duplicate groups, 153 extra copies. Marketing pack dated Nov 6, 2026 (not Dec 8) — only the theater selfie is new today. Staging DB integrity ok; ready for the coordinator to merge into `dbmgmt_video_files`.

## 8. Refresh queries (re-run these against the linked DB to refresh §1)

```sql
-- Linked DB: ~/workspace/combined/combined-2026-12-08-linked.db (read-only)
SELECT 'md', COUNT(*) FROM dbmgmt_markdown_files;
SELECT 'pdf', COUNT(*) FROM dbmgmt_pdf_files;
SELECT 'docs', COUNT(*) FROM dbmgmt_document_files;
SELECT 'music', COUNT(*) FROM dbmgmt_music_files;
SELECT 'videos', COUNT(*) FROM dbmgmt_video_files;
SELECT 'sites', COUNT(*) FROM dbmgmt_sites;
SELECT 'file_content', COUNT(*) FROM dbmgmt_file_content;
SELECT 'source_files', COUNT(*) FROM dbmgmt_source_files;
SELECT 'photos', COUNT(*) FROM photos__photos;
SELECT 'photo_meta', COUNT(*) FROM photos__photo_meta;
SELECT 'memory_match', COUNT(*) FROM photos__memory_match;
SELECT 'jira_issues', COUNT(*) FROM jira_index__issues;
SELECT 'tts_stories', COUNT(*) FROM tts__stories;
SELECT 'tts_recordings', COUNT(*) FROM tts__recordings;
SELECT 'tts_items', COUNT(*) FROM tts__items;
SELECT 'sync_runs', COUNT(*) FROM dbmgmt_sync_runs;
SELECT 'change_log', COUNT(*) FROM dbmgmt_catalog_change_log;
SELECT 'macro_snapshot', COUNT(*) FROM dbmgmt_macro_snapshot;
SELECT stage, completed_utc, detail FROM dbmgmt_build_stages ORDER BY rowid;
SELECT run_kind, started_utc, ended_utc, dbs_scanned, dbs_changed, files_imported, errors FROM dbmgmt_sync_runs ORDER BY sync_run_id DESC LIMIT 5;
```

**Verification note:** the Dec 8 full audit's Jira/Confluence totals (~3,800 issues, ~730 pages) are record-based, not live — the linked DB's `jira_index__issues` (1,803) is the USS-project index, not the all-orgs total. The live audit reports the linked-DB figure and does not restate the record-based total as live.

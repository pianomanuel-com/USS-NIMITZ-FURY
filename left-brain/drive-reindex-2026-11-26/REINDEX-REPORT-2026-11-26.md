# Google Drive Reindex — 2026-11-26

**Account:** pianomanuel@gmail.com (Google Drive connector, status: connected)
**Run:** 2026-11-26 ~1:42 PM EST, read-only. Nothing in Drive, GitHub, Jira, or Confluence was changed; nothing was published or uploaded.
**Raw inventory:** `INVENTORY-2026-11-26.jsonl` in this folder (785 entries, one JSON object per file/folder).
**Prior index compared against:** `~/workspace/drive-reindex-2026-11-22/` (`INVENTORY-2026-11-22.jsonl`, 777 entries). Prior index history untouched.

## Headline counts

| | Nov 22 | Nov 26 | Change |
|---|---|---|---|
| Total Drive entries (non-trashed) | 777 | **785** | +8 |
| Folders | 348 | 348 | 0 |
| Files | 429 | 437 | +8 |
| Total file size | 716,763,020 B (~0.72 GB) | **717,274,897 B (~0.72 GB)** | +511,877 B |
| MP3s in Drive | 12 | 12 | 0 |
| Duplicate file names | 42 | 42 | 0 |

Top containers by entry count: ManuelOps 176, Oct 20 q026 130, USS-NIMITZ-FURY 81, ALPHA_1.0_2026-09-22 28, Sacred Sheet music 24, Christmas Eve 2006 20.

## 1. New items since Nov 22 (8 — all new IDs)

Nothing was deleted, nothing was modified in place, nothing moved (0 gone, 0 modified, 0 moved by ID).

| Drive path | Type | Size | Modified (EST) |
|---|---|---|---|
| `ManuelOps_Daily_Increment_2026-11-23.txt` | text | 1,231 B | Nov 23, 9:49 AM |
| `ManuelOps_Daily_Increment_2026-11-24.txt` | text | 1,232 B | Nov 24, 9:36 AM |
| `ManuelOps_Daily_Increment_2026-11-25.txt` | text | 1,188 B | Nov 25, 9:38 AM |
| `ManuelOps_Daily_Increment_2026-11-26.txt` | text | 1,188 B | Nov 26, 9:42 AM |
| `1tts-Eve /eve-import-2026-11-22.md` | markdown | 3,663 B | Nov 22, 7:21 PM |
| `Oct 20 q026/LOCAL GIT REPO/USS-NIMITZ-FURY/USS-NIMITZ-FURY/TTS-Wiki/eve-import-2026-11-22-mirror.md` | markdown | 3,663 B | Nov 22, 7:21 PM |
| `1tts-Eve /tts-database-2026-11-22.db` | database | 249,856 B | Nov 22, 7:25 PM |
| `Oct 20 q026/LOCAL GIT REPO/USS-NIMITZ-FURY/USS-NIMITZ-FURY/TTS-Wiki/tts-database-2026-11-22-mirror.db` | database | 249,856 B | Nov 22, 7:25 PM |

Assessment: the 4 daily increments are the standing daily pattern (one per day, same as Nov 17–22) — routine logs, no ticket warranted. The eve-import `.md` pair and the `.db` pair are mirrors of each other (same sizes, uploaded minutes apart on Nov 22 evening, just after the Nov 22 reindex ran) — Drive snapshots of the Nov 22 TTS database state, already covered by the Nov 22 reindex + TTS import manifest. **The 2 `.db` files are databases: excluded from GitHub by standing rule, never for import/publish.** None of the 8 is a new piece of work needing a fresh Jira ticket or Confluence page.

## 2. Largest files

| Drive path | Size |
|---|---|
| `/Copy of Builder - Session 01.mp4` | 458,025,119 B (~437 MB) |
| `/GrokBot-Backup-2026-10-15/GrokBot-Backup-2026-10-15.tar.gz.gpg.part00` | 62,914,560 B |
| `/GrokBot-Backup-2026-10-15/GrokBot-Backup-2026-10-15.tar.gz.gpg.part01` | 45,955,953 B |
| `/NativeTavern Backups/NativeTavern_cloud_backup_2026-10-05_15-36-30.ntm` | 19,497,893 B |
| `/NativeTavern Backups/NativeTavern_cloud_backup_2026-10-05_14-24-10.ntm` | 18,469,602 B |
| `/Tavo_backup_v1.9.0_20261105T1630.tbk` | 10,857,228 B |

## 3. Integrity flags (unchanged from Nov 22)

- **Genuinely empty files (0 bytes): 3, same three** — `ALPHA_1.0_2026-09-22/EXPORTS/Reports/MIRROR_REPORT_2026-10-23.md` and two copies of `MIRROR_MANIFEST_2026-10-23.json`. Empty mirror artifacts from Oct 23; not data loss.
- **Duplicate file names: 42, unchanged** (68 extra copies). Same set as Nov 22 (TTS-001 ×3, hold-segment ×2, Phoenix_Flare ×2, `Manuel_Contacts_Cleaned_2026-09-09.xlsx` ×3, Zephyr batch2 near-dupes, `tts-stories-compiled` variants, `STANDUP.md` ×7 by date). Counting folders + `_vti_cnf` system files, 92 names occur more than once — the file-only count is the comparable figure (42).
- No other zero-byte or corrupt files found by metadata. MP3s were not re-decoded this run (12, unchanged since Nov 22, all verified decodable then).

## 4. Internal link check (this run)

Checked, nothing silently fixed — all results below are as found:

- **Drive index itself:** all 785 entries resolve; every parent ID in the inventory exists (0 unknown parents); 0 IDs from the Nov 22 inventory are gone.
- **Drive IDs cited in `~/workspace/tts/drive-import-2026-11-22/MANIFEST-2026-11-22.md`:** 22/22 still in Drive.
- **SMART-LINKS.md (Nov 22) local paths:** 6/6 present — `drive-reindex-2026-11-22/REINDEX-REPORT.md`, `INVENTORY-2026-11-22.jsonl`, `three-page-site/index.html`, `bridge.html`, `listen.html`, `ts-spaces/two-tts/index.html`; all 15 audio tracks present in `three-page-site/audio/`.
- **Master DB report (`~/workspace/master-db/master-2026-11-22.report.md`):** `master-2026-11-22.db`, `build-master-2026-11-22.py`, and `~/workspace/keeper-publish-staging/` all present.
- **TTS database (`~/workspace/tts/tts-database-2026-11-22.db`):** 85/85 recording files present on disk; 4/4 persona + character sample files present (paths are workspace-root-relative, e.g. `tts/personas/eve-public-persona-2026-11-22.mp3`).
- **Bookmarks canonical vs restructured:** both hold 3,107 entries with identical internal/local URL sets (80). No file added or lost in the restructure.
- **Unverifiable from this VM (not broken — flagged, not fixed):**
  - 19 `file://` bookmark URLs point at his Mac paths (`/Users/pianomanuel/Desktop/...`, `/Users/pianomanuel/ManuelOps/...`, etc.); 2 of them use `/Users/robertmanuel/` (an older username) and may be stale. They cannot be checked from the VM — needs his Mac.
  - `http://127.0.0.1:8080/` and `pianomanuel.com:8444` / `:8080` bookmark links point at local dev services, not verifiable from here.
  - External links (Confluence, Jira, muse.ai, github.com) were **not** re-fetched this run — no live-browser access from this task. The Nov 22 SMART-LINKS verification notes still stand.

**Broken links found: none.** Everything checked above resolves; the only open items are the Mac-local bookmark paths, which need his Mac to verify.

## 5. What would need Git / Jira / Confluence (per standing orders — NOT created)

- **New Jira ticket + new Confluence page per piece of work:** none of the 8 new Drive items qualifies as a new piece of work (see §1). No tickets or pages created.
- **Git:** the Nov 24 work push to `pianomanuel/USS-NIMITZ-FURY` main is already done (commits b619b329 + ac35408, Nov 26). The 2 new `.db` files are excluded from Git by rule. The 4 daily increments are routine logs, not repo material.
- **Upload destination:** still undecided — nothing uploaded anywhere in this run. Awaiting Robert naming the destination.

## 6. Method note

- Paged `drive files list` (pageSize 1000, `trashed=false`, fields id/name/mimeType/parents/createdTime/modifiedTime/size/webViewLink/owners) — 2 pages, 785 entries. Paths resolved via parent IDs; the My Drive root parent ID resolves as `/`.
- Diff by Drive file ID against `INVENTORY-2026-11-22.jsonl` (777 entries).
- No Drive file content was opened or read beyond names, sizes, dates, and MIME types. No private story text is quoted in this report.

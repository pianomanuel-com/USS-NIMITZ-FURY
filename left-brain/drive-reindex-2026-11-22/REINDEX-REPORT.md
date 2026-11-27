# Google Drive Reindex — 2026-11-22

**Account:** pianomanuel@gmail.com (Google Drive connector, status: connected)
**Run:** 2026-11-22 ~3:48–3:50 PM EST, read-only. Nothing in Drive, GitHub, Jira, or Confluence was changed; nothing was published or uploaded.
**Raw inventory:** `INVENTORY-2026-11-22.jsonl` in this folder (777 entries, one JSON object per file/folder).
**Prior index compared against:** `~/workspace/drive-import-2026-11-16/` (`INVENTORY.md` + `CHECKSUMS.md5`, 67 files) and the local TTS collection under `~/workspace/tts/` (252 files, 82 MP3s).

## Headline counts

| | Count |
|---|---|
| Total Drive entries (non-trashed) | **777** |
| Folders | 348 |
| Files | 429 |
| Total file size | **716,763,020 B (~0.72 GB)** |
| MP3s in Drive | 12 |
| Story-ish files in Drive (pdf/docx/txt/md/html) | 193 |
| Files modified since the Nov 16 index | 18 |
| Duplicate file names in Drive | 42 names |

Top containers by file count: ManuelOps 160, USS-NIMITZ-FURY 72, "Oct 20 q026" 37, TTS Deck 13 12. The rest is a long tail of root-level files and small folders.

## 1. The consolidation — what moved since Nov 16

Robert consolidated the three folders the Nov 16 index covered. **Nothing was lost; the files moved.**

| Nov 16 location | Nov 22 location |
|---|---|
| `TTS/` (63 files) | `USS-NIMITZ-FURY/TTS/` |
| `TTS-Wiki/` (3 files) | `Oct 20 q026/LOCAL GIT REPO/USS-NIMITZ-FURY/USS-NIMITZ-FURY/TTS-Wiki/` |
| `1tts-Eve/` (1 file) | `1tts-Eve /` (same name with a trailing space — note the space) |

Verification: all 67 Nov 16 files are accounted for (66 by exact path-suffix match, 1 in the renamed `1tts-Eve ` folder). Every matched file's size is identical to the Nov 16 local copy, and every one of the 7 Nov 16 MP3s downloaded from its new Drive location has an **md5 identical to the Nov 16 checksum**. No Nov 16 file changed content.

## 2. New / changed / missing vs Nov 16

- **Missing: 0.** Every Nov 16 file survives at a new path (see §1).
- **Changed content: 0** within the indexed set (sizes + md5s all match).
- **New files in Drive since Nov 16 (modified Nov 17–22): 18**, of which the notable ones are:
  - `USS-NIMITZ-FURY/USS-NIMITZ-FURY Marketing Campaign Draft 2 (2026-11-16)` (Google Doc, Nov 17) — **new draft; index only, do not publish** (Draft 1 is KAN-107, DRAFT ONLY, author unknown).
  - Five copies of Marketing Campaign Draft 1 (Google Doc + .docx + copies, Nov 17) — same proliferation pattern as the TTS compiles.
  - `Robert Manuel - Autobiography (Draft 1)` (Google Doc, Nov 17).
  - `Oct 20 q026/LOCAL GIT REPO/.../TTS-Wiki/2026-11-16-KAN-user-stories.xlsx` and `2026-11-18-KAN-user-stories.xlsx` + `.csv` (Nov 17–18).
  - `Saved from Chrome/6.patch` (Nov 18).
  - Daily `ManuelOps_Daily_Increment_YYYY-MM-DD.txt` files, Nov 17–22 (one per day, ~1.2 KB each).
- **New in the USS-NIMITZ-FURY folder, predating Nov 16 but outside the old index scope:** Zephyr test-case files (`zephyr-testcases-nimitz-fury.csv/.xlsx` + `Zephyr/` batch2 csv/xlsx, Oct 9–11), `USS-NIMITZ-FURY Ship & Crew Record v1` (Oct 16), and the podcast MP3 (below).
- **Not in the old index and still not indexed anywhere local:** `USS-NIMITZ-FURY Podcast/nimitz-fury-ep1-meet-the-crew.mp3` (Oct 11).

## 3. MP3 inventory — Drive (12 files, all verified decodable)

All 12 were downloaded to a temp dir and probed with ffprobe: every file's downloaded size matches Drive metadata exactly and every file decodes with a sane duration. No zero-byte or undecodable MP3.

| Drive path | Size | Duration |
|---|---|---|
| `1tts-Eve /eve-hold-segment.mp3` | 441,216 B | 0:28 |
| `Oct 20 q026/.../TTS-Wiki/Eve-Hold-Segment.mp3` | 441,216 B | 0:28 |
| `USS-NIMITZ-FURY/TTS/ani-sample.mp3` | 77,568 B | 0:05 |
| `USS-NIMITZ-FURY/TTS/audio/TTS-001_Robert_Mind_Surrender_Eve.mp3` | 5,948,928 B | 6:12 |
| `USS-NIMITZ-FURY/TTS/audio/TTS-002_Castle_L3_L4.mp3` | 1,695,360 B | 1:46 |
| `USS-NIMITZ-FURY/TTS/eve-live-sample.mp3` | 92,928 B | 0:06 |
| `USS-NIMITZ-FURY/TTS/valentine-sample.mp3` | 87,936 B | 0:05 |
| `ManuelOps/TTS-001_Robert_Mind_Surrender_Eve.mp3` | 5,948,928 B | 6:12 |
| `TTS Deck 13/TTS-001_Robert_Mind_Surrender_Eve.mp3` | 5,948,928 B | 6:12 |
| `TTS Deck 13/Phoenix_Flare_commish_eve.mp3` | 250,368 B | 0:16 |
| `Phoenix_Flare_PRIVATE/03_AUDIO_NATIVE/Phoenix_Flare_commish_eve.mp3` | 250,368 B | 0:16 |
| `USS-NIMITZ-FURY Podcast/nimitz-fury-ep1-meet-the-crew.mp3` | 7,671,596 B | 7:59 |

The two hold-segment copies and the three TTS-001 copies are md5-identical to the Nov 16 checksums. The two Phoenix_Flare copies are md5-identical to each other.

## 4. MP3 ↔ story consistency

**Matched pairs (audio + text in Drive):**
- TTS-001 audio (6:12) ↔ `Robert_Mind_Surrender_TTS.txt` + `TTS-001_Robert_Mind_Surrender_Office.docx` — present in 3 Drive locations, all same bytes.
- TTS-002 audio (1:46) ↔ `TTS-002_Castle_L3_L4.pdf`.

**Story in Drive, audio local-only (not in Drive):**
- Surrender Hours Chapter One (pdf + docx in Drive) — audio exists only locally (`~/workspace/tts/compiled/` chapter-one renders, combined volume).
- Surrender Hours Chapter Two (`Surrender_Hours_Ch2_The_Thought_That_Stays.tts.txt` + 2 PDFs) — **no audio file with a matching name anywhere** (local vols 2–6 may cover it, but naming does not prove it — unverified pairing).
- USS Surrender Chapter 1 "The Door" (.docx) — audio local only: `USS-I-SURRENDER-01..15` / `USS-NIMITZ-FURY-01..15`.
- `the-surrender-trilogy-tts.txt` — audio local only (trilogy book renders + HOTTER renders).

**Audio in Drive, no story file by that name:**
- `Phoenix_Flare_commish_eve.mp3` (×2 locations) — no matching story file.
- `nimitz-fury-ep1-meet-the-crew.mp3` — no matching story file.

**Local TTS collection vs Drive:** local `~/workspace/tts/` holds 82 MP3s; only 10 of those names exist in Drive. The 70+ local-only MP3s are the newer renders (Floor 13 ×3, two-way scenes 1–3, compiled secret-room/unmatched sets, USS 15-track sets, HOTTER trilogy renders, samples, ShipStories-01). Direction of drift: **local is ahead of Drive for audio; Drive is the canonical home for the story texts.**

**Local duplicate worth knowing:** `uss-i-surrender/audio/USS-I-SURRENDER-01..15.mp3` and `uss-surrender/audio/USS-NIMITZ-FURY-01..15.mp3` are **byte-identical sets — all 15 tracks md5-identical**, i.e. the same ~124 MB held twice under two names. Candidate for a single canonical copy on import (keep both until Robert picks the canonical name).

## 5. Duplicates in Drive (42 duplicate names)

Mostly the same content mirrored across the consolidation (USS-NIMITZ-FURY/TTS vs TTS Deck 13 vs ManuelOps vs root). Highlights:
- TTS-001 ×3, `Robert_Mind_Surrender_TTS.txt` ×3, `Surrender-Training-TTS-Novels.zip` ×3 — same sizes, same content.
- `tts-stories-compiled` family: ~10 near-identical variants in `USS-NIMITZ-FURY/TTS/pdf/` and `/text/` (sizes 56,110 / 93,763 / 285,869 B etc.) — same proliferation as Nov 16, unchanged.
- `Manuel_Contacts_Cleaned_2026-09-09.xlsx` ×3 (two at 39,492 B, one at 74,488 B) — **contacts; excluded from any import/publish (see §7).**
- Zephyr `batch2.csv` ×2 (63,830 vs 63,798 B) and `batch2.xlsx` ×2 (28,047 vs 28,056 B) — near-identical versions; needs a diff to pick the canonical one.
- `STANDUP.md` ×7 and chart PNGs ×6 — different dates, legitimately distinct (not true duplicates).
- Marketing Campaign Draft 1 ×5 (see §2).

## 6. Integrity flags (non-MP3)

- **Genuinely empty files (0 bytes, real content files): 3** — `ALPHA_1.0_2026-09-22/EXPORTS/Reports/MIRROR_REPORT_2026-10-23.md` and two copies of `MIRROR_MANIFEST_2026-10-23.json`. Empty mirror artifacts from Oct 23; safe to treat as failed/empty writes, not data loss (the mirrored content lives elsewhere).
- **Size-0 but legitimate:** `MY Tts` (Apps Script project), `Google Earth/144 Jarod` (Earth item), and two `.pdf` Drive shortcuts — Google-native/shortcut items that report no size by design. Not errors.
- No other zero-byte or corrupt files found by metadata. (Only MP3s were decode-checked; docs/PDFs were inventoried by name/size only — no content was opened.)

## 7. Exclusions — never for import or publish

Found in Drive; **excluded from the proposed import list by standing rule** (databases and contacts never go to GitHub or any publish target):
- Contacts: `Manuel_Contacts_Cleaned_2026-09-09.xlsx` (×3), `Manuel_Contacts_Clean_188_2026-09-09.vcf`, `Contacts — cleaned 2026-09-09/iCloud Contacts Master - import steps 2026-09-10`, plus the `Keys/` contacts material below.
- Databases / SQL: `ManuelOps/DUMP_BETA_2026-09-19.sql`, `ManuelOps/ManuelOps_MSSQL_AI.sql`, `Oct 20 q026/pianomanel-com-sync/schema/tags_main.sql`, `ManuelOps/ManuelOps_BETA_2026-09-19.bak.sqlite`.
- Keys / encrypted: `Keys/contacts-post-dedupe.sqlite3.enc`, `Keys/contacts-post-dedupe.sql.enc`, `Keys/contacts-encryption-key.txt`. (Names only — contents never opened.)

## 8. Proposed import list — USS (Starship-Nimitz Fury) + private TTS site

**Proposed only. Nothing imported.** All copy-only, local-only; publish targets need Robert's tap.

**A. New in Drive since Nov 16 — import first:**
1. `Phoenix_Flare_commish_eve.mp3` (one canonical copy; it exists twice in Drive, md5-identical) → private TTS site audio.
2. `USS-NIMITZ-FURY Podcast/nimitz-fury-ep1-meet-the-crew.mp3` (7:59) → private TTS site audio.
3. `USS-NIMITZ-FURY/USS-NIMITZ-FURY Marketing Campaign Draft 2 (2026-11-16)` → USS index only (do not publish; Draft 1 is KAN-107 DRAFT ONLY).
4. `2026-11-16-KAN-user-stories.xlsx`, `2026-11-18-KAN-user-stories.xlsx/.csv` → USS index (Jira-side material).
5. `Robert Manuel - Autobiography (Draft 1)` → USS index only (draft, private).

**B. Re-point the local index to the consolidated paths (no re-download needed — content verified identical):**
- Canonical TTS source is now `USS-NIMITZ-FURY/TTS/` in Drive (63 files). Retire the stale top-level `TTS/`, `TTS-Wiki/`, `1tts-Eve/` paths in the local index; keep the local `drive-import-2026-11-16/` copy as-is (bytes verified identical).
- Canonical TTS-Wiki source is now under `Oct 20 q026/LOCAL GIT REPO/USS-NIMITZ-FURY/USS-NIMITZ-FURY/TTS-Wiki/`.

**C. Deduplication decisions needed from Robert (before import):**
- USS 15-track audio: keep `USS-I-SURRENDER-01..15` or `USS-NIMITZ-FURY-01..15` as canonical (byte-identical; ~124 MB duplicated locally).
- Zephyr batch2 csv/xlsx: two near-identical versions each — diff and pick one.
- `tts-stories-compiled` variants (~10): pick one canonical compile or keep as a version set.
- TTS-001 / hold-segment / Deck 13 files mirrored ×3 in Drive: import one canonical copy each, note the mirrors.

**D. Gaps to close (no action taken):**
- Surrender Hours Chapter Two has text but no confirmed matching audio — needs Robert or a listen-check to pair it with a local volume.
- The 70+ local-only MP3s are the bulk of the private TTS site's audio; they were never in Drive. Import direction for those is local → site, not Drive → site.

## 9. OneDrive status

**No OneDrive route exists on this machine.** Checked `/opt/hatch/connectors/` (no `onedrive`/`microsoft` connector), `~/workspace/custom-connectors/` (only chrome-devtools, desktop-commander, edge-webtools), and the workspace for a OneDrive CLI — none found. **No OneDrive sign-in was attempted.** That leg needs Robert's browser sign-in, out of scope for this task.

Note: several Drive filenames contain "(onedrive)" (e.g. `ch 1-3 tts (onedrive).pdf`, `tts-stories-compiled copy 2 (onedrive).pdf`) — those are just file names from an earlier OneDrive round-trip, not a live OneDrive connection.

## 10. Method note

- Paged `drive files list` (pageSize 1000, `trashed=false`) — 2 pages, 777 entries. Paths resolved via parent IDs.
- MP3 integrity: downloaded all 12 Drive MP3s to /tmp, verified byte size vs metadata, ran ffprobe, compared md5s to the Nov 16 manifest; temp copies deleted after.
- No Drive file content was opened or read beyond names, sizes, dates, and the MP3 decodes above. No private story text is quoted in this report.

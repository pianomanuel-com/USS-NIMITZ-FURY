# Stories + Bookmarks Inventory — Oct 20, 2026

Prep work only: assembled from local sources. Nothing built, nothing created or edited in Jira, nothing deleted.
Dataset: `~/workspace/stories-board/all-stories.json` (one record per story: key, title, type, status, epic/domain/layer, side, priority, labels, note, source provenance).

## STORIES — 1,012 records total

| Source | Records | Notes |
|---|---|---|
| `your_files/jira-overall-plan-2026-10-11.xlsx` — full Jira export pulled live Oct 11 ("All 355 PMC issues in the plan") | 355 | Backbone for PMC-1…PMC-360 era: key, type, status, priority, summary per issue |
| `your_files/Jira-Assigned-2026-10-14.md` — open items assigned to Robert (49 In Progress + 54 To Do) | 103 rows, **0 new keys** | All 103 already in the Oct 11 export; used to refresh status to Oct 14 and appended as provenance |
| Daily memory notes (`memory/2026-10-16/19/20.md`, people files) | 118 | Titled records for PMC-407, 602–609, 627, 631, 637–657, 834 + key-only records for the Oct 15 bulk creation (see below) |
| `mission500/mission500-stories.csv` (+ .md master, manifest) | 500 | The M500 set; domain/layer/type parsed from summaries + labels (10 domains × 10 layers × 5 types) |
| `your_files/captains-calls-hierarchy-draft-2026-10-20.md` | 39 | 5 draft Epics (A–E) + 34 control-panel stories — all marked **"DRAFT — not in Jira"** |

By type: Story 578 · Task 253 · Epic 48 · Subtask 24 · Bug 10 · Task (test case) 7 · draft Epic 5 · draft panel 34 · type unknown 53.
By status: DONE/Done 197 · To Do 179 · In Progress 35 · M500 assumed-To-Do 500 · DRAFT 39 · unknown 62.

### Jira keys covered
- **473 records carry a Jira key** (PMC-1 … PMC-834), deduped by key across sources.
- **PMC-643…PMC-654** fully titled from memory notes (PMC-643 command log; PMC-644 Epic "Project import and populate — login → bridge → TTS"; 645 contacts influx [In Progress]; 646 prototype; 647 cloud import; 648 TTS compile; 649 native app; 650 website; 651 web app; 652 uploads review [Done]; 653 story; 654 test case).
- **PMC-655** "Backup — Letter to Josh Roach (DRAFT, Oct 20, 2026) — NOT sent" (To Do) and **PMC-656** "Converge and import all data and docs into the Atlassian structure; refresh the index to optimize CI" (To Do) — titled from `memory/2026-10-20.md`.
- **PMC-657** (Ani) and **PMC-834** (Fly-In command structure) — full text on file in `your_files/`; records point at those files.
- **PMC-637–642** — the six ex-Zephyr test-case Tasks, titled from `memory/2026-10-19.md`, under test plan PMC-P1.
- **PMC-602 Epic + PMC-603–609** — Epic titled ("Dedupe & Consolidate: One Site, One Ship"); the seven children are key-only records: memory names their topics collectively but not which key holds which.
- **51 key-only records (no local title):** PMC-412–427 (vision batch), 557–571 (Ship Data Stores stories under Epic PMC-556), 577–578, 579–595 (medical/QMS bundle), 597–601 (MAN-MAJOR-ALPHA stages under Epic PMC-596), 603–609, 611–614, plus 391/402/628 (referenced only).

### Gaps — keys known or believed to exist in Jira with NO local record
- **PMC-361…388, PMC-428…555, PMC-572…576, PMC-615…626, PMC-629, 630, PMC-632…636** — created between the Oct 11 export and the Oct 20 work; the Oct 16 standup notes +247 issues created the evening of Oct 15 alone (only the ranges above were named). This is the single biggest hole: roughly **270 Jira issues have no local record at all**.
- **PMC-41, 65, 77, 131, 132** — absent even from the Oct 11 full-plan export (355 of 360 numbers); likely deleted in Jira or never issued.
- The Oct 19 standup cites a roadmap of **37 epics**; locally titled epics are far fewer — most epic titles live only in Jira.
- `ship-data.db` has **no Jira/story table** (tables are index/import/email/tts data), and the release-book chapter for Oct 20 (`release-book-chapter-2026-10-20.txt`) contains **no story records** (one passing reference, "PMC-7 … GitHub backfill") — neither yielded stories.

### Ambiguities (flagged, not resolved)
1. **M500 key mapping is unknowable locally.** The 500 imported issues hold PMC-658…PMC-1158 (JQL-verified), but PMC-834 was created mid-import inside that span, so CSV row order ≠ key order. The 500 records therefore carry `key: null` plus a note. Any future board that needs per-story keys must pull them from Jira by label `mission500`.
2. **M500 status** is recorded as "To Do (assumed at import — not individually verified)".
3. Status casing differs by source (export says `DONE`, memory says `Done`); statuses are as-of their source date (Oct 11 / Oct 14 / Oct 19–20), not live.
4. Draft panels that mirror live Jira work (e.g. panel B1 ≈ PMC-656, A3 ≈ PMC-602 set, D1 ≈ PMC-655) are kept as separate draft records with cross-refs in their notes — not merged, since the panels are the Captain's calls, not the Jira issues.
5. Side tags (Left/Right) are set only where a source states them: draft Epics B/C = Left, D = Right; everything else null — including PMC-834, whose text defines the Two Sides but doesn't tag itself.

## BOOKMARKS — inventory only (nothing modified)

The center of gravity is `~/workspace/bookmarks/` (canonical set + maintenance tooling: `daily-maintenance.py`, `dedupe-log.txt`, `BOOKMARKS-REPORT.md`, `backups/` with dated snapshots). Counts = URL entries extracted per file.

| File | Entries | Unique URLs | Notes |
|---|---|---|---|
| `bookmarks/bookmarks-canonical.json` | 2,888 | 2,888 | **The canonical set. Zero duplicates.** 13 non-http entries (place:/about: style) |
| `bookmarks/backups/bookmarks-2026-10-14.json` | 2,888 | 2,888 | Matches canonical count (latest snapshot) |
| `bookmarks/backups/bookmarks-2026-10-09.json` / `-10-11.json` | 2,884 | 2,884 | Earlier snapshots |
| `bookmarks/backups/safari-bookmarks-2026-10-09.json` | 2,631 | 2,631 | Safari-side snapshot |
| `bookmarks/bookmarks-cleaned.json` ≡ `user/files/Bookmarks.cleaned_copy.json` | 1,724 | 1,724 | Same URL set in two places (1,724 URLs in 949 folders per the Sep 29 report; 657 folders hold a single URL; 43 near-duplicate name groups kept deliberately) |
| `your_files/bookmarks-clean-2026-09-21.html` | 1,803 | 1,802 | 1 duplicate row; report at `your_files/bookmarks-clean-2026-09-21-report.md` |
| `your_files/bookmarks-for-edge-chrome-2026-10-10.html` | 2,071 | 2,071 | Clean, 0 dupes, 11 non-http |
| `user/files/Bookmarks.html` ≡ `backups/bookmark-sources-2026-09-21/Bookmarks.html` | 1,778 | 1,772 | Byte-identical pair (md5 640ab68a…); 6 duplicate rows, 14 non-http |
| `user/files/Bookmarks-2.html` ≡ `user/files/safari_export/Safari Export 2026-10-08/Bookmarks.html` | 25,116 | 2,651 | Byte-identical pair (md5-verified). Safari HTML exports repeat entries per folder — **22,465 duplicate rows**; the real set is 2,651 |
| `user/files/safari-export-2026-10-10/…/Bookmarks.html` | 25,124 | 2,656 | Same pattern: 22,468 duplicate rows, 1 empty href |
| `user/files/backup-Chrome-P1-Bookmarks-20260911-213144.json` | 5,459 nodes | 1,733 | Raw Chrome profile backup — 3,726 duplicate rows across folders |
| `own-vm/bookmarks.html` | 2,268 | 2,268 | Clean export; only 1,823 of its URLs are in canonical — **445 URLs exist here and nowhere in the canonical set** |
| `Root/All my Files Robert/bookmarks/*.html` (+ chrome JSON twins) | 5 each | 5 | Stubs/samples, not real collections |
| `.jarvis/mac-archive-pull/…/bookmarks_main.db` (+ "copy"/"copy 2"/import variants) | 0 | 0 | The `bookmarks` table is **empty** in the pulled DB — the Mac-archive bookmark DBs carry no rows |
| `user/files/Bookmarks_copy_5_1_2rt3.html`, `Bookmarks_0_7p2p.pdf` | — | — | Additional one-off exports, not counted |
| `consolidation/stage/{starship-agent, Starship-Phoenix-Ascent}/site/bookmark-manager.{html,js}` | — | — | The bookmark-manager app (two staged copies), not bookmark data |

Findings:
- **No dedupe needed in canonical** (0 exact duplicates); the mess is *across* files: at least 14 distinct export files, two byte-identical pairs, and overlapping-but-different sets (canonical ∩ edge/chrome export = 1,760 of 2,071; canonical ∩ own-vm = 1,823 of 2,268).
- **Cheapest wins when cleanup is authorized:** the two Safari HTML exports inflate ~2,650 real bookmarks into ~25,000 rows; the raw Chrome backup holds 3,726 duplicate rows; `own-vm/bookmarks.html` is the only source with URLs missing from canonical (445).
- **Dead entries:** not live-checked (inventory only, per instructions). Cheap proxy: ~13–29 non-http entries per file (place:/about:/javascript: style) and 1 empty href in each Safari export are the only structurally-dead rows visible without fetching.
- Bookmark sources also exist under `SANDBOX/quarantine-2026-10-10/bookmarks` and the goal folder `goals/safari-bookmarks-repair-and-backup/` — noted, not opened (quarantine).

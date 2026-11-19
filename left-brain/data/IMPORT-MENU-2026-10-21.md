# IMPORT MENU — "Import into web databases" — 2026-10-21

**Status: PREPARED, NOT LOADED.** Robert's order (Oct 21, 11:46 AM EDT) was worked against the
DB Link Plan (`DB-LINK-PLAN-2026-10-20.md`). That plan is explicitly a *linking* plan
("Status: PLAN ONLY"), not a load spec: it defines no column-level load into the web database,
and the target tables for its headline linkages (`stories`, `pathways`, `story_evidence`,
`story_links`) **do not exist** in `ship-data.db` — they belong to the Copilot pathways build
(`pathways-2026-10-20-v1.sqlite`), which has not been built yet (no such file anywhere in the tree).
Per the standing gates, no import was improvised. The load awaits Robert's tap on the menu below.

## Gate 1 — target backup (DONE)

| Item | Value |
|---|---|
| Target | `~/workspace/data/ship-data.db` (131,072 B) |
| Backup | `~/workspace/data/ship-data-backup-2026-10-21-20261021-154733.db` |
| sha256 (live = backup, identical) | `ebaf0ee292f3f69a2106cb8fd07783a324dab6133093f4de78d7bd61b48144f4` |
| `PRAGMA integrity_check` | **ok** on both live DB and backup copy |
| `PRAGMA foreign_key_check` | no violations |

Current `ship-data.db` contents (unchanged by this run): `databases` 11 rows · `imports` 5 ·
`files` 432 · `emails` 15 · `commands` 10 · `discoveries` 5 · BETA set (`circle` 8, `idea_card` 25,
`track` 12, `source_file` 20, `song` 41, `reminder` 9, `tts_file` 3, `tts_mantra` 5, `tts_script` 1).

## Key note — PMC → USS

As of this morning the Jira project key changed **PMC → USS** (standup verified PMC-656 redirects
to USS-656, same issue). The story spine is the same spine under either prefix: every `PMC-nnn` key
in the sources below is the same story as `USS-nnn` in Jira today. Any load must map keys
PMC→USS (or store both) — Robert's call on which form the web database carries.

## The menu — pick by number; each item loads only on its own tap

| # | Source → Target | Rows | Key mapping | Notes |
|---|---|---|---|---|
| 1 | **Registry reconcile** (Plan step 4): DB Link Plan Appendix A inventory → `ship-data.db.databases` (+1 edition row in `imports`) | 11 → **265** `databases` rows (one per real SQLite file; 3 non-SQLite files flagged, not loaded as DBs) | `databases.name` = file basename; `detail` = path · size · table list · integrity=ok | The one import the plan fully specifies for ship-data. Copy-only vs. every source. Needs a fresh inventory pass first (tree has drifted since Oct 20; a cleanup job is running concurrently). |
| 2 | **Stories load**: `stories-board/all-stories-v2.json` (1,192 records: 1,153 Jira + 39 Captain's-calls drafts) → **new** `stories` table in `ship-data.db` | **1,192** | `key` (PMC-nnn → USS-nnn per note above) primary; `epic_key`, `parent_key` as links; `jira_id` carried | Schema must be created — the plan names the fields but no DDL for ship-data. Known gaps ride along: PMC-1001…1158 have null Parent/Comment/Sprint (not exported ≠ absent in Jira). Drafts (39) must stay flagged "Draft — not in Jira." |
| 3 | **Pathways layer**: Copilot build per `ai_cross/copilot-pipe/outbox/DIRECTIONS-2026-10-20-sql-stories-pathways.md` (as amended: v2 JSON as primary source, Plan step 2) → **new database** `pathways-2026-10-20-v1.sqlite` (NOT ship-data.db) | stories 1,192 carried in; `pathways` 6 (Music, Ministry, Systems, Sea, Family, Patient Mission); `pathway_steps`, `story_links`, `story_evidence` counts set by the build | Story keys as spine; `story_evidence.locator` bridges out to `ship-data.db` `files`/`imports` rows | This is Copilot's build (Plan step 3), Eve verifies. The directions amendment (v2 as primary source) has not been pigeoned yet. |
| 4 | **Cross-comms link minting** (Plan step 5): `nimitz-fury-naming/cross-comms.db` `briefings` 153 rows + `responses` 1 row → candidate `story_links` / `story_evidence` rows in the pathways DB | up to **154** source rows parsed; candidate links = however many carry story keys / workspace paths in text | Parse `topic`/`code_block` text for PMC/USS keys + paths; no foreign key exists | Emitted as *proposed* rows only, human-overridable. Depends on #3 existing. Source DB is read-only history (Bottle era now); never written to. |
| 5 | **Import-edition registry rows**: completed Oct 20 imports (MS 365, OneDrive, iCloud inventory) → `ship-data.db.imports` metadata rows | +2–3 `imports` rows (source, file_count, status, date) | n/a — registry metadata only | Metadata only. **No contact content** — contacts are by-reference only, permanently (see Excluded). |

## Excluded — by standing rule, not by oversight

- **Contacts content** (`pianomanuel-hub/contacts/contacts.sqlite3`, MS 365 contacts, iCloud contacts):
  PROTECTED — link by name reference into `story_evidence` notes only; never imported, never merged.
- **Key material / encrypted stores** (e.g. `contacts-post-dedupe.sqlite3.enc`): excluded from linking
  entirely under the one-copy-per-cloud key rule.
- **`database-aggregate/all_databases.sqlite`** (493 tables): undocumented provenance (Plan step 6
  unwritten) — read-only reference, never a load source or target until documented.
- **Mac-archive-pull duplicates** (~850 MB of the tree): archive pulls; at most the newest verified
  copy of each would ever register in #1. Dedupe itself is a separate decision list (Plan step 7) —
  nothing deleted here.

## What happens on Robert's tap

Per picked item: transactional load into the target → `integrity_check` + `foreign_key_check` →
row-count before/after per table → spot-check of linked rows → LINK-MANIFEST beside the target
(Plan step 8). Any check fails → roll back from the Gate-1 backup (for ship-data) and report.
Sources are copy-only throughout: never moved, modified, or deleted.

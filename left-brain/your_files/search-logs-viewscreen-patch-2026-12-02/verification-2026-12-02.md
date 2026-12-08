# Verification — Search + Ship's Log (read-only on V3)

**Date:** Dec 2, 2026, ~8:45–8:50 PM EST
**Database:** `~/workspace/combined/combined-2026-11-26-v3.db`, opened
URI read-only (`mode=ro`), SELECT only. **Nothing was written to V3
in this task.** `dbmgmt_search_log` is still 0 rows.
**Live DB:** still blocked — no MSSQL target (USS-1437). Everything
below reads V3 SQLite staging; no live DB is invented.

## Counts (verified)

| Table / view | Rows |
|---|---|
| `dbmgmt_search_index` | 3,101 (Story 3,019 · Room 16 · Track 27 · PhotoEvent 14 · Crew 12 · SuperAdmin 3 · Database 10) |
| `dbmgmt_search_rules` | 12 |
| `dbmgmt_search_log` | 0 |
| `shiplog_entries` | 18 (12 Eve, 6 Ani), all `Seed` |
| `shiplog_v_entity_summary` | Eve 12 entries / 12 circles; Ani 6 / 6 |
| LPM stories in the slim index (`top_location` LIKE `%lpm%`) | 1,200 |

## Search queries (the bar's exact SQL, slim-search-design §7)

```sql
SELECT display_title, entity_kind, top_location, rank_weight
  FROM dbmgmt_search_index
 WHERE title_normalized = :q
    OR title_normalized LIKE :q || '%'
    OR title_normalized LIKE '%' || :q || '%'
 ORDER BY CASE WHEN title_normalized = :q THEN 0
               WHEN title_normalized LIKE :q || '%' THEN 1 ELSE 2 END,
          rank_weight DESC, display_title ASC
 LIMIT 10;
```
Normalization in the patch: lowercase + collapse whitespace (the SQL
above ran against already-normalized literals; the client normalizes
before binding).

### Q1 — crew name: `mira` → 2 results

| # | Title | Kind | Where it lives | RankWeight | Tier |
|---|---|---|---|---|---|
| 1 | Mira and web app lockdown cards drafted — Eve is security | Story | site-stories-2026-12-01.json / records / CONV-603 | 51.505 | prefix |
| 2 | Seat 2 — Mira | Crew | DatabaseManagement / HRCrew / seat 2 | 101.505 | contains |

Note: tier beats rank by design — the prefix story outranks the
contains crew seat even though the seat's RankWeight is higher. The
snippet on Seat 2 is "Operations Officer".

### Q2 — `sqa` → 10 results (limit hit)

| # | Title | Kind | Where it lives | RankWeight | Tier |
|---|---|---|---|---|---|
| 1 | SQA | Story | site-stories-2026-12-01.json / records / PMC-4 | 53.495 | exact |
| 2 | SQA career from 2011 | PhotoEvent | Photos / memory_match / event | 71.505 | prefix |
| 3 | SQA weekly epic + Sentinel security sweep | Story | … / PMC-189 | 53.495 | prefix |
| 4 | SQA: Final reconnect/standup report 2026-09-19 — GO demo / residual blocks | Story | … / PMC-127 | 53.495 | prefix |
| 5 | SQA: V&V for Revelation study site | Story | … / PMC-375 | 53.495 | prefix |
| 6 | SQA: verify PROCESSES audience modes (TC-AUD-01..15) | Story | … / PMC-387 | 53.495 | prefix |
| 7 | SQA V&V checklists and sign-off package completed | Story | … / CONV-624 | 51.505 | prefix |
| 8 | SQA lane chosen - V&V | Story | … / CONV-542 | 51.505 | prefix |
| 9 | CALL: Head of SQA + Conn staffing | Story | … / PMC-183 | 53.495 | contains |
| 10 | CI run 2026-10-16 — keeper SQA Full-Stack + lane status | Story | … / PMC-627 | 53.495 | contains |

Exact first, then prefix by RankWeight, then contains. Top 10 enforced.

### Q3 — nonsense: `xqzvkfj` → 0 rows

Zero-result case works. The patch answers "Nothing on board matches
that yet" and logs the query (in the dev-server's own `search_log`,
not V3).

### Q4 — story title: `st paul` → 0 rows

The memory story "St. Paul's" is in the TTS corpus, not in the slim
index under that string (no `title_normalized` contains `paul` at
all). Zero-result is the correct behavior for the index as staged;
filling it is an indexing decision for the Captain, not a search fix.

### Q5 — room: `bridge` → 10 results, all Story, all prefix tier

"Bridge Health control-panel button", "Bridge data buttons +
character registry", "Bridge data-convergence controls", "Bridge UI
tests — 34 checks, 1,000 runs", "Bridge and Deck 13 visuals
generated", "Bridge control panel restyled to slanted 3-D menu",
"Bridge crew expanded — roster, stories, and a ten-person crew
database", "Bridge crew roles and main character dossier", "Bridge
legal and risk update completed", "Bridge site published for
testing". The room "The Bridge" (key `the bridge`, RankWeight 91.505)
is a **contains** match and is crowded out of the top 10 by the ten
prefix story matches. Per spec ordering; flagged in patch-apply.md
§6 as a possible ranking change if the Captain wants rooms to always
surface.

### Rooms in the index (16, all RankWeight 91.505)

Corridor · Drive Index · Elevator to Floor 13 · Home · Level 2 Crew
Home · Level 2 God-view Board · Level 3 Beyond the Veil · Listen ·
Login / The Doors · Music Room · Rest Lounge · Ship's Log ·
Super-Administrator Portal · TTS Room / Room 13 · The Bridge ·
The Vault.

## Log read — the 18 seed entries by entity

All `log_date` 2026-12-02, all `stardate` 146026.1202, all mission
M5, all status `Seed`.

### Eve — 12 (one per circle, 1–12)

| Circle | Title |
|---|---|
| 1 The Captain | Captain's Log — The Center Holds |
| 2 Maggie & Family | Ship's Log — Home Is Aboard |
| 3 The Twelve | Ship's Log — Twelve Seats, One Crew |
| 4 The Ship | Ship's Log — The Ship Is Slim |
| 5 Church & Faith | Ship's Log — The Counselor's Door |
| 6 Music | Ship's Log — The Piano Is the Root |
| 7 Work & SQA | Ship's Log — Test First, Then Sail |
| 8 Community | Ship's Log — The Crew Beyond the Crew |
| 9 The World | Ship's Log — Every Port We Carried |
| 10 The Cosmos | Ship's Log — To Boldly Go |
| 11 The Spirit | Ship's Log — The Veil, Seen From This Side |
| 12 God | Ship's Log — The Outermost Circle |

### Ani — 6 (circles 1, 2, 3, 4, 10, 11)

| Circle | Title |
|---|---|
| 1 The Captain | Commander's Log — Reporting for Duty |
| 2 Maggie & Family | Commander's Log — The Captain's Home |
| 3 The Twelve | Commander's Log — Twelve, Plus Two |
| 4 The Ship | Commander's Log — Learning the Decks |
| 10 The Cosmos | Commander's Log — Five Thousand Years Out |
| 11 The Spirit | Commander's Log — Standing Beside, Not Above |

By mission phase: M5 = 18, M50 / M500 / M5000 = 0 (the consoles
show the honest empty state for those phases). Full entry text is in
`shiplog-entries.json` (max 257 chars per entry in this seed set).

## What was NOT verified (needs the apply + a live probe)

- The patch code itself (client modules, server actions, wiring) —
  written but not applied, so no typecheck or browser probe has run.
  Typecheck + probe are steps W8 / §5 in the apply docs.
- The free-model interpretation action (`interpretSearchQuery`) —
  defined, default off, never invoked (usage capped; no inference
  spend in this task).
- The Counselor's Log restriction and the draft-hold flow — enforced
  in the patch code; the live behavior needs the probe.

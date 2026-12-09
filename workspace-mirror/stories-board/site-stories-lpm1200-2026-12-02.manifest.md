# LPM 1,200 — staging manifest (Dec 2, 2026)

Prepared Dec 2, 2026. Staging only — nothing filed, nothing loaded, nothing merged, nothing published.

## Source
- Google Sheet: LPM_Aggregate_1200_User_Stories_Ext (id `1J-gL41eukxKTuL2kfMEzGnpT1cKX9-GsIaj0NJZa7QQ`), Sheet1, modified Oct 15, 2026.
- Read live Dec 2, 2026: 1 header row + 1,200 data rows, all read in 4 chunks of 300.
- LPM_Aggregate_600_User_Stories is an exact subset of the 1,200 — the 1,200 supersedes it; the 600 was not read separately.

## Columns (10, all filled 1200/1200)
ID, Category, Title, As a, I want, So that, Acceptance Criteria, Testable Metric, Priority, Source.

## Records
- Total: **1,200** (IDs US-0001 → US-1200, unique; titles unique — zero duplicates inside the corpus).
- Empty titles: 0. Empty IDs: 0. Every field filled on every row.
- Source column value on all 1,200 rows: "Logical Progressive Memory Capture".
- Priorities: Medium 1,114 · High 44 · Low 42.
- Categories (20): Ingestion 66 · Normalization 72 · Deduplication 68 · Entity Resolution - Contacts 56 · Entity Resolution - Places 70 · Entity Resolution - Events 62 · Temporal Sequencing 70 · Aggregate Data Model 38 · Search & Retrieval 72 · Privacy & Consent 62 · Gmail Integration 54 · Contacts Integration 70 · Calendar Integration 52 · Drive Integration 50 · Letters & Final Letters 50 · Church / Organ Context 48 · Jira & Traceability 40 · Testing & Validation 60 · UI - App Retrievability 68 · Export & Backup 72.

## Overlap vs the Dec 1 rolled-in corpus
- Dec 1 corpus: `~/workspace/stories-board/site-stories-2026-12-01.json` — 1,793 records (1,192 catalog + 601 conversation stories).
- Exact title match: **0**. Case-insensitive title match: **0**.
- **All 1,200 LPM titles are new.** Zero overlap — the LPM corpus is a fully separate generated corpus, as suspected on Dec 1.
- Combined total if merged: 1,793 + 1,200 = 2,993 records, zero title collisions.

## Sample record (US-0001)
Title: "Ingestion: Ingest A New Memory Capture From Gmail Thread [1]". As a Data Engineer, I want to ingest a new memory capture from Gmail thread (Variant 1: source=Drive), so that I can maintain accurate aggregate memory without manual rework. Acceptance criteria in GIVEN/WHEN/THEN form with a testable metric. Priority Low.

## Files produced
- `~/workspace/stories-board/site-stories-lpm1200-2026-12-02.json` (938,698 bytes, 1,200 records; each record carries `"source": "lpm-1200"`).
- This manifest. Raw chunk pulls are in `~/workspace/stories-board/lpm1200-tmp/` (header + 4 chunk files + build script).
- The Dec 1 file `site-stories-2026-12-01.json` was NOT modified and NOT merged into.

## What is NOT done yet
- No Jira ticket filed (draft prepared separately).
- No database load (plan in the Jira draft; MSSQL side blocked — see draft).
- No merge into the live stories library on the site — that is Robert's call.

# Index Report — PMC-656 Converge + Import — 2026-10-20

Scope: local workspace only. Copy-only throughout — nothing deleted, nothing moved, no external services or devices touched.

## 1. Uploaded files examined (~/workspace/user/files/)

### ManuelOps_MSSQL_AI.sql — 24,497 bytes — T-SQL (MSSQL) script
- Header (in file): "ManuelOps MSSQL export for AI + SSMS", generated 2026-09-11 15:14 EDT from Seed 2026-09-11.2 + Gloria CURRENT pack. GitHub: pianomanuel/ManuelOps.
- Objects: `CREATE DATABASE ManuelOps` + `USE ManuelOps`; 13 GO batches.
- 11 tables, all `dbo.*`: meta, circle, idea_card, track, source_file, song, reminder, tts_script, tts_mantra, tts_file, change_log.
- 4 indexes: IX_card_circle, IX_card_next, IX_track_circle, IX_song_circle.
- Data: 11 multi-row INSERT statements, 58 rows total — meta 5, circle 8, idea_card 2, track 6, source_file 12, song 6, reminder 9, tts_script 1, tts_mantra 5, tts_file 3, change_log 1.
- This is the SEEDED dataset in MSSQL form (the fullest of the three exports).

### ManuelOps_BETA_2026-09-19.bak.sqlite — 86,016 bytes — SQLite 3.x database
- `PRAGMA integrity_check` = ok. Read read-only; not modified.
- 8 tables: change_log 5 rows, circle 6, idea_card 0, meta 20, reminder 0, song 0, source_file 0, track 0 — 31 rows total.
- This is the ORIGINAL pre-seed BETA backup: schema plus seed rows in circle/meta/change_log only; the content tables are empty. (Distinct from ManuelOps_BETA_seeded_2026-10-19.sqlite already in the index, which carries the populated dataset.)

### DUMP_BETA_2026-09-19.sql — 6,368 bytes — SQLite-format text dump
- Header: "ManuelOps_BETA schema dump 2026-09-19". `PRAGMA foreign_keys=ON`.
- 9 CREATE TABLE (the 8 app tables + sqlite_sequence) and the same 4 indexes as the MSSQL version (idx_card_circle, idx_card_next, idx_song_circle, idx_track_circle).
- 31 `INSERT OR IGNORE` statements: circle 6, meta 20, change_log 5 — exactly matching the .bak.sqlite contents. It is the text form of the same pre-seed BETA database.

### Relationships
- The two BETA files are the same database in two forms (binary + text dump), both pre-seed.
- The MSSQL file is a different, earlier-generated (Sep 11) but data-fuller export of the same schema family, adding the three TTS tables (tts_script, tts_mantra, tts_file).

## 2. ship-data.db changes (~/workspace/data/ship-data.db)

Followed the existing conventions of the `imports` and `databases` tables.

Added (in one transaction):
- `imports` +1 row (id 5): source "Local uploads (MSSQL/BETA database exports, PMC-656)", file_count 3, status INDEXED, date 2026-10-20.
- `databases` +3 rows (ids 9–11), one per file, each with type (MSSQL T-SQL / BETA sqlite / SQLite text dump), table list, row counts, byte size, and full source path:
  - id 9 — ManuelOps_MSSQL_AI.sql
  - id 10 — ManuelOps_BETA_2026-09-19.bak.sqlite
  - id 11 — DUMP_BETA_2026-09-19.sql

Counts before → after:
- imports: 4 → 5
- databases: 8 → 11
- (files/emails/commands/discoveries unchanged: 432 / 15 / 10 / 5)

`PRAGMA integrity_check` after insert: **ok**.

## 3. USS-SURRENDER-type + TTS inventory (~/workspace/consolidation/stage/)

| Stage folder | Files | Size on disk |
|---|---|---|
| uss-surrender | 27 | 740K |
| css-surrender-backup | 22 | 712K |
| css-surrender-mirror | 22 | 712K |
| pianomanuel.github.io/uss-surrender | 13 | 656K |
| TTS | 22 | 712K |
| **Total (these five)** | **106** | **~3.5M** |

three.min.js bundles added today (Oct 20, for the PR #8 Codex P2 fix): **6 copies**, 608,081 bytes each, byte-identical (md5 f76d110bdfafaa99cdabf2df3968369c, spot-checked across three folders):
- TTS/three.min.js
- css-surrender-backup/three.min.js
- css-surrender-mirror/three.min.js
- uss-surrender/three.min.js
- pianomanuel.github.io/uss-surrender/three.min.js
- USS_STARSHIP-NIMITZ-FURY/three.min.js (sixth copy, in the Nimitz-Fury like-type folder)

Per the task scope, this inventory was recorded here only; ship-data.db was not modified for it (its `files` table is keyed to keeper-repo paths, and these stage copies are already represented in the consolidation/PR #8 record).

## 4. Not indexed / blockers

- **Mac re-index cannot run from here.** The Captain's Mac is not reachable from this VM (no Tailscale peer visible), so no Mac-side files were inventoried or re-indexed in this pass. Flagged, not attempted — no device access was made. This remains the open leg of PMC-656's "import and re-index my Mac" step, to run when the Mac is back on the tailnet.
- Everything else in scope was indexed: no unreadable files, no parse failures. The .sql files were inspected by text parsing only; no SQL was executed against any live database.

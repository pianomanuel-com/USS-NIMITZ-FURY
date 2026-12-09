# Database Consolidation — Inventory & Design

**Date:** 2026-12-08
**Order:** Robert — "Add all to new database and link all databases and update dynamically."
**Status:** READ-ONLY inventory + design. **No database was created, modified, or deleted. No cron/sync job was created.** This file is the design for the build step, which needs Robert's one decision (§5) before anything runs.

**Method:** live read-only probe of every `*.db` / `*.sqlite3` / `*.sqlite` under `~/workspace` (Dec 8, 2026). Each file was opened read-only (`mode=ro`) and its table count read from `sqlite_master`. No rows were read, no writes were made. Symlinks were resolved to their real file so nothing is counted twice.

---

## 1. Inventory summary (verified live)

| Measure | Value |
|---|---|
| SQLite files found under `~/workspace` (incl. symlinks) | 570 |
| Real files (`find -type f`) | 414 |
| **Unique real databases** (symlinks deduped, mirrors excluded) | **185** |
| Total size of the 185 unique DBs | **1,138.7 MB** |
| Total tables across the 185 | **2,653** |
| Databases that failed to open | **0** (all 185 opened cleanly for a table count) |
| Databases under 100 KB (tiny / scaffold / mostly empty) | 151 |

### Size is dominated by one file

| Database | Size | Tables | Share of size | Share of tables |
|---|---|---|---|---|
| `combined/combined-2026-11-26-v3.db` (V3) | 954.2 MB | 1,524 | 83.8% | 57.4% |
| All other 184 unique DBs combined | 184.5 MB | 1,129 | 16.2% | 42.6% |

**Consequence:** a full-copy consolidation would be ~1.1 GB. That cannot be written right now — the btrfs quota blocker (USS-1808, Red Alert) means only ~0.5–0.75 GB of usable write headroom exists on `/home/hatch` and `df` cannot be trusted. The new database **must link to V3, not copy it** (§3). This is a hard constraint, not a preference.

### Category breakdown (185 unique)

| Category | DBs | Size | Tables |
|---|---|---|---|
| A. Consolidated — V3 | 1 | 954.2 MB | 1,524 |
| A. Consolidated — prior aggregate (`database-aggregate/all_databases.sqlite`) | 1 | 25.2 MB | 493 |
| A. Consolidated — control-plane catalog (`control-plane/control.sqlite3`) | 1 | 0.2 MB | 2 |
| B. game-data domain DBs | 53 | 74.3 MB | 165 |
| C. Live domain DBs (top-level) | 50 | 43.3 MB | 221 |
| E. Space runtime / probe (ephemeral `ts-spaces` + `space-inspections` app.db) | 24 | 40.5 MB | 112 |
| F. Monopoly board-game cards | 41 | 0.6 MB | 81 |
| G. Backup/archive copies (still on a primary path) | 4 | 0.1 MB | 11 |
| H. Health records | 3 | 0.2 MB | 19 |
| H. Root/All my Files live originals (photos-control) | 3 | 0.1 MB | 13 |
| H. Security office (incl. duplicate copies) | 4 | 0.1 MB | 12 |
| **Total** | **185** | **1,138.7 MB** | **2,653** |

### Excluded from the 185 (mirrors / duplicates — counted separately, not lost)

- `backup-mirror/mirror-2026-11-05T014141Z/` and `mirror-2026-11-06T040717Z/` — full workspace mirrors (dozens of DB copies).
- `.jarvis/mac-archive-pull/` — Mac-archive copies of MainDB (files_main, photos_main, tags_main, bookmarks_main, etc.).
- `SANDBOX/quarantine-2026-10-10/` — quarantined copies (incl. a copy of `all_databases.sqlite`).
- `swift/` toolchain diagnostics DB (`en.db`).
- `game-data/links/*.sqlite3` — symlinks to the real `game-data/*` files (deduped to the real file).
- `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/` — pre-refresh backups.
- `user/files/tts-database-2026-11-22.db` + `backups/recoverable/tts-database-2026-11-22.db` — copies of the live TTS DB.
- `goals/social-friends-and-icloud-data-databases/files/` + `.jarvis/artifacts-backup-2026-10-11/` — copies of the iCloud DBs.

### The six managed databases (Dec 2 design, §2) — current live state

| # | Logical name | File | Tables | Notes |
|---|---|---|---|---|
| 1 | Combined V3 | `combined/combined-2026-11-26-v3.db` | 1,524 | Staging target; holds `dbmgmt_*` (see §2). 954 MB. |
| 2 | Master | `master-db/master-2026-11-22.db` | 6 | `trunk`, `trunk_app`, `trunk_bridge`, `trunk_tts`, `drive_index`, `links`. |
| 3 | TTS | `tts/tts-database-2026-11-22.db` | 6 | `stories`, `recordings`, `items`, `personas`, `characters`, `diary_progress`. 41 stories / 108 recordings / 1,024 items after the Dec 8 import. |
| 4 | Photos | `photos/photos-2026-11-27.db` | 4 | `photos` (11,661), `photo_meta`, `memory_match`, `sources`. |
| 5 | Ship Inventory | `ship-inventory/ship-inventory-2026-11-27.db` | 8 | `rooms` (16), `decks`, `floors`, `artifacts`, `tracks`, `stories`, `tickets_summary`. |
| 6 | Starship Public | `data/starship-public.db` | 6 | `docs`, `artifacts`, `urls`, `tts`, `mac_home_inventory`, `one_tb_fast_inventory`. |
| 7 | ManuelOps (MSSQL) | MSSQL, script `ManuelOps_MSSQL_AI.sql` 2026-09-11 | 11 (per script) | **Not probed — no live MSSQL on the VM. Blocked (USS-1437).** |

---

## 2. What already exists (do not rebuild it)

Three prior linking/catalog attempts are already in the workspace. The new database reuses them instead of starting over.

1. **`dbmgmt_*` tables already staged inside V3.** The Dec 2 database-management design (MSSQL `DatabaseManagement`, 10 tables) has a SQLite staging equivalent, and it is **already in V3** — 21 `dbmgmt_*` tables were confirmed live in V3 today: `dbmgmt_managed_databases`, `dbmgmt_managed_tables`, `dbmgmt_cross_tags`, `dbmgmt_cross_tag_locations`, `dbmgmt_user_stories`, `dbmgmt_story_uploads`, `dbmgmt_verifications`, `dbmgmt_search_index`, `dbmgmt_search_log`, `dbmgmt_search_rules`, `dbmgmt_memories_hierarchy`, `dbmgmt_memory_incongruencies`, `dbmgmt_link_registry`, `dbmgmt_link_rules`, `dbmgmt_hr_crew`, `dbmgmt_hr_roles`, `dbmgmt_hr_succession`, `dbmgmt_hr_super_admins`, `dbmgmt_tag_batch_metrics`, `dbmgmt_tag_freeze`, `dbmgmt_tag_review_queue`, `dbmgmt_tag_rules`. Design doc: `~/workspace/your_files/database-management-design-2026-12-02.md`.
2. **Prior full-copy aggregate** — `database-aggregate/all_databases.sqlite` (25.2 MB, 493 tables, Oct 2 2026). It has `_db_catalog` (id, source_path, db_label, size_bytes, sha256, integrity, n_tables, n_views, total_rows, classification, status, notes) and `_provenance` (source_path, db_label, source_table, aggregate_table, row_count, source_sha256, source_size_bytes, imported_at, status, notes). Its tables are namespaced `<db_label>__<table>`. It is a **snapshot** (Oct 2) — stale, not dynamic.
3. **Control-plane catalog** — `control-plane/control.sqlite3` (Nov 18 2026). Its `databases` table tracks each DB with its table list, row counts per table, integrity result, and a timestamp. Also a snapshot, not dynamic.
4. **Cross-tags source** — `~/workspace/your_files/database-cross-tags-2026-12-02.json` (1.6 MB): 3,019 distinct story titles, 1,218 in more than one location; 16 rooms; 27 tracks. This is the seed for the link tables.
5. **LPM 1,200 corpus** — `~/workspace/stories-board/site-stories-lpm1200-2026-12-02.json` (1,200 records, US-0001–US-1200). The Dec 2 design makes the new DB the **live home** of these stories (real-time upload, dedupe, upload log). The Dec 1 site library (1,793 records) is a dedupe reference only — its merge into the stories is a separate later call, not part of this build.

---

## 3. Proposed new consolidated database

### 3.1 Target (default)

**A new SQLite file** — because the live MSSQL target is blocked (USS-1437: no Azure SQL subscription or connection string decided; see §5 for the decision). Proposed path:

`~/workspace/combined/combined-2026-12-08-linked.db`

Name it `combined-2026-12-08-linked` so it sits beside V3 and its purpose is obvious. It is **not** a copy of V3 and **not** a replacement for V3. V3 stays the staging/consolidated-content store; the new DB is the **linking + live-catalog layer** on top of it.

**Size budget:** tens of MB, not ~1 GB. It holds catalog rows, link rows, and the small live tables it copies (see §3.2). It must stay well under the quota headroom (USS-1808). If a full copy were ever wanted, it needs the quota fixed first.

### 3.2 What goes in it (three layers)

**Layer 1 — Catalog (pointers only, never content).** Adopt the Dec 2 `dbmgmt_*` schema verbatim (SQLite form, already proven inside V3), in the new file:
- `dbmgmt_managed_databases` — one row per managed DB (all 185 unique, not just the 6). Columns: logical_name (UNIQUE), engine (`SQLite`/`MSSQL`/`AzureSQL`/`JSON file`), file_path, server_name, database_name_on_server, purpose, size_bytes, table_count, row_count, last_verified_utc, last_integrity_result, status (`Active`/`Archived`/`Candidate`/`Retired`), notes.
- `dbmgmt_managed_tables` — one row per table inside each managed DB (2,653 rows at seed). Columns: database_id (FK), table_name, row_count, column_count, column_list, last_verified_utc. UNIQUE (database_id, table_name).
- `dbmgmt_link_registry` + `dbmgmt_link_rules` — the registered cross-database links and the rules that create them (already in V3's staging; carry the design over).
- `dbmgmt_search_index` + `dbmgmt_search_log` + `dbmgmt_search_rules` — the slim search index (3,101 rows in V3) and its rules, so the ship's AI search bar reads from the new DB.
- `dbmgmt_memories_hierarchy` + `dbmgmt_memory_incongruencies` — the Memories hierarchy (21 rows) and its 6 open incongruencies.
- `dbmgmt_verifications` — identity/verification records (4 seed rows). **No credential values, no passwords, no tokens, no full ID numbers — ever.**
- `dbmgmt_hr_crew`, `dbmgmt_hr_roles`, `dbmgmt_hr_succession`, `dbmgmt_hr_super_admins` — crew/HR (from the HR design).
- `dbmgmt_tag_*` (`tag_rules`, `tag_review_queue`, `tag_batch_metrics`, `tag_freeze`) — the tagging workflow.
- Plus two new tables the Dec 2 design did not have (needed for "update dynamically", §4):
  - `dbmgmt_source_files` — one row per physical file found by the sweep (path, sha256, size_bytes, mtime, first_seen_utc, last_seen_utc, status). This is how the sync job detects a new, changed, moved, or deleted DB.
  - `dbmgmt_sync_runs` — one row per sync run (started_utc, ended_utc, dbs_scanned, dbs_changed, tables_refreshed, links_recomputed, errors, tool version). The audit trail for "update dynamically."

**Layer 2 — Links (the "link all databases" part).**
- `dbmgmt_cross_tags` — one row per logical entity (story, room, track, item, photo). Columns: entity_kind (`Story`/`Room`/`Track`/`Item`/`Photo`/`Other`), stable_key (normalized title/ID — lowercased, whitespace-collapsed; **the dedupe key**), display_title, location_count, first_seen_utc, last_seen_utc. UNIQUE (entity_kind, stable_key).
- `dbmgmt_cross_tag_locations` — one row per place an entity appears. Columns: cross_tag_id (FK), database_id (FK), table_id (FK, nullable), source_key (the entity's key inside that table, e.g. `story-516`), last_seen_utc. UNIQUE (cross_tag_id, database_id, table_id, source_key).
- Seed from the cross-tags JSON (3,019 story titles; 1,218 in more than one location) and from the aggregate's `_provenance` (which already maps source table → aggregate table with row counts). Example the design already proves: `story-516` appears in 7 locations (TTS `stories`, ship-inventory `stories`, and 5 tables inside V3).

**Layer 3 — Live content (small tables only, copied — NOT V3).**
- The new DB is the **live home of the LPM 1,200 user stories**: `dbmgmt_user_stories` (StoryCode UNIQUE, TitleNormalized UNIQUE, category, as_a, i_want, so_that, acceptance_criteria, testable_metric, priority, source, corpus, upload_id) + `dbmgmt_story_uploads` (append-only upload log: batch_id, story_code, title, outcome `Inserted`/`DuplicateCode`/`DuplicateTitle`/`ValidationFailed`/`Error`, outcome_detail, source_file, received_utc). Real-time incorporation = the 7-step upsert from the Dec 2 design (receive → validate → normalize → dedupe → insert → log → confirm), one transaction per story, UNIQUE constraints as the backstop.
- **Copied live tables (small only):** for the ~10 core live DBs whose tables are small, copy the tables in namespaced form (`<db_label>__<table>`, the aggregate's proven convention) so the new DB can answer joins without ATTACH. Candidates (all under 12 MB): TTS (6 tables), Photos (4), Master (6), Ship Inventory (8), Starship Public (6), ship-data (16), social_master (8), contacts (4), inbox (2), jira-index (2), conversations (3). Total copied content ≈ 30 MB.
- **NOT copied:** V3 (954 MB — linked by reference only: file_path + table list in the catalog; queries against V3 go through the catalog or an ATTACH at query time), the `ts-spaces`/`space-inspections` probe DBs (ephemeral — cataloged as `Candidate`, not copied), the Monopoly card DBs (41 tiny game files — cataloged, not copied), backup/archive copies (cataloged as `Archived`, never copied), and anything under `.jarvis` or `backup-mirror/` (mirrors, not live).

**What the new DB never holds:** secrets, keys, tokens, connection strings (Secure Vault only); full government/account ID numbers; photos or audio bytes (pointers only); the 229 MB site export; backup archives.

### 3.3 How it links (query model)

- **Catalog queries** ("where does X live?") run against `dbmgmt_cross_tags` + `dbmgmt_cross_tag_locations` joined to `dbmgmt_managed_databases` / `dbmgmt_managed_tables`. One entity → many locations, one answer.
- **Live reads** for the ~10 core DBs run against the namespaced copies in Layer 3 (always current as of the last sync run — see §4).
- **Deep reads** against V3 run by ATTACHing V3 at query time (`ATTACH '.../combined-2026-11-26-v3.db' AS v3`) — no copy, no staleness. ATTACH is a query-time mechanism only; the new DB does not store V3's rows.
- **Search** (the ship's AI search bar) reads `dbmgmt_search_index`, rebuilt by the sync job from the catalog + cross-tags.

---

## 4. Dynamic-update mechanism ("update dynamically")

No triggers across files (SQLite cannot trigger across separate database files, and the sources are independent files owned by different flows). The mechanism is a **scheduled sync job + change detection**, with ATTACH for live reads. Three parts:

### 4.1 Change detection (the sync job's first step)

A Python sync script (new file, e.g. `~/workspace/combined/sync-linked-db.py`) runs on a schedule and, each run:
1. **Sweeps** the workspace for `*.db` / `*.sqlite3` / `*.sqlite` (same `find` as this inventory, same exclusion list for mirrors). Compares each file against `dbmgmt_source_files` by path + size + mtime + sha256.
   - New path → insert a `dbmgmt_source_files` row, mark the DB `Candidate` in `dbmgmt_managed_databases` (it is **not** auto-promoted to `Active` — Robert confirms it is live, not a backup/cache, before it becomes managed; this is the Dec 2 design's rule).
   - Size/mtime/sha changed → the DB changed; re-probe it (step 2).
   - Path gone → mark the file `Retired` in `dbmgmt_source_files` and the DB `Archived` (never deleted from the catalog — retire, don't delete).
2. **Re-probes** each changed (and, on a full run, every `Active`) managed DB read-only: table list, row count per table, column list, `PRAGMA integrity_check`. Updates `dbmgmt_managed_databases` (size_bytes, table_count, row_count, last_verified_utc, last_integrity_result) and `dbmgmt_managed_tables` (row_count, column_count, column_list, last_verified_utc). Writes one `dbmgmt_sync_runs` row per DB scanned (or one per run with per-DB detail in a scan table — the Dec 2 `CatalogScans` table).
3. **Refreshes the small copied tables** (Layer 3): for each core DB whose sha changed, drop and re-copy its namespaced tables from the source file (copy is a read of the source + write into the new DB; the source is never modified). This is what keeps the copied content current.
4. **Recomputes links:** re-derives `dbmgmt_cross_tags` / `dbmgmt_cross_tag_locations` for entities whose source tables changed (incremental: only entities touching a changed table; full recompute on a weekly full run). Refreshes `location_count` and `dbmgmt_search_index`.
5. **Logs everything:** one `dbmgmt_sync_runs` row per run + `CatalogChangeLog` rows (`Insert`/`Update`/`Retire`/`Merge` — never `Delete`) for every catalog change. The log is the proof the DB is current.

### 4.2 Schedule (proposed — not created)

- **Hourly light sync** (catalog + change detection + small-table refresh for changed DBs only). Fast: most runs touch nothing.
- **Daily full sync** (every `Active` DB re-probed + integrity check + full link recompute). This is also the run that feeds the overnight integrity report.
- **On-demand sync** (a manual trigger — the same script with `--full` — run after a big import, e.g. after the TTS Dec 8 import or a new Jira export lands).
- The schedule is a cron job. **Not created yet** — it is created only after Robert picks the target (§5) and the new DB exists. One cron owns the sync; the job must be idempotent (re-running it changes nothing if nothing changed) and must never write to a source DB (read-only opens only).

### 4.3 Real-time incorporation (user stories only)

The LPM 1,200 pipeline is the only true real-time path, and it already has a design (Dec 2, §5): one story per call, 7 steps (receive → validate → normalize → dedupe → insert → log → confirm), `usp_UpsertUserStory` in MSSQL or its SQLite staging equivalent. In the new SQLite DB this is a Python function, not a stored procedure, with the same semantics: the `StoryUploads` row is written first (so even a crash leaves a trace), the UNIQUE constraints on `StoryCode` and `TitleNormalized` are the backstop, and a duplicate is a logged outcome (`DuplicateCode`/`DuplicateTitle`), never a crash. A 1,200-row file load is one batch (one `batch_id`, 1,200 upload rows); re-running it yields 1,200 × `DuplicateCode` and 0 new rows (the idempotency proof).

### 4.4 What "dynamic" does NOT mean

- It does **not** mean the new DB auto-magically knows when a source file changes between sync runs. Between runs, the catalog is as current as the last run. The hourly light sync is what bounds the staleness (≤ 1 hour for changed files).
- It does **not** mean two-way sync. Sources are read-only to the sync job. The new DB never writes back into a source DB. If a source needs a fix, the fix happens in the source, and the next sync picks it up.
- It does **not** mean V3 is copied. V3 is linked by reference and read via ATTACH at query time.

---

## 5. The one decision Robert still needs to make

**SQLite (new file, works now) vs MSSQL (live server, blocked)?**

| Option | What it is | Works now? | What it needs |
|---|---|---|---|
| **A. New SQLite consolidated DB** (default, recommended) | `~/workspace/combined/combined-2026-12-08-linked.db` — the `dbmgmt_*` schema + links + small copied tables, per §3. | **Yes.** Everything in §3–§4 runs on the VM today with the existing SQLite tooling. | Robert's tap to build it. No new account, no new subscription, no connection string. |
| **B. MSSQL / Azure SQL `DatabaseManagement`** | The Dec 2 T-SQL design (`~/workspace/your_files/database-management-design-2026-12-02.md` §4) run against a live server. | **No — blocked (USS-1437).** The VM has no SQL Server. The scripts are staged, not run. | Robert must name the target (local SQL Server where? or Azure SQL) **and** deliver a connection string via the Secure Vault only. Nothing is created until both exist. |

**Recommendation:** build **A now** (the SQLite linked DB). It is the design's own staging parity (§6 of the Dec 2 doc: "everything designed for MSSQL has a SQLite equivalent that runs today … so work does not wait on the server"). When/if **B** is unblocked, the same schema, the same seed files, and the same upsert logic replay against MSSQL — the SQLite rows are not migrated, the source files are the source of truth, so nothing built for A is thrown away. The two options are sequential, not either/or.

**The decision is therefore:** build the SQLite linked DB now (tap to proceed), and separately name the MSSQL target when he is ready (Azure SQL subscription or a connection string in the Secure Vault). If he wants MSSQL only and no SQLite step, the build waits on USS-1437.

---

## 6. Build order (once Robert taps)

1. Create the new SQLite file with the Layer 1 + Layer 2 schema (`dbmgmt_*` tables, SQLite form from the Dec 2 design §6, plus `dbmgmt_source_files` and `dbmgmt_sync_runs`).
2. Seed `dbmgmt_managed_databases` with the 185 unique DBs from §7 (status: the 6 managed + the core live DBs `Active`; space-runtime/probe DBs `Candidate`; backup/archive copies `Archived`; Monopoly cards `Active` as game content or `Candidate` — Robert's call at seed time).
3. Seed `dbmgmt_managed_tables` with the 2,653 tables (from this inventory's probe).
4. Seed `dbmgmt_cross_tags` / `dbmgmt_cross_tag_locations` from the cross-tags JSON + the aggregate's `_provenance`.
5. Load the LPM 1,200 into `dbmgmt_user_stories` (one batch, expect 1,200 × `Inserted`).
6. Copy the small core tables (Layer 3, ~30 MB).
7. Seed `dbmgmt_verifications` (4 rows), `dbmgmt_search_index` (from V3's slim index), `dbmgmt_memories_hierarchy` (21 rows).
8. Write the sync script (`sync-linked-db.py`), run it once by hand (full), verify the counts, then create the cron (hourly light + daily full).
9. Verify: re-run this inventory against the new DB and confirm the catalog matches; run `PRAGMA integrity_check` on the new DB; confirm the new DB's size is tens of MB (quota-safe).

**Not in this build:** copying V3's rows; deleting or retiring any source DB; the SITE-1793 merge (separate later call); any MSSQL work (blocked on USS-1437); any secret/connection string in a file.

---

## 7. Full inventory — all 185 unique databases

| # | Database (path) | Size | Tables | Purpose |
|---|-----------------|------|--------|---------|
| 1 | `combined/combined-2026-11-26-v3.db` | 954.2 MB | 1524 | Consolidated staging: all sources merged, 1,524 tables; holds dbmgmt_* catalog + LPM staging. Current consolidated state. |
| 2 | `game-data/repos/repos.db` | 50.9 MB | 2 | Git repos file index: repositories + files (4,243 files after FK repair Dec 8). |
| 3 | `ts-spaces/web-archive/app.db` | 39.6 MB | 10 | Web-archive space runtime: ingested file assets + text extractions. |
| 4 | `database-aggregate/all_databases.sqlite` | 25.2 MB | 493 | Prior full-copy aggregate (Oct 2 2026): _db_catalog + _provenance, 493 namespaced tables. |
| 5 | `game-data/eve/eve.db` | 15.6 MB | 2 | Eve files + import log. |
| 6 | `photos/photos-2026-11-27.db` | 11.6 MB | 4 | Photo library: photos (11,661), photo_meta, memory_match, sources. |
| 7 | `import-pipeline/conversations.sqlite3` | 8.4 MB | 3 | Conversation import: 13 conversations, 6,550 messages (Oct 14–Dec 1 gap needs paging). |
| 8 | `nimitz-fury-naming/MEMORY-USS-NIMITZ-FURY.db` | 8.2 MB | 3 | Memory/naming import: conversations + messages. |
| 9 | `data/ship-data.db` | 4.8 MB | 16 | Ship data: stories, tracks, commands, files, emails, imports, TTS scripts/mantras. |
| 10 | `game-data/photos/unified-photos.sqlite3` | 3.9 MB | 3 | Unified photos: files, duplicates, tags. |
| 11 | `master-db/master-2026-11-22.db` | 3.0 MB | 6 | Master index: trunk, trunk_app, trunk_bridge, trunk_tts, drive_index, links. |
| 12 | `social-two-way/social_master.sqlite3` | 1.3 MB | 8 | Social hub: accounts, platforms, profiles, posts, social_graph, sync_runs. |
| 13 | `pianomanuel-hub/contacts/contacts.sqlite3` | 1.1 MB | 4 | Hub contacts: contacts, emails, phones, sync_state. |
| 14 | `game-data/icloud-phase2/drive.sqlite3` | 940 KB | 2 | game-data domain DB (see table list). |
| 15 | `game-data/cards/cards.sqlite3` | 876 KB | 2 | game-data domain DB (see table list). |
| 16 | `social-two-way/db-per-platform/facebook.sqlite3` | 756 KB | 8 | Social platform DB (per-platform). |
| 17 | `jira-exports/jira-index-2026-11-27.db` | 432 KB | 2 | Jira index snapshot (Nov 27): issues + index_meta (1,809 issues). |
| 18 | `game-data/icloud-phase2/imessage.sqlite3` | 404 KB | 3 | game-data domain DB (see table list). |
| 19 | `social-two-way/db-per-platform/threads.sqlite3` | 388 KB | 8 | Social platform DB (per-platform). |
| 20 | `data/starship-public.db` | 376 KB | 6 | Public site data: docs, artifacts, urls, TTS, Mac-home + 1TB Fast inventories. |
| 21 | `contacts-inventory/contacts-inventory-2026-09-29.sqlite3` | 372 KB | 4 | Contacts inventory: device + Messenger contacts, overlap matching. |
| 22 | `private-dev/KEYS-USS-NIMITZ-FURY-class.db` | 360 KB | 1 | Private dev keys/class (1 table). Sensitive — do not copy content. |
| 23 | `game-data/icloud-phase2/notes.sqlite3` | 332 KB | 7 | game-data domain DB (see table list). |
| 24 | `tts/tts-database-2026-11-22.db` | 328 KB | 6 | TTS library: stories, recordings, items, personas, characters, diary_progress (41 stories, 108 recordings, 1,024 items after Dec 8 import). |
| 25 | `pianomanuel-hub/inbox/inbox.sqlite3` | 316 KB | 2 | Hub inbox messages + sync_state. |
| 26 | `social-two-way/db-per-platform/instagram.sqlite3` | 292 KB | 8 | Social platform DB (per-platform). |
| 27 | `control-plane/control.sqlite3` | 156 KB | 2 | Control-plane catalog (Nov 18 2026): databases table tracking every DB, tables, row counts, integrity. |
| 28 | `ts-spaces/private-web-app/app.db` | 152 KB | 13 | Space runtime / probe DB (ephemeral build/test artifact). |
| 29 | `ts-spaces/dashboard/app.db` | 152 KB | 6 | Space runtime / probe DB (ephemeral build/test artifact). |
| 30 | `game-data/icloud-phase2/reminders.sqlite3` | 148 KB | 2 | game-data domain DB (see table list). |
| 31 | `ship-inventory/ship-inventory-2026-11-27.db` | 116 KB | 8 | Ship inventory: rooms (16), decks, floors, artifacts, tracks, stories, tickets_summary. |
| 32 | `user/files/ManuelOps_BETA_seeded_2026-10-19.sqlite` | 108 KB | 11 | Workspace DB (see tables). |
| 33 | `health/bvftd-knowledge-2026-11-22.db` | 100 KB | 8 | Health records. Sensitive — PHI. |
| 34 | `pianomanuel-hub/calendar/calendar.sqlite3` | 100 KB | 2 | Workspace DB (see tables). |
| 35 | `game-data/health-records/records.db` | 96 KB | 1 | Health records (1 table). Sensitive — PHI. |
| 36 | `user/files/ManuelOps_BETA_2026-09-19.bak.sqlite` | 84 KB | 8 | Workspace DB (see tables). |
| 37 | `game-data/manuelops/manuelops-beta.sqlite3` | 84 KB | 8 | ManuelOps beta: circle, idea_card, track, song, reminder, source_file. |
| 38 | `sprint-cycle/sprint-dev.sqlite3` | 84 KB | 8 | Workspace DB (see tables). |
| 39 | `sprint-cycle/sprint-test.sqlite3` | 84 KB | 8 | Workspace DB (see tables). |
| 40 | `game-data/balance/balance.sqlite3` | 64 KB | 7 | game-data domain DB (see table list). |
| 41 | `social-two-way/db-per-platform/soundcloud.sqlite3` | 60 KB | 8 | Social platform DB (per-platform). |
| 42 | `social-two-way/db-per-platform/tiktok.sqlite3` | 60 KB | 8 | Social platform DB (per-platform). |
| 43 | `game-data/icloud-phase2/photos.sqlite3` | 56 KB | 2 | game-data domain DB (see table list). |
| 44 | `mac-home-mirror/daily_tasks.sqlite` | 56 KB | 4 | Mac-home mirror daily tasks. |
| 45 | `nimitz-fury-naming/cross-comms.db` | 56 KB | 5 | Cross-comms naming. |
| 46 | `your_files/manuelops-final-2026-12-03/ManuelOps_Seed.sqlite` | 52 KB | 6 | ManuelOps seed DB (final 2026-12-03). |
| 47 | `game-data/caretaker/caretaker.sqlite3` | 52 KB | 6 | game-data domain DB (see table list). |
| 48 | `game-data/phi/phi.sqlite3` | 52 KB | 6 | game-data domain DB (see table list). |
| 49 | `Root/All my Files Robert/photos-control/photo_graph.sqlite3` | 48 KB | 6 | Root/All my Files live original (photos-control). |
| 50 | `ts-spaces/amble/app.db` | 48 KB | 5 | Space runtime / probe DB (ephemeral build/test artifact). |
| 51 | `pianomanuel-hub/photos/photos.sqlite3` | 48 KB | 4 | Hub photos. |
| 52 | `backups/photo-db-archive-2026-10-10/photos_all.sqlite3` | 48 KB | 4 | Backup/archive copy. |
| 53 | `scripts-knowledge/scripts.sqlite3` | 44 KB | 2 | Scripts knowledge. |
| 54 | `ts-spaces/amble/.harness/probe-ui/databases/94494513-29fd-4082-b769-9c80269b2009/app.db` | 44 KB | 5 | Space runtime / probe DB (ephemeral build/test artifact). |
| 55 | `game-data/hipaa-compliance/hipaa_compliance.sqlite3` | 44 KB | 7 | game-data domain DB (see table list). |
| 56 | `backups/photo-db-archive-2026-10-10/all-photos.sqlite3` | 44 KB | 2 | Backup/archive copy. |
| 57 | `ts-spaces/ship-s-world/app.db` | 40 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 58 | `ts-spaces/ship-s-world/.harness/probe-ui/databases/b63baf57-6b0c-4e18-b7b4-058ea33d1796/app.db` | 40 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 59 | `Root/All my Files Robert/photos-control/photo_metadata.sqlite3` | 36 KB | 5 | Root/All my Files live original (photos-control). |
| 60 | `ts-spaces/uss-nimitz-fury-dev-server/app.db` | 36 KB | 6 | Space runtime / probe DB (ephemeral build/test artifact). |
| 61 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/feffa62b-8e6a-4666-8713-9017e36ed9d8/app.db` | 36 KB | 6 | Space runtime / probe DB (ephemeral build/test artifact). |
| 62 | `health/hospital-records.sqlite3` | 36 KB | 6 | Hospital records. Sensitive — PHI. |
| 63 | `game-data/staging/staging.sqlite3` | 36 KB | 5 | game-data domain DB (see table list). |
| 64 | `jira-exports/ticket-queue-2026-11-27.db` | 36 KB | 4 | Jira ticket queue (Nov 27). |
| 65 | `standup/standup.sqlite3` | 36 KB | 2 | Standup. |
| 66 | `private-dev/federal-agency-research.db` | 36 KB | 4 | Federal agency research. |
| 67 | `goals/dev-lifecycle-administration/files/pdf-catalog/pdf-catalog.sqlite3` | 32 KB | 2 | PDF catalog. |
| 68 | `health/hospital-records-backup-2026-09-18.sqlite3` | 32 KB | 5 | Health records. Sensitive — PHI. |
| 69 | `game-data/church-spiritual-awareness/church-spiritual-awareness.sqlite3` | 32 KB | 4 | game-data domain DB (see table list). |
| 70 | `game-data/comps/comps.sqlite3` | 32 KB | 2 | game-data domain DB (see table list). |
| 71 | `game-data/employees/employees.sqlite3` | 32 KB | 5 | game-data domain DB (see table list). |
| 72 | `game-data/audit/audit.sqlite3` | 32 KB | 2 | game-data domain DB (see table list). |
| 73 | `game-data/build-instructions/build_instructions.sqlite3` | 32 KB | 1 | game-data domain DB (see table list). |
| 74 | `game-data/requirements/requirements.sqlite3` | 32 KB | 3 | game-data domain DB (see table list). |
| 75 | `game-data/patient-guidance/patient_guidance.sqlite3` | 32 KB | 4 | game-data domain DB (see table list). |
| 76 | `backups/photo-db-archive-2026-10-10/photos.sqlite3` | 32 KB | 3 | Backup/archive copy. |
| 77 | `social-two-way/outreach-staging.sqlite3` | 28 KB | 4 | Workspace DB (see tables). |
| 78 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/4e738fa1-30ad-4164-9760-bc57e90c0bfb/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 79 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/96f1ead7-2a02-40b0-9ff9-2f10c5233d8c/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 80 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/a2cab30a-e3ec-4ac2-bd01-9dd11f9de130/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 81 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/8f894ce6-a0c3-4e08-ae96-a6458478c3b3/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 82 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/039ff669-474a-4658-aae8-f3a38316e22b/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 83 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/df5a0170-e219-4747-a696-5796688999aa/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 84 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/3fe9f298-8ff5-479f-bb42-4aea734eb4ed/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 85 | `ts-spaces/uss-nimitz-fury-dev-server/.harness/probe-ui/databases/9d7fbbe2-8f07-46b2-bd54-bcca444747d4/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 86 | `ts-spaces/uss-nimitz-fury-dev-server/.space-build/data-workspaces/01522225-3c2c-4bb8-b049-0340e5393d09/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 87 | `space-inspections/0f8dee99-3eed-4278-a6ed-07d607ac9415/data/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 88 | `space-inspections/2d059a37-9cb0-446c-9f83-1ddc210467de/data/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 89 | `space-inspections/619547ca-56ce-407a-a28b-44725cd35da9/data/app.db` | 28 KB | 4 | Space runtime / probe DB (ephemeral build/test artifact). |
| 90 | `music-library/sheet_music.sqlite3` | 28 KB | 2 | Sheet music library. |
| 91 | `ai-assistant/ai.sqlite3` | 28 KB | 3 | AI assistant: cards, chat_logs, help_topics. |
| 92 | `pianomanuel-hub/catalog/catalog.sqlite3` | 28 KB | 3 | Hub catalog. |
| 93 | `game-data/treasury/treasury.sqlite3` | 28 KB | 4 | game-data domain DB (see table list). |
| 94 | `game-data/financial-check/financial_check.sqlite3` | 28 KB | 4 | game-data domain DB (see table list). |
| 95 | `goals/dev-lifecycle-administration/files/apple-maintenance/apple-maintenance.sqlite3` | 24 KB | 5 | Apple maintenance. |
| 96 | `scripts-knowledge/learnings.sqlite3` | 24 KB | 2 | Workspace DB (see tables). |
| 97 | `Root/All my Files Robert/photos-control/photo_backup.sqlite3` | 24 KB | 2 | Root/All my Files live original (photos-control). |
| 98 | `game-data/fund/fund.sqlite3` | 24 KB | 4 | game-data domain DB (see table list). |
| 99 | `game-data/submissions/submissions.sqlite3` | 24 KB | 4 | game-data domain DB (see table list). |
| 100 | `game-data/organ-donation-end-of-life/organ_donation_end_of_life.sqlite3` | 24 KB | 4 | game-data domain DB (see table list). |
| 101 | `game-data/finances/finances.sqlite3` | 24 KB | 4 | game-data domain DB (see table list). |
| 102 | `game-data/spirit/spirit.db` | 24 KB | 4 | game-data domain DB (see table list). |
| 103 | `game-data/spirit/holy-spirit.db` | 24 KB | 4 | game-data domain DB (see table list). |
| 104 | `ship-world/secret-room/secret-room.sqlite3` | 24 KB | 3 | Ship-world secret room. |
| 105 | `nimitz-fury-naming/crew.db` | 24 KB | 2 | Naming crew. |
| 106 | `goals/dev-lifecycle-administration/files/alpha-single-entry/personal-memories.sqlite3` | 20 KB | 1 | Personal memories (alpha single-entry). |
| 107 | `ts-spaces/dashboard/.harness/probe-ui/databases/0ead570c-35eb-412c-a15b-6d7f5a850fab/app.db` | 20 KB | 2 | Space runtime / probe DB (ephemeral build/test artifact). |
| 108 | `game-data/alias/alias.sqlite3` | 20 KB | 2 | game-data domain DB (see table list). |
| 109 | `game-data/check-ins/check_ins.sqlite3` | 20 KB | 3 | game-data domain DB (see table list). |
| 110 | `game-data/intake/intake.sqlite3` | 20 KB | 3 | game-data domain DB (see table list). |
| 111 | `game-data/docs/docs.sqlite3` | 20 KB | 3 | game-data domain DB (see table list). |
| 112 | `game-data/memories/memories.sqlite3` | 20 KB | 4 | game-data domain DB (see table list). |
| 113 | `game-data/action-log/private-books-action.sqlite3` | 20 KB | 4 | game-data domain DB (see table list). |
| 114 | `security/office/security_logs.db` | 20 KB | 4 | Security office logs. |
| 115 | `security/office/mac-bundle/security-office-backup/security_logs.db` | 20 KB | 4 | Security office DB (duplicate of live copy). |
| 116 | `site-database/site.db` | 20 KB | 3 | Site database. |
| 117 | `music-workflows/music-workflows.sqlite3` | 20 KB | 4 | Music workflows. |
| 118 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-01-deploy.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 119 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-02-sunrise.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 120 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-03-standup.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 121 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-04-sunset.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 122 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-05-seed-money.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 123 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-06-vm-tst-backup.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 124 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-07-github.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 125 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-08-sprint.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 126 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-09-jira.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 127 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-10-confluence.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 128 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-11-merge-conflict.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 129 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-12-google-drive.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 130 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-13-encryption.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 131 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-14-onedrive.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 132 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-15-icloud.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 133 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-16-vm-tst-mirrors.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 134 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-17-azure-east.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 135 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-18-standup.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 136 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-19-azure-west.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 137 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-20-azure-central.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 138 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-21-uptime.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 139 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-22-piano.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 140 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-23-sprint.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 141 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-24-gloria-2201.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 142 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-25-studio.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 143 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-26-vm-tst-integr.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 144 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-27-iphone.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 145 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-28-ipad.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 146 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-29-backups.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 147 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-30-mac.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 148 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-31-the-detour.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 149 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-32-pianomanuel-com.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 150 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-33-manuelops.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 151 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-34-standup.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 152 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-35-beta-1-02.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 153 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-36-vm-tst-site.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 154 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-37-sprint.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 155 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-38-the-vault.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 156 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-39-the-harvest.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 157 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-40-the-cloud.sqlite3` | 16 KB | 2 | Monopoly board-game card DB (2 tables). |
| 158 | `scripts-knowledge/test_suite.sqlite3` | 16 KB | 2 | Workspace DB (see tables). |
| 159 | `ts-spaces/dashboard/.harness/probe-ui/databases/c55db1b2-b27a-41a1-ba8c-f0fad31734ad/app.db` | 16 KB | 2 | Space runtime / probe DB (ephemeral build/test artifact). |
| 160 | `game-data/emergency-responders/emergency_responders.sqlite3` | 16 KB | 2 | game-data domain DB (see table list). |
| 161 | `game-data/medicare-home-health/medicare_home_health.sqlite3` | 16 KB | 2 | game-data domain DB (see table list). |
| 162 | `game-data/care-circle/care_circle.sqlite3` | 16 KB | 2 | game-data domain DB (see table list). |
| 163 | `game-data/home-safety/home_safety.sqlite3` | 16 KB | 2 | game-data domain DB (see table list). |
| 164 | `game-data/file_transfers/file_transfers.sqlite3` | 16 KB | 2 | game-data domain DB (see table list). |
| 165 | `game-data/tx_journal/tx_journal.sqlite3` | 16 KB | 2 | game-data domain DB (see table list). |
| 166 | `game-data/big-picture-time/big_picture_time.sqlite3` | 16 KB | 1 | game-data domain DB (see table list). |
| 167 | `game-data/circular-contacts/circular_contacts.sqlite3` | 16 KB | 2 | game-data domain DB (see table list). |
| 168 | `game-data/mission-ops/mission_ops.sqlite3` | 16 KB | 2 | game-data domain DB (see table list). |
| 169 | `security/office/phi_secured.db` | 16 KB | 2 | Security office PHI (secured). Sensitive. |
| 170 | `security/office/mac-bundle/security-office-backup/phi_secured.db` | 16 KB | 2 | Security office DB (duplicate of live copy). |
| 171 | `quotes-book/quotes.sqlite3` | 16 KB | 1 | Quotes book. |
| 172 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/work-streams.sqlite3` | 12 KB | 1 | Workspace DB (see tables). |
| 173 | `ts-spaces/private-web-app/blobs/index.sqlite` | 12 KB | 1 | Space runtime / probe DB (ephemeral build/test artifact). |
| 174 | `game-data/logs/logs.sqlite3` | 12 KB | 2 | game-data domain DB (see table list). |
| 175 | `game-data/alpha-normalized/alpha_normalized.sqlite3` | 12 KB | 2 | game-data domain DB (see table list). |
| 176 | `game-data/private-books/books.sqlite3` | 12 KB | 2 | game-data domain DB (see table list). |
| 177 | `game-data/crew/crew.sqlite3` | 12 KB | 1 | game-data domain DB (see table list). |
| 178 | `game-data/tts-library/tts-library.db` | 12 KB | 2 | game-data domain DB (see table list). |
| 179 | `backups/private-books-backup-a/private-books/books.sqlite3` | 12 KB | 2 | Backup/archive copy. |
| 180 | `game-data/staging/photos-clean-2026-09-20/photos-clean-catalog.sqlite3` | 8 KB | 1 | game-data domain DB (see table list). |
| 181 | `game-data/time/time.sqlite3` | 8 KB | 1 | game-data domain DB (see table list). |
| 182 | `templates/templates.sqlite3` | 8 KB | 1 | Templates. |
| 183 | `test-user-program/test-user-program.db` | 8 KB | 1 | Test-user program. |
| 184 | `life-resume/life-resume.db` | 8 KB | 1 | Life resume. |
| 185 | `ship-build/crew.sqlite3` | 0 B | 0 | Ship-build crew (0 tables — empty/scaffold). |


### 7.1 game-data table reference (53 DBs)

| Database | Tables |
|---|---|
| `game-data/repos/repos.db` | files, repositories |
| `game-data/eve/eve.db` | files, import_log |
| `game-data/photos/unified-photos.sqlite3` | duplicates, files, tags |
| `game-data/icloud-phase2/drive.sqlite3` | entries, import_log |
| `game-data/cards/cards.sqlite3` | card, meta |
| `game-data/icloud-phase2/imessage.sqlite3` | import_log, messages, threads |
| `game-data/icloud-phase2/notes.sqlite3` | import_log, notes, notes_fts, notes_fts_config, notes_fts_data, notes_fts_docsize, notes_fts_idx |
| `game-data/icloud-phase2/reminders.sqlite3` | import_log, reminders |
| `game-data/health-records/records.db` | records |
| `game-data/manuelops/manuelops-beta.sqlite3` | change_log, circle, idea_card, meta, reminder, song, source_file, track |
| `game-data/balance/balance.sqlite3` | integrity_log, meta, parties, positions, questions, sync_log, workstreams |
| `game-data/icloud-phase2/photos.sqlite3` | import_log, photos |
| `game-data/caretaker/caretaker.sqlite3` | care_principles, identity_card, interaction_scripts, meta, robot_notes, routines |
| `game-data/phi/phi.sqlite3` | audit_log, consents, encounters, focus_group_roster, meta, patients |
| `game-data/hipaa-compliance/hipaa_compliance.sqlite3` | audit_summaries, baa_vendors, incident_log, meta, policies, risk_assessments, training_records |
| `game-data/staging/staging.sqlite3` | builds, meta, queue, staging_items, usage_ledger |
| `game-data/church-spiritual-awareness/church-spiritual-awareness.sqlite3` | figures, meta, reflections, themes |
| `game-data/comps/comps.sqlite3` | comps, meta |
| `game-data/employees/employees.sqlite3` | departments, employees, meta, positions, teams |
| `game-data/audit/audit.sqlite3` | audit_events, meta |
| `game-data/build-instructions/build_instructions.sqlite3` | instructions |
| `game-data/requirements/requirements.sqlite3` | follow_ups, requirements, scenarios |
| `game-data/patient-guidance/patient_guidance.sqlite3` | daily_steps, guidance_notes, routines, wins_log |
| `game-data/treasury/treasury.sqlite3` | accounts, design_laws, ledger, meta |
| `game-data/financial-check/financial_check.sqlite3` | check_questions, check_responses, check_sessions, meta |
| `game-data/fund/fund.sqlite3` | allocations, contributions, funds, meta |
| `game-data/submissions/submissions.sqlite3` | deletion_log, meta, submissions, uploads |
| `game-data/organ-donation-end-of-life/organ_donation_end_of_life.sqlite3` | advance_documents, donor_registration, meta, resources |
| `game-data/finances/finances.sqlite3` | accounts, budgets, meta, transactions |
| `game-data/spirit/spirit.db` | experiences, sls_sessions, spirit_photos, visits |
| `game-data/spirit/holy-spirit.db` | beckonings, care_tiers, connections, heavenly_army |
| `game-data/alias/alias.sqlite3` | aliases, meta |
| `game-data/check-ins/check_ins.sqlite3` | checkin_log, meta, people |
| `game-data/intake/intake.sqlite3` | meta, pending_writes, validation_errors |
| `game-data/docs/docs.sqlite3` | entries, meta, xrefs |
| `game-data/memories/memories.sqlite3` | ai_requests, dreams, memories, sub_memories |
| `game-data/action-log/private-books-action.sqlite3` | actions, backups, files, pending_taps |
| `game-data/emergency-responders/emergency_responders.sqlite3` | meta, responders |
| `game-data/medicare-home-health/medicare_home_health.sqlite3` | meta, providers |
| `game-data/care-circle/care_circle.sqlite3` | circle_contacts, meta |
| `game-data/home-safety/home_safety.sqlite3` | equipment_items, meta |
| `game-data/file_transfers/file_transfers.sqlite3` | files, meta |
| `game-data/tx_journal/tx_journal.sqlite3` | meta, tx |
| `game-data/big-picture-time/big_picture_time.sqlite3` | epochs |
| `game-data/circular-contacts/circular_contacts.sqlite3` | circles, contact_circles |
| `game-data/mission-ops/mission_ops.sqlite3` | assignments, demo_requests |
| `game-data/logs/logs.sqlite3` | app_logs, audit_log |
| `game-data/alpha-normalized/alpha_normalized.sqlite3` | normalization_log, normalized_memories |
| `game-data/private-books/books.sqlite3` | books, tags |
| `game-data/crew/crew.sqlite3` | crew_members |
| `game-data/tts-library/tts-library.db` | playlists, tracks |
| `game-data/staging/photos-clean-2026-09-20/photos-clean-catalog.sqlite3` | files |
| `game-data/time/time.sqlite3` | events |


---

## 8. Sources & provenance

- Live probe: `python3 /tmp/db-inventory.py` (read-only, `mode=ro`), Dec 8 2026. Full CSV: `/tmp/db-inventory.csv` (570 files incl. symlinks/mirrors); deduped unique list: `/tmp/db-primary-dedup.csv` (185).
- Dec 2 database-management design: `~/workspace/your_files/database-management-design-2026-12-02.md` (MSSQL `DatabaseManagement`, 10 tables; SQLite `dbmgmt_*` staging §6; blocked §7 — USS-1437).
- HR design: `~/workspace/your_files/hr-database-design-2026-12-02.md` (source of `dbmgmt_hr_*`).
- Cross-tags: `~/workspace/your_files/database-cross-tags-2026-12-02.json` (3,019 titles; 1,218 multi-location).
- LPM 1,200: `~/workspace/stories-board/site-stories-lpm1200-2026-12-02.json`.
- Prior aggregate: `~/workspace/database-aggregate/all_databases.sqlite` (`_db_catalog`, `_provenance`, Oct 2 2026).
- Control-plane catalog: `~/workspace/control-plane/control.sqlite3` (Nov 18 2026).
- Blockers on record: MSSQL target blocked (USS-1437); disk quota Red Alert (USS-1808 — btrfs quota, ~0.5–0.75 GB usable; never trust `df`).
- Standing order (Dec 8, 2026): "Always update my USS-NIMITZ-FURY in the Atlassian account" — the trifecta (Confluence, Jira, GitHub) stays in sync with every piece of work. A Jira ticket + Confluence page for this design/build is the parent agent's call under that order.

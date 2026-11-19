# DB LINK PLAN — "Databases: Link All" — 2026-10-20

**Status: PLAN ONLY.** Every database below was opened **read-only** (SQLite URI `mode=ro`) or not opened at all. Nothing was merged, copied, modified, or deleted. Written for Robert's Oct 20 order *"new reminders data bases link all."*

**Snapshot note:** the workspace is live — sibling jobs (bookmarks merge, stories board build, OneDrive/Mac pulls) were writing to the tree while this inventory ran, and counts drifted by a few files between passes. Figures below are the final foreground pass, 2026-10-20 ~21:1x EDT.

## Headline numbers

| Measure | Count |
|---|---|
| Database/data files found (`*.db`, `*.sqlite`, `*.sqlite3`, `*.sql`) | **402** |
| — database-extension files | 268 |
| — `.sql` script files | 134 |
| Real SQLite files (magic-header verified) | **265** |
| Non-SQLite files wearing a database extension | 3 |
| Total size, all 402 files | **954,041,090 bytes (~954 MB)** |
| Total size, real SQLite only | 946,483,200 bytes |
| `PRAGMA integrity_check` | **ok on all 265 real SQLite files — 0 non-ok, 0 errors** |

> Integrity note: the full read-only `integrity_check` sweep ran to completion over every real SQLite file in the tree: **265/265 ok, zero errors**. No database on the ship is excluded from linking on health grounds. (An intermediate readout during planning showed a partial count; the completed sweep's figures are the ones above and they match the foreground inventory exactly.)

## The databases that matter (curated)

| Database | Size | What it is | Key tables |
|---|---|---|---|
| `data/ship-data.db` | 131,072 B | **The ship's index of indexes** — catalog of databases, imports, files, emails; Confluence index imports landed here Oct 20 (databases 8→11, imports 4→5) | `databases`, `imports`, `files`, `emails`, `commands`, `discoveries` + the BETA set (`circle`, `idea_card`, `reminder`, `song`, `source_file`, `track`, `tts_file`, `tts_mantra`, `tts_script`) |
| `stories-board/all-stories-v2.json` | 2,250,729 B | **The stories dataset** — 1,192 records (1,153 Jira PMC issues + 39 hierarchy drafts); fields incl. `key`, `jira_id`, `epic_key`, `m500{domain,layer,type}`, statuses To Do 904 / Done 208 / In Progress 41 | (JSON — the `stories` table-to-be) |
| `ai_cross/copilot-pipe/outbox/DIRECTIONS-2026-10-20-sql-stories-pathways.md` | 4,223 B | The Copilot work package: build `pathways-2026-10-20-v1.sqlite` (schema `stories`, `pathways`, `pathway_steps`, `story_evidence`, `story_links`) | — (directions, already pigeoned, briefings row id 152) |
| `nimitz-fury-naming/cross-comms.db` | 57,344 B | **The Carrier Pigeon mailbox** — inter-AI briefings (eve/grok/copilot), incl. row id 152 carrying the Copilot directions | `briefings`, `responses`, `ai_endpoints`, `crew`, `trials` |
| `user/files/ManuelOps_BETA_seeded_2026-10-19.sqlite` | 110,592 B | The seeded BETA — shares its 12-table schema with ship-data.db's BETA set | `circle`, `idea_card`, `reminder`, `song`, `source_file`, `track`, `tts_file`, `tts_mantra`, `tts_script`, `change_log`, `meta` |
| `user/files/ManuelOps_MSSQL_AI.sql` (+ twin in `game-data/manuelops/`) | — | T-SQL source, 11 tables (per Copilot directions); SQLite sibling at `game-data/manuelops/manuelops-beta.sqlite3` (86,016 B) | (T-SQL DDL) |
| `database-aggregate/all_databases.sqlite` | 26,411,008 B | **A pre-existing aggregate: 493 tables** — an earlier "all databases in one" build. A byte-size-identical twin sits in `SANDBOX/quarantine-2026-10-10/your_files/database-handoff/` | 493 tables (aggregate) |
| `nimitz-fury-naming/MEMORY-USS-NIMITZ-FURY.db` | 8,601,600 B | The ship's named memory DB | (see Appendix A) |
| `pianomanuel-hub/contacts/contacts.sqlite3` | 1,122,304 B | Hub contacts store | (see Appendix A) |
| `game-data/icloud-phase2/drive.sqlite3` (+ pre-refresh backup) | 962,560 B | iCloud Drive index from the phase-2 build; its `.sql` twins (`reminders.sql`, `photos.sql`) each exist in **three** places (`.jarvis/artifacts-backup-2026-10-11/…`, `SANDBOX/quarantine-2026-10-10/…`, `goals/social-friends-and-icloud-data-databases/files/…`) | (see Appendix A) |
| `.jarvis/mac-archive-pull/…` (the bulk of the 954 MB) | ~850 MB | Mac archive pulls of app library DBs — `files_main.db` (up to 185,921,536 B), `photos_main.db` (~91 MB), in **multiple copies** incl. "copy 2 / copy 3" variants, 2 tables / 4 tables each | file/photo catalogs |
| `ts-spaces/web-archive/app.db` (+ build/probe twins) | 41,541,632 B | Web-archive app DB, 11 tables | (see Appendix A) |

## How the databases link to each other

1. **PMC story keys are the spine.** `all-stories-v2.json` keys (PMC-1…PMC-1158 + drafts) are the same keys Jira holds, the same keys the M500 CSV carries (`m500` block: domain/layer/type), and the same keys the Copilot `stories` table is keyed on. Anything that mentions a PMC key joins to everything else that does.
2. **Pathways are the second spine.** The Copilot build's `pathways` / `pathway_steps` assign stories to the six life pathways (Music, Ministry, Systems, Sea, Family, Patient Mission) with a `lesson` per step; `story_links` (from_key, to_key, relation) is the web between stories; `story_evidence` (kind jira|file|photo|document + locator) is the bridge **out** of the stories world into files — its locators point at exactly what `ship-data.db`'s `files`/`imports` tables catalog.
3. **ship-data.db is the catalog of catalogs.** Its `databases` and `imports` tables are the registry this plan's Appendix A should be reconciled against (Next Step 4): every real database on the ship should have one row there, and every import (MS 365, OneDrive, iCloud-to-MS when it runs) one `imports` row.
4. **Cross-comms links by reference, not by key.** `cross-comms.db` briefings carry PMC keys and file paths inside `topic`/`code_block` text (e.g. COPILOT-DIR-1020 → the directions file → the pathways build). There is no foreign key; a parse pass over briefing text mints `story_links` rows (Next Step 5).
5. **Contacts link through people, carefully.** `pianomanuel-hub/contacts/contacts.sqlite3` and the iCloud-phase2 stores hold the people the Family/Ministry pathways are about — but contacts are PROTECTED (Robert's standing rule): linkage is read-only, by name reference into `story_evidence` notes, never a contacts merge, never a write.
6. **The aggregate is a shortcut and a risk.** `database-aggregate/all_databases.sqlite` (493 tables) already fuses many sources into one file, and its quarantine twin doubles it. It predates the v2 stories dataset and the pathways schema, so it is a *source to reconcile against*, not the link target. Nobody should build on it until its provenance (which sources, which edition) is written down.
7. **Two Sides tagging is the cross-cut.** Left (logic) / Right (creative) is already a column in the Copilot `stories` schema and the BETA set's world (TTS tables = Right; databases/imports = Left). The pathways build's *Two Sides balance* query is the join that proves the tagging is consistent across all linked stores.

## What the Copilot SQL build already covers

- The full pathways schema (`stories`, `pathways`, `pathway_steps`, `story_evidence`, `story_links`), idempotent DDL, upsert-by-key loads with edition bumps.
- Sources: Mission 500 CSV (PMC-658…PMC-1158), the named stories (PMC-643…657, PMC-834, PMC-655), and read-only reference to `ship-data.db`, `ManuelOps_MSSQL_AI.sql`, and the BETA SQLite.
- The five life queries (walk a pathway; a story's whole world; crossroads ≥3 pathways; gaps; Two Sides balance), SQLite dialect + T-SQL notes, versioned output `pathways-2026-10-20-v1.sqlite`, run report with no silent drops.

## What's missing

1. **The v2 dataset is not a named source.** The directions load the M500 CSV + named stories — but the ship's complete, current corpus is `all-stories-v2.json` (1,192 records incl. the 39 Captain's-calls drafts and all 1,153 Jira issues, with `epic_key` and `m500` blocks already resolved). Loading from CSV alone would rebuild a subset and re-do the M500 matching the v2 build already solved. The directions need one amendment: **v2 JSON is the primary story source**; CSV becomes a cross-check.
2. **PMC-1001…1158 nulls.** In v2, the last export file lacked Parent/Comment/Sprint columns, so those fields are null for 158 records (not exported ≠ absent in Jira). The pathways load inherits the holes; the run report must carry them as known gaps.
3. **Cross-comms is unlinked.** No step yet turns briefing text references into `story_links`/`story_evidence` rows.
4. **ship-data.db's registry is behind the tree.** Its `databases` table (11 rows after Oct 20) vs. 265 real SQLite files on disk: the catalog does not yet know about the mac-archive pulls, the ts-spaces app DBs, the aggregate, or most game-data stores.
5. **The aggregate's provenance is undocumented** (see Linkage §6) and it exists twice (live + quarantine twin).
6. **Massive duplicate weight in mac-archive-pull.** Multiple copies of `files_main.db` / `photos_main.db` (incl. "copy 2/3") account for most of the ~954 MB. They are archive pulls, not live stores — linking needs only the newest verified copy of each; the rest is a dedupe **decision list for Robert's tap**, never an automatic deletion.
7. **Integrity — closed during planning, not a gap:** the completed sweep verified all 265 real SQLite files ok (see headline note). Recorded here so nobody re-opens it.
8. **Key material stays out — by design.** Encrypted stores (e.g. `contacts-post-dedupe.sqlite3.enc`, 228 KB, in OneDrive 'Keys') are not SQLite-readable and are **excluded from linking entirely** under Robert's one-copy-per-cloud key rule. Not a gap; a boundary.

## Exact next build steps

1. **Integrity verification — DONE during planning.** Full read-only sweep: 265/265 real SQLite files ok, 0 errors. (Kept as Step 1 so the numbering the rest of this plan references stays stable.)
2. **Amend the Copilot directions (one paragraph, new dated edition of the directions file).** Add `all-stories-v2.json` as the primary story source (CSV as cross-check), and name the PMC-1001…1158 null fields as known gaps for the run report. Pigeon the amendment as a new briefings row; the original directions stay untouched (versioning rule).
3. **Copilot builds `pathways-2026-10-20-v1.sqlite`** per the (amended) directions — schema, loads, pathway assignments as overridable rows, five queries, run report. Eve verifies: row counts vs. v2 (1,192 stories), spot-walks one pathway, checks the gaps query lists exactly the known gaps.
4. **Reconcile the registry.** Load Appendix A of this plan into `ship-data.db` as a new `imports` edition: one `databases` row per real SQLite file (path, size, tables, integrity), so the catalog finally matches the tree. Copy-only against every source; the only writes are to ship-data.db's registry tables, on Robert's go.
5. **Mint the cross-comms links.** Parse `cross-comms.db` briefings/responses for PMC keys and workspace paths; emit candidate `story_links` / `story_evidence` rows into the pathways DB as *proposed* rows (human-overridable, per the directions' pathway-builder rule).
6. **Document the aggregate.** One page: which sources fed `database-aggregate/all_databases.sqlite`, when, and whether its quarantine twin is identical (hash both — read-only). Until then, treat it as read-only reference.
7. **Dedupe decision list (Robert's tap only).** From the mac-archive duplicates: newest verified copy per app DB kept, the rest listed with sizes (~hundreds of MB reclaimable). **Nothing deleted in this plan or any step above.**
8. **Manifest the link layer.** When steps 3–5 land, write a `LINK-MANIFEST` beside the pathways DB in the MS 365 import's manifest shape (edition, sources, counts, incidents, errors outstanding) so the linked layer is as auditable as the imports.

*Plan ends. Execution order recommended: 1 is already done — start at 2 → 3, then 4–6 in parallel, 7 whenever Robert wants the space conversation, 8 as the wrapper.*

---

## Appendix A — Full inventory: database-extension files (268)

Integrity column: result of the 2026-10-20 read-only `PRAGMA integrity_check` sweep — every real SQLite file below returned **ok** (265/265). Table lists are truncated at ~140 characters.

| # | Path (relative to ~/workspace) | Size | Tables | Integrity |
|---|---|---|---|---|
| 1 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/drive.db` | 248 KB | entries, import_log | ok |
| 2 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/imessage.db` | 400 KB | import_log, messages, threads | ok |
| 3 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/mail.db` | 1.4 MB | emails, emails_fts, emails_fts_config, emails_fts_data, emails_fts_docsize, emails_fts_idx, import_log | ok |
| 4 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/notes.db` | 320 KB | import_log, notes, notes_fts, notes_fts_config, notes_fts_data, notes_fts_docsize, notes_fts_idx | ok |
| 5 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/photos.db` | 28 KB | import_log, photos | ok |
| 6 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/reminders.db` | 156 KB | import_log, reminders, reminders_fts, reminders_fts_config, reminders_fts_data, reminders_fts_docsize, reminders_fts_idx | ok |
| 7 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioCommon/Preference/Config.sqlite` | 28 KB | Aggregate, CategoryCloud, CategoryFolderPath, Login, Other, sqlite_sequence | ok |
| 8 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioCommon/Preference/LoginInfo.sqlite` | 16 KB | Login, PermanentLoginInfo, sqlite_sequence | ok |
| 9 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioPaintVer1_5_0/ApplicationState/ApplicationRestoringState.sqlite` | 12 KB | ApplicationRestoringState, sqlite_sequence | ok |
| 10 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioPaintVer1_5_0/DontShowMessage/dontshowmessage.sqlite` | 12 KB | DontShowMessage, sqlite_sequence | ok |
| 11 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioPaintVer1_5_0/Preference/Config.sqlite` | 148 KB | AlignDistribute, Animation, Canvas, ComicFrame, Command, Cursor, File, Gallery, Gesture, GestureOption, IccProfile, Interface, JoyPadTabM… | ok |
| 12 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioPaintVer1_5_0/Preference/Config_ios.sqlite` | 148 KB | AlignDistribute, Animation, Canvas, ComicFrame, Command, Cursor, File, Gallery, Gesture, GestureOption, IccProfile, Interface, JoyPadTabM… | ok |
| 13 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioVer1_5_0/DontShowMessage/dontshowmessage.sqlite` | 12 KB | DontShowMessage, sqlite_sequence | ok |
| 14 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioVer1_5_0/Notification/AppRisk.sqlite` | 16 KB | Risk, Status, sqlite_sequence | ok |
| 15 | `.jarvis/mac-archive-pull/Documents/CELSYS/CLIPStudioVer1_5_0/Preference/Config.sqlite` | 32 KB | Cloud, Interface, Login, Other, Performance, ShortcutInfo, sqlite_sequence | ok |
| 16 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/History.db` | 1,020 KB | history_client_versions, history_event_listeners, history_events, history_items, history_items_to_tags, history_tags, history_tombstones,… | ok |
| 17 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/ROBERT !!!!!.lunatemplate/0cc9be248661497ba17088deb3565053.db` | 1.1 MB | ara_documents, ara_persistent_objects, automation, automation_vault, banks, buses, chords, clips, contexts, controls, effect_controls_vau… | ok |
| 18 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/ai_cross.db` | 52 KB | items, meta, status_log | ok |
| 19 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/ai_imports.db` | 32 KB | imports, meta, sqlite_sequence | ok |
| 20 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/bookmarks_main copy 2.db` | 1.5 MB | bookmarks | ok |
| 21 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/bookmarks_main copy.db` | 1.1 MB | bookmarks | ok |
| 22 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/bookmarks_main.db` | 1.5 MB | bookmarks | ok |
| 23 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/bookmarks_main_import.db` | 892 KB | bookmarks | ok |
| 24 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/chief_of_staff_mirror.db` | 68 KB | blockers, dbs, hubs, meta, paths, protect_forever, recent_ops, routines, security_notes, standing_rules | ok |
| 25 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/chrome.db` | 288 KB | cluster_keywords, cluster_visit_duplicates, clusters, clusters_and_visits, content_annotations, context_annotations, downloads, downloads… | ok |
| 26 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/circles_of_joy.db` | 40 KB | circles, links, meta, people, places, practices, predictions, sources | ok |
| 27 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/crossref_index copy.db` | 64 KB | documents, entities, links, meta, resume_tags, timeline_events | ok |
| 28 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/crossref_index.db` | 44 KB | documents, entities, links, meta, resume_tags, timeline_events | ok |
| 29 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/dns_resolve.db` | 28 KB | hosts_snapshot, meta, notes, resolve_checks, sqlite_sequence | ok |
| 30 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/favorites.db` | 620 KB | folders, link_tags, links, meta, tags | ok |
| 31 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/files_main copy 2.db` | 64.0 MB | files, sqlite_sequence | ok |
| 32 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/files_main copy 3.db` | 47.4 MB | files, sqlite_sequence | ok |
| 33 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/files_main copy.db` | 1.1 MB | files | ok |
| 34 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/files_main.db` | 1.1 MB | files | ok |
| 35 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/health_main copy 2.db` | 68 KB | conditions, imaging, immunizations, labs, medications, procedures, sources, theories, vitals | ok |
| 36 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/health_main copy.db` | 48 KB | conditions, imaging, immunizations, labs, medications, procedures, sources, theories, vitals | ok |
| 37 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/health_main.db` | 48 KB | conditions, imaging, immunizations, labs, medications, procedures, sources, theories, vitals | ok |
| 38 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/index_mirror.db` | 32 KB | db_catalog, db_indexes_created, db_tables | ok |
| 39 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/main_thing copy 2.db` | 1.8 MB | attached_dbs, contact_refs, crossref_links, entities, entity_tags, meta, photo_refs, results, tags | ok |
| 40 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/main_thing copy 3.db` | 1.7 MB | attached_dbs, contact_refs, crossref_links, entities, entity_tags, meta, photo_refs, results, tags | ok |
| 41 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/main_thing copy.db` | 1.2 MB | attached_dbs, contact_refs, crossref_links, entities, entity_tags, meta, photo_refs, results, tags | ok |
| 42 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/medical_records.db` | 84 KB | conditions, documents, encounters, imaging, immunizations, import_log, labs, medications, patients, procedures, sources, theories, vitals | ok |
| 43 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/onedrive_main copy.db` | 48 KB | files, folders, meta, pending_upload, scan_runs | ok |
| 44 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/onedrive_main.db` | 1.3 MB | meta, onedrive_items | ok |
| 45 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_main copy 2.db` | 2.6 MB | email_tag_hits, photo_dupes, photos, sqlite_sequence | ok |
| 46 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_main copy 3.db` | 36.9 MB | email_tag_hits, photo_dupes, photos, sqlite_sequence | ok |
| 47 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_main copy.db` | 1.6 MB | email_tag_hits, photo_dupes, photos, sqlite_sequence | ok |
| 48 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_main.db` | 5.6 MB | email_tag_hits, photo_dupes, photos, sqlite_sequence | ok |
| 49 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_people_places.db` | 13.0 MB | contacts_link, meta, people, photo_people, photo_places, photos, places | ok |
| 50 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/public_records.db` | 76 KB | records, sources, sqlite_sequence | ok |
| 51 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/safari-checkpoint.db` | 1,020 KB | history_client_versions, history_event_listeners, history_events, history_items, history_items_to_tags, history_tags, history_tombstones,… | ok |
| 52 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/safari.db` | 1,020 KB | history_client_versions, history_event_listeners, history_events, history_items, history_items_to_tags, history_tags, history_tombstones,… | ok |
| 53 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/security copy copy.db` | 12 KB | secrets | ok |
| 54 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/security copy.db` | 20 KB | policies, secrets | ok |
| 55 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/security.db` | 12 KB | secrets | ok |
| 56 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/sheet_music copy 2.db` | 24 KB | sheet_music, sqlite_sequence | ok |
| 57 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/sheet_music copy 3.db` | 16 KB | sheet_music, sqlite_sequence | ok |
| 58 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/sheet_music copy.db` | 16 KB | sheet_music, sqlite_sequence | ok |
| 59 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/sheet_music.db` | 16 KB | sheet_music, sqlite_sequence | ok |
| 60 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/social_contacts.db` | 208 KB | social_contacts, sqlite_sequence, sync_runs | ok |
| 61 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/social_main copy 2.db` | 232 KB | contacts, follows, import_log, import_runs, platforms, posts_index, profiles, sqlite_sequence | ok |
| 62 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/social_main copy.db` | 120 KB | contacts, follows, import_log, import_runs, platforms, posts_index, profiles, sqlite_sequence | ok |
| 63 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/system_prefs copy 2.db` | 20 KB | apple_important, sqlite_sequence | ok |
| 64 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/system_prefs copy 3.db` | 20 KB | apple_important, sqlite_sequence | ok |
| 65 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/system_prefs copy.db` | 40 KB | apple_important, prefs, prefs_lint | ok |
| 66 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/system_prefs.db` | 28 KB | apple_important, prefs, prefs_lint | ok |
| 67 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/tags_main copy 2.db` | 120 KB | devices_sync, meta, public_records, significant_issues, sqlite_sequence, tag_sources, tags | ok |
| 68 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/tags_main copy 3.db` | 128 KB | devices_sync, meta, public_records, significant_issues, sqlite_sequence, tag_sources, tags | ok |
| 69 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/tags_main copy copy.db` | 100 KB | devices_sync, meta, public_records, significant_issues, sqlite_sequence, tag_sources, tags | ok |
| 70 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/tags_main copy.db` | 3.5 MB | devices_sync, file_tags, meta, public_records, significant_issues, sqlite_sequence, tag_sources, tags | ok |
| 71 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/webapps_main copy 2.db` | 16 KB | sqlite_sequence, webapps | ok |
| 72 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/webapps_main copy.db` | 16 KB | mysql_backups, webapp_backups, webapps | ok |
| 73 | `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/webapps_main.db` | 20 KB | mysql_backups, webapp_backups, webapps | ok |
| 74 | `.jarvis/mac-archive-pull/Documents/Documents/MainDB/bookmarks_main.db` | 20 KB | bookmarks, sqlite_sequence | ok |
| 75 | `.jarvis/mac-archive-pull/Documents/Documents/MainDB/files_main.db` | 168.2 MB | files, sqlite_sequence | ok |
| 76 | `.jarvis/mac-archive-pull/Documents/Documents/MainDB/photos_main.db` | 85.0 MB | email_tag_hits, photo_dupes, photos, sqlite_sequence | ok |
| 77 | `.jarvis/mac-archive-pull/Documents/Documents/MainDB/system_prefs.db` | 20 KB | apple_important, sqlite_sequence | ok |
| 78 | `.jarvis/mac-archive-pull/Documents/Documents/MainDB/webapps_main.db` | 16 KB | sqlite_sequence, webapps | ok |
| 79 | `.jarvis/mac-archive-pull/Documents/MainDB/bookmarks_main.db` | 20 KB | bookmarks, sqlite_sequence | ok |
| 80 | `.jarvis/mac-archive-pull/Documents/MainDB/files_main.db` | 177.3 MB | files, sqlite_sequence | ok |
| 81 | `.jarvis/mac-archive-pull/Documents/MainDB/photos_main.db` | 86.9 MB | email_tag_hits, photo_dupes, photos, sqlite_sequence | ok |
| 82 | `.jarvis/mac-archive-pull/Documents/MainDB/system_prefs.db` | 20 KB | apple_important, sqlite_sequence | ok |
| 83 | `.jarvis/mac-archive-pull/Documents/MainDB/webapps_main.db` | 16 KB | sqlite_sequence, webapps | ok |
| 84 | `Root/All my Files Robert/photos-control/photo_backup.sqlite3` | 24 KB | backup_runs, photos | ok |
| 85 | `Root/All my Files Robert/photos-control/photo_graph.sqlite3` | 48 KB | photo_contacts, photo_links, photo_places, photo_security, places, record_links | ok |
| 86 | `Root/All my Files Robert/photos-control/photo_metadata.sqlite3` | 36 KB | metadata_reads, photo_tags, tag_policy, tag_runs, tags | ok |
| 87 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/drive.db` | 248 KB | entries, import_log | ok |
| 88 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/imessage.db` | 400 KB | import_log, messages, threads | ok |
| 89 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/mail.db` | 1.4 MB | emails, emails_fts, emails_fts_config, emails_fts_data, emails_fts_docsize, emails_fts_idx, import_log | ok |
| 90 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/notes.db` | 320 KB | import_log, notes, notes_fts, notes_fts_config, notes_fts_data, notes_fts_docsize, notes_fts_idx | ok |
| 91 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/photos.db` | 28 KB | import_log, photos | ok |
| 92 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/reminders.db` | 156 KB | import_log, reminders, reminders_fts, reminders_fts_config, reminders_fts_data, reminders_fts_docsize, reminders_fts_idx | ok |
| 93 | `SANDBOX/quarantine-2026-10-10/mac-home-mirror/Pictures/Photos Library copy.photoslibrary/database/photos.db` | 48 KB | LiGlobals, LiLibHistory | ok |
| 94 | `SANDBOX/quarantine-2026-10-10/mac-home-mirror/Pictures/Photos Library.photoslibrary/database/metaSchema.db` | 48 KB | LiGlobals, LiLibHistory | ok |
| 95 | `SANDBOX/quarantine-2026-10-10/mac-home-mirror/Pictures/Photos Library.photoslibrary/database/photos.db` | 48 KB | LiGlobals, LiLibHistory | ok |
| 96 | `SANDBOX/quarantine-2026-10-10/your_files/database-handoff/all_databases.sqlite` | 25.2 MB | _db_catalog, _provenance, ai__cards, ai__chat_logs, ai__help_topics, alias__aliases, alias__meta, all_photos__duplicate_flags, all_photos… | ok |
| 97 | `ai-assistant/ai.sqlite3` | 28 KB | cards, chat_logs, help_topics | ok |
| 98 | `backups/metadata-catalog/catalog.db` | 13.5 MB | items, sources | ok |
| 99 | `backups/photo-db-archive-2026-10-10/all-photos.sqlite3` | 44 KB | duplicate_flags, photos | ok |
| 100 | `backups/photo-db-archive-2026-10-10/photos.sqlite3` | 32 KB | duplicates, files, meta | ok |
| 101 | `backups/photo-db-archive-2026-10-10/photos_all.sqlite3` | 48 KB | devices, files, pull_log, schema_version, sqlite_sequence | ok |
| 102 | `backups/photos-catalog-pre-aggressive-2026-09-20T2035Z.sqlite3` | 32 KB | duplicates, files, meta | ok |
| 103 | `backups/photos_all-pre-camera-sync-2026-09-21.sqlite3` | 48 KB | devices, files, pull_log, schema_version, sqlite_sequence | ok |
| 104 | `backups/private-books-backup-a/private-books/books.sqlite3` | 12 KB | books, tags | ok |
| 105 | `backups/private-books-backup-b/private-books/books.sqlite3` | 12 KB | books, tags | ok |
| 106 | `contacts-inventory/contacts-inventory-2026-09-29.sqlite3` | 372 KB | device_contacts, messenger_contacts, meta, overlap_name_match | ok |
| 107 | `control-plane/control.sqlite3` | 48 KB | databases, meta | ok |
| 108 | `data/ship-data.db` | 128 KB | circle, commands, databases, discoveries, emails, files, idea_card, imports, reminder, song, source_file, track, tts_file, tts_mantra, tt… | ok |
| 109 | `database-aggregate/all_databases.sqlite` | 25.2 MB | _db_catalog, _provenance, ai__cards, ai__chat_logs, ai__help_topics, alias__aliases, alias__meta, all_photos__duplicate_flags, all_photos… | ok |
| 110 | `game-data/action-log/private-books-action.sqlite3` | 20 KB | actions, backups, files, pending_taps | ok |
| 111 | `game-data/alias/alias.sqlite3` | 20 KB | aliases, meta | ok |
| 112 | `game-data/alpha-normalized/alpha_normalized.sqlite3` | 12 KB | normalization_log, normalized_memories | ok |
| 113 | `game-data/audit/audit.sqlite3` | 32 KB | audit_events, meta | ok |
| 114 | `game-data/balance/balance.sqlite3` | 64 KB | integrity_log, meta, parties, positions, questions, sqlite_sequence, sync_log, workstreams | ok |
| 115 | `game-data/big-picture-time/big_picture_time.sqlite3` | 16 KB | epochs | ok |
| 116 | `game-data/build-instructions/build_instructions.sqlite3` | 32 KB | instructions | ok |
| 117 | `game-data/cards/cards.sqlite3` | 876 KB | card, meta | ok |
| 118 | `game-data/care-circle/care_circle.sqlite3` | 16 KB | circle_contacts, meta | ok |
| 119 | `game-data/caretaker/caretaker.sqlite3` | 52 KB | care_principles, identity_card, interaction_scripts, meta, robot_notes, routines | ok |
| 120 | `game-data/check-ins/check_ins.sqlite3` | 20 KB | checkin_log, meta, people | ok |
| 121 | `game-data/church-spiritual-awareness/church-spiritual-awareness.sqlite3` | 32 KB | figures, meta, reflections, themes | ok |
| 122 | `game-data/circular-contacts/circular_contacts.sqlite3` | 16 KB | circles, contact_circles | ok |
| 123 | `game-data/comps/comps.sqlite3` | 32 KB | comps, meta, sqlite_sequence | ok |
| 124 | `game-data/crew/crew.sqlite3` | 12 KB | crew_members | ok |
| 125 | `game-data/docs/docs.sqlite3` | 20 KB | entries, meta, xrefs | ok |
| 126 | `game-data/emergency-responders/emergency_responders.sqlite3` | 16 KB | meta, responders | ok |
| 127 | `game-data/employees/employees.sqlite3` | 32 KB | departments, employees, meta, positions, teams | ok |
| 128 | `game-data/file_transfers/file_transfers.sqlite3` | 16 KB | files, meta | ok |
| 129 | `game-data/finances/finances.sqlite3` | 24 KB | accounts, budgets, meta, transactions | ok |
| 130 | `game-data/financial-check/financial_check.sqlite3` | 28 KB | check_questions, check_responses, check_sessions, meta | ok |
| 131 | `game-data/fund/fund.sqlite3` | 24 KB | allocations, contributions, funds, meta | ok |
| 132 | `game-data/health-records/records.db` | 96 KB | records, sqlite_sequence | ok |
| 133 | `game-data/hipaa-compliance/hipaa_compliance.sqlite3` | 44 KB | audit_summaries, baa_vendors, incident_log, meta, policies, risk_assessments, training_records | ok |
| 134 | `game-data/home-safety/home_safety.sqlite3` | 16 KB | equipment_items, meta | ok |
| 135 | `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/drive.sqlite3` | 884 KB | entries, import_log | ok |
| 136 | `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/imessage.sqlite3` | 404 KB | import_log, messages, threads | ok |
| 137 | `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/notes.sqlite3` | 332 KB | import_log, notes, notes_fts, notes_fts_config, notes_fts_data, notes_fts_docsize, notes_fts_idx | ok |
| 138 | `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/photos.sqlite3` | 56 KB | import_log, photos | ok |
| 139 | `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/reminders.sqlite3` | 148 KB | import_log, reminders | ok |
| 140 | `game-data/icloud-phase2/drive.sqlite3` | 940 KB | entries, import_log | ok |
| 141 | `game-data/icloud-phase2/imessage.sqlite3` | 404 KB | import_log, messages, threads | ok |
| 142 | `game-data/icloud-phase2/notes.sqlite3` | 332 KB | import_log, notes, notes_fts, notes_fts_config, notes_fts_data, notes_fts_docsize, notes_fts_idx | ok |
| 143 | `game-data/icloud-phase2/photos.sqlite3` | 56 KB | import_log, photos | ok |
| 144 | `game-data/icloud-phase2/reminders.sqlite3` | 148 KB | import_log, reminders | ok |
| 145 | `game-data/intake/intake.sqlite3` | 20 KB | meta, pending_writes, validation_errors | ok |
| 146 | `game-data/logs/logs.sqlite3` | 12 KB | app_logs, audit_log | ok |
| 147 | `game-data/manuelops/manuelops-beta.sqlite3` | 84 KB | change_log, circle, idea_card, meta, reminder, song, source_file, sqlite_sequence, track | ok |
| 148 | `game-data/medicare-home-health/medicare_home_health.sqlite3` | 16 KB | meta, providers | ok |
| 149 | `game-data/memories/memories.sqlite3` | 20 KB | ai_requests, dreams, memories, sub_memories | ok |
| 150 | `game-data/mission-ops/mission_ops.sqlite3` | 16 KB | assignments, demo_requests, sqlite_sequence | ok |
| 151 | `game-data/organ-donation-end-of-life/organ_donation_end_of_life.sqlite3` | 24 KB | advance_documents, donor_registration, meta, resources | ok |
| 152 | `game-data/patient-guidance/patient_guidance.sqlite3` | 32 KB | daily_steps, guidance_notes, routines, wins_log | ok |
| 153 | `game-data/phi/phi.sqlite3` | 52 KB | audit_log, consents, encounters, focus_group_roster, meta, patients | ok |
| 154 | `game-data/photos/unified-photos.sqlite3` | 3.9 MB | duplicates, files, tags | ok |
| 155 | `game-data/private-books/books.sqlite3` | 12 KB | books, tags | ok |
| 156 | `game-data/requirements/requirements.sqlite3` | 32 KB | follow_ups, requirements, scenarios | ok |
| 157 | `game-data/spirit/holy-spirit.db` | 24 KB | beckonings, care_tiers, connections, heavenly_army, sqlite_sequence | ok |
| 158 | `game-data/spirit/spirit.db` | 24 KB | experiences, sls_sessions, spirit_photos, sqlite_sequence, visits | ok |
| 159 | `game-data/staging/*.db` | 0 KB | — (not a SQLite file) | n/a |
| 160 | `game-data/staging/photos-clean-2026-09-20/photos-clean-catalog.sqlite3` | 8 KB | files | ok |
| 161 | `game-data/staging/staging.sqlite3` | 36 KB | builds, meta, queue, staging_items, usage_ledger | ok |
| 162 | `game-data/submissions/submissions.sqlite3` | 24 KB | deletion_log, meta, submissions, uploads | ok |
| 163 | `game-data/time/time.sqlite3` | 8 KB | events | ok |
| 164 | `game-data/treasury/treasury.sqlite3` | 28 KB | accounts, design_laws, ledger, meta | ok |
| 165 | `game-data/tx_journal/tx_journal.sqlite3` | 16 KB | meta, tx | ok |
| 166 | `goals/dev-lifecycle-administration/files/alpha-single-entry/personal-memories.sqlite3` | 20 KB | memories | ok |
| 167 | `goals/dev-lifecycle-administration/files/apple-maintenance/apple-maintenance.sqlite3` | 24 KB | apple_ids, devices, maintenance_log, maintenance_tasks, services | ok |
| 168 | `goals/dev-lifecycle-administration/files/pdf-catalog/pdf-catalog.sqlite3` | 32 KB | pdfs, sources | ok |
| 169 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-01-deploy.sqlite3` | 16 KB | card, meta | ok |
| 170 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-02-sunrise.sqlite3` | 16 KB | card, meta | ok |
| 171 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-03-standup.sqlite3` | 16 KB | card, meta | ok |
| 172 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-04-sunset.sqlite3` | 16 KB | card, meta | ok |
| 173 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-05-seed-money.sqlite3` | 16 KB | card, meta | ok |
| 174 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-06-vm-tst-backup.sqlite3` | 16 KB | card, meta | ok |
| 175 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-07-github.sqlite3` | 16 KB | card, meta | ok |
| 176 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-08-sprint.sqlite3` | 16 KB | card, meta | ok |
| 177 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-09-jira.sqlite3` | 16 KB | card, meta | ok |
| 178 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-10-confluence.sqlite3` | 16 KB | card, meta | ok |
| 179 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-11-merge-conflict.sqlite3` | 16 KB | card, meta | ok |
| 180 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-12-google-drive.sqlite3` | 16 KB | card, meta | ok |
| 181 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-13-encryption.sqlite3` | 16 KB | card, meta | ok |
| 182 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-14-onedrive.sqlite3` | 16 KB | card, meta | ok |
| 183 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-15-icloud.sqlite3` | 16 KB | card, meta | ok |
| 184 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-16-vm-tst-mirrors.sqlite3` | 16 KB | card, meta | ok |
| 185 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-17-azure-east.sqlite3` | 16 KB | card, meta | ok |
| 186 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-18-standup.sqlite3` | 16 KB | card, meta | ok |
| 187 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-19-azure-west.sqlite3` | 16 KB | card, meta | ok |
| 188 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-20-azure-central.sqlite3` | 16 KB | card, meta | ok |
| 189 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-21-uptime.sqlite3` | 16 KB | card, meta | ok |
| 190 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-22-piano.sqlite3` | 16 KB | card, meta | ok |
| 191 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-23-sprint.sqlite3` | 16 KB | card, meta | ok |
| 192 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-24-gloria-2201.sqlite3` | 16 KB | card, meta | ok |
| 193 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-25-studio.sqlite3` | 16 KB | card, meta | ok |
| 194 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-26-vm-tst-integr.sqlite3` | 16 KB | card, meta | ok |
| 195 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-27-iphone.sqlite3` | 16 KB | card, meta | ok |
| 196 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-28-ipad.sqlite3` | 16 KB | card, meta | ok |
| 197 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-29-backups.sqlite3` | 16 KB | card, meta | ok |
| 198 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-30-mac.sqlite3` | 16 KB | card, meta | ok |
| 199 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-31-the-detour.sqlite3` | 16 KB | card, meta | ok |
| 200 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-32-pianomanuel-com.sqlite3` | 16 KB | card, meta | ok |
| 201 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-33-manuelops.sqlite3` | 16 KB | card, meta | ok |
| 202 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-34-standup.sqlite3` | 16 KB | card, meta | ok |
| 203 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-35-beta-1-02.sqlite3` | 16 KB | card, meta | ok |
| 204 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-36-vm-tst-site.sqlite3` | 16 KB | card, meta | ok |
| 205 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-37-sprint.sqlite3` | 16 KB | card, meta | ok |
| 206 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-38-the-vault.sqlite3` | 16 KB | card, meta | ok |
| 207 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-39-the-harvest.sqlite3` | 16 KB | card, meta | ok |
| 208 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-40-the-cloud.sqlite3` | 16 KB | card, meta | ok |
| 209 | `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/work-streams.sqlite3` | 12 KB | cards | ok |
| 210 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/drive.db` | 248 KB | entries, import_log | ok |
| 211 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/imessage.db` | 400 KB | import_log, messages, threads | ok |
| 212 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/mail.db` | 1.4 MB | emails, emails_fts, emails_fts_config, emails_fts_data, emails_fts_docsize, emails_fts_idx, import_log | ok |
| 213 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/notes.db` | 320 KB | import_log, notes, notes_fts, notes_fts_config, notes_fts_data, notes_fts_docsize, notes_fts_idx | ok |
| 214 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/photos.db` | 28 KB | import_log, photos | ok |
| 215 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/reminders.db` | 156 KB | import_log, reminders, reminders_fts, reminders_fts_config, reminders_fts_data, reminders_fts_docsize, reminders_fts_idx | ok |
| 216 | `health/hospital-records-backup-2026-09-18.sqlite3` | 32 KB | conditions, health_timeline, medications, metrics_summary, visits | ok |
| 217 | `health/hospital-records.sqlite3` | 36 KB | conditions, health_timeline, medications, metrics_summary, records_requests, visits | ok |
| 218 | `import-pipeline/conversations.sqlite3` | 640 KB | conversations, messages, sources | ok |
| 219 | `mac-home-mirror/daily_tasks.sqlite` | 56 KB | bills, email_log, events, tasks | ok |
| 220 | `music-library/sheet_music.sqlite3` | 28 KB | import_runs, scores, sqlite_sequence | ok |
| 221 | `music-workflows/music-workflows.sqlite3` | 20 KB | templates, workflow_runs, workflows, works | ok |
| 222 | `nimitz-fury-naming/MEMORY-USS-NIMITZ-FURY.db` | 8.2 MB | _imported_mids, conversations, messages, sqlite_sequence | ok |
| 223 | `nimitz-fury-naming/crew.db` | 24 KB | crew, stories | ok |
| 224 | `nimitz-fury-naming/cross-comms.db` | 56 KB | ai_endpoints, briefings, crew, responses, sqlite_sequence, trials | ok |
| 225 | `pianomanuel-hub/calendar/calendar.sqlite3` | 100 KB | events, sync_state | ok |
| 226 | `pianomanuel-hub/catalog/catalog.sqlite3` | 28 KB | meta, source_tables, sources | ok |
| 227 | `pianomanuel-hub/contacts/contacts.sqlite3` | 1.1 MB | contact_emails, contact_phones, contacts, sqlite_sequence, sync_state | ok |
| 228 | `pianomanuel-hub/inbox/inbox.sqlite3` | 316 KB | messages, sync_state | ok |
| 229 | `pianomanuel-hub/photos/photos.sqlite3` | 48 KB | albums, assets, sqlite_sequence, sync_runs, sync_state | ok |
| 230 | `private-dev/KEYS-USS-NIMITZ-FURY-class.db` | 360 KB | comments | ok |
| 231 | `private-dev/federal-agency-research.db` | 36 KB | agencies, processes, regulations, sources | ok |
| 232 | `quotes-book/quotes.sqlite3` | 16 KB | quotes | ok |
| 233 | `scripts-knowledge/learnings.sqlite3` | 24 KB | learnings, meta | ok |
| 234 | `scripts-knowledge/scripts.sqlite3` | 44 KB | meta, scripts | ok |
| 235 | `scripts-knowledge/test_suite.sqlite3` | 16 KB | meta, tests | ok |
| 236 | `security/office/mac-bundle/security-office-backup/phi_secured.db` | 16 KB | access_log, patients | ok |
| 237 | `security/office/mac-bundle/security-office-backup/security_logs.db` | 20 KB | access_events, backup_events, incident_notes, permission_changes | ok |
| 238 | `security/office/phi_secured.db` | 16 KB | access_log, patients | ok |
| 239 | `security/office/security_logs.db` | 20 KB | access_events, backup_events, incident_notes, permission_changes | ok |
| 240 | `ship-build/crew.sqlite3` | 0 KB | — (not a SQLite file) | n/a |
| 241 | `ship-world/secret-room/secret-room.sqlite3` | 24 KB | attachments, documents, emails | ok |
| 242 | `site-database/site.db` | 20 KB | memories, music_works, site_pages | ok |
| 243 | `social-two-way/db-per-platform/facebook.sqlite3` | 756 KB | accounts, capabilities, follow_targets, platforms, posts, profiles, social_graph, sync_runs | ok |
| 244 | `social-two-way/db-per-platform/instagram.sqlite3` | 292 KB | accounts, capabilities, follow_targets, platforms, posts, profiles, social_graph, sync_runs | ok |
| 245 | `social-two-way/db-per-platform/soundcloud.sqlite3` | 60 KB | accounts, capabilities, follow_targets, platforms, posts, profiles, social_graph, sync_runs | ok |
| 246 | `social-two-way/db-per-platform/threads.sqlite3` | 388 KB | accounts, capabilities, follow_targets, platforms, posts, profiles, social_graph, sync_runs | ok |
| 247 | `social-two-way/db-per-platform/tiktok.sqlite3` | 60 KB | accounts, capabilities, follow_targets, platforms, posts, profiles, social_graph, sync_runs | ok |
| 248 | `social-two-way/outreach-staging.sqlite3` | 28 KB | candidates, exclusions, send_log, stage_gates | ok |
| 249 | `social-two-way/social_master.sqlite3` | 1.3 MB | accounts, capabilities, follow_targets, platforms, posts, profiles, social_graph, sync_runs | ok |
| 250 | `sprint-cycle/sprint-dev.sqlite3` | 84 KB | change_log, circle, idea_card, meta, reminder, song, source_file, sqlite_sequence, track | ok |
| 251 | `sprint-cycle/sprint-test.sqlite3` | 84 KB | change_log, circle, idea_card, meta, reminder, song, source_file, sqlite_sequence, track | ok |
| 252 | `standup/standup.sqlite3` | 36 KB | bits, rehearsal_log | ok |
| 253 | `swift/swift-6.2.3-RELEASE-ubuntu24.04/usr/share/swift/diagnostics/en.db` | 377 KB | — (not a SQLite file) | n/a |
| 254 | `templates/templates.sqlite3` | 8 KB | templates | ok |
| 255 | `ts-spaces/amble/.harness/probe-ui/databases/94494513-29fd-4082-b769-9c80269b2009/app.db` | 44 KB | __drizzle_migrations, memories, release_state, source_snapshots, sqa_notes, sqlite_sequence | ok |
| 256 | `ts-spaces/amble/app.db` | 48 KB | __drizzle_migrations, memories, release_state, source_snapshots, sqa_notes, sqlite_sequence | ok |
| 257 | `ts-spaces/dashboard/.harness/probe-ui/databases/0ead570c-35eb-412c-a15b-6d7f5a850fab/app.db` | 20 KB | __drizzle_migrations, dashboard_snapshot | ok |
| 258 | `ts-spaces/dashboard/.harness/probe-ui/databases/c55db1b2-b27a-41a1-ba8c-f0fad31734ad/app.db` | 16 KB | __drizzle_migrations, dashboard_snapshot | ok |
| 259 | `ts-spaces/dashboard/app.db` | 152 KB | __drizzle_migrations, dashboard_snapshot, database_catalog, option_decision, search_maintenance, sqlite_sequence, tts_catalog | ok |
| 260 | `ts-spaces/private-web-app/app.db` | 152 KB | __drizzle_migrations, audit_events, auth_pathways, backup_snapshots, bugs, document_packages, package_bundle_items, package_bundles, phon… | ok |
| 261 | `ts-spaces/private-web-app/blobs/index.sqlite` | 12 KB | blobs | ok |
| 262 | `ts-spaces/ship-s-world/.harness/probe-ui/databases/b63baf57-6b0c-4e18-b7b4-058ea33d1796/app.db` | 40 KB | __drizzle_migrations, crew_profiles, entries, ship_logs, sqlite_sequence | ok |
| 263 | `ts-spaces/ship-s-world/app.db` | 40 KB | __drizzle_migrations, crew_profiles, entries, ship_logs, sqlite_sequence | ok |
| 264 | `ts-spaces/web-archive/.harness/probe-ui/databases/17ee8845-7006-4248-8c17-dbd655c5505d/app.db` | 26.5 MB | __drizzle_migrations, app_catalog, archive_items, binary_metadata, collection_memberships, collections, file_assets, ingestion_batches, i… | ok |
| 265 | `ts-spaces/web-archive/.space-build/data-workspaces/7bbee2c9-3ce5-4b7c-a772-5ca79befd6ec/app.db` | 26.5 MB | __drizzle_migrations, app_catalog, archive_items, binary_metadata, collection_memberships, collections, file_assets, ingestion_batches, i… | ok |
| 266 | `ts-spaces/web-archive/app.db` | 39.6 MB | __drizzle_migrations, app_catalog, archive_items, binary_metadata, collection_memberships, collections, file_assets, ingestion_batches, i… | ok |
| 267 | `user/files/ManuelOps_BETA_2026-09-19.bak.sqlite` | 84 KB | change_log, circle, idea_card, meta, reminder, song, source_file, sqlite_sequence, track | ok |
| 268 | `user/files/ManuelOps_BETA_seeded_2026-10-19.sqlite` | 108 KB | change_log, circle, idea_card, meta, reminder, song, source_file, sqlite_sequence, track, tts_file, tts_mantra, tts_script | ok |

## Appendix B — SQL script files (134, 6.8 MB total)

| # | Path (relative to ~/workspace) | Size |
|---|---|---|
| 1 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/drive.sql` | 150 KB |
| 2 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/imessage.sql` | 368 KB |
| 3 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/mail.sql` | 1.3 MB |
| 4 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/notes.sql` | 195 KB |
| 5 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/photos.sql` | 11 KB |
| 6 | `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/reminders.sql` | 109 KB |
| 7 | `.jarvis/mac-archive-pull/Documents/GitHub/SQL/schema/ManuelOps_Seed.sql` | 19 KB |
| 8 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/000_schema.sql` | 2 KB |
| 9 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/001_circles.sql` | 1 KB |
| 10 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/010_mssql.sql` | 4 KB |
| 11 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/011_meta.mssql.sql` | 1 KB |
| 12 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/011_meta.sql` | 1 KB |
| 13 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/012_meta_sync.sql` | 1 KB |
| 14 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/013_fts_search.sql` | 2 KB |
| 15 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/014_mssql_load.sql` | 3 KB |
| 16 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/015_dns.sql` | 1 KB |
| 17 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/016_fts_sync.sql` | 7 KB |
| 18 | `.jarvis/mac-archive-pull/Documents/GitHub/Starship-Poenix-Ascent/schema/ManuelOps_Seed.sql` | 19 KB |
| 19 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/000_schema.sql` | 2 KB |
| 20 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/001_circles.sql` | 1 KB |
| 21 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/010_mssql.sql` | 4 KB |
| 22 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/011_meta.mssql.sql` | 1 KB |
| 23 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/011_meta.sql` | 1 KB |
| 24 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/012_meta_sync.sql` | 1 KB |
| 25 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/013_fts_search.sql` | 2 KB |
| 26 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/014_mssql_load.sql` | 3 KB |
| 27 | `.jarvis/mac-archive-pull/Documents/GitHub/piano-man/schema/015_dns.sql` | 1 KB |
| 28 | `.jarvis/mac-archive-pull/Documents/GitHub/sand-arch-ocean-garden/migrations/auth/0001_auth.sql` | 3 KB |
| 29 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/000_schema.sql` | 2 KB |
| 30 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/001_circles.sql` | 1 KB |
| 31 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/010_mssql.sql` | 4 KB |
| 32 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/011_meta.mssql.sql` | 1 KB |
| 33 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/011_meta.sql` | 1 KB |
| 34 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/012_meta_sync.sql` | 1 KB |
| 35 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/013_fts_search.sql` | 2 KB |
| 36 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/014_mssql_load.sql` | 3 KB |
| 37 | `.jarvis/mac-archive-pull/Documents/GitHub/star-ship/schema/015_dns.sql` | 1 KB |
| 38 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/000_schema.sql` | 2 KB |
| 39 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/001_circles.sql` | 1 KB |
| 40 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/010_mssql.sql` | 4 KB |
| 41 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/011_meta.mssql.sql` | 1 KB |
| 42 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/011_meta.sql` | 1 KB |
| 43 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/012_meta_sync.sql` | 1 KB |
| 44 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/013_fts_search.sql` | 2 KB |
| 45 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/014_mssql_load.sql` | 3 KB |
| 46 | `.jarvis/mac-archive-pull/Documents/GitHub/starship-agent/schema/015_dns.sql` | 1 KB |
| 47 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/sql/drive.sql` | 150 KB |
| 48 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/sql/imessage.sql` | 368 KB |
| 49 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/sql/mail.sql` | 1.3 MB |
| 50 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/sql/notes.sql` | 195 KB |
| 51 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/sql/photos.sql` | 11 KB |
| 52 | `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/sql/reminders.sql` | 109 KB |
| 53 | `backups/mssql/schema.sql` | 1 KB |
| 54 | `consolidation/stage/Starship-Poenix-Ascent/_archive/2026-10-09/schema/ManuelOps_Seed.sql` | 19 KB |
| 55 | `consolidation/stage/Starship-Poenix-Ascent/schema/000_schema.sql` | 2 KB |
| 56 | `consolidation/stage/Starship-Poenix-Ascent/schema/001_circles.sql` | 1 KB |
| 57 | `consolidation/stage/Starship-Poenix-Ascent/schema/011_meta.sql` | 1 KB |
| 58 | `consolidation/stage/Starship-Poenix-Ascent/schema/012_meta_sync.sql` | 1 KB |
| 59 | `consolidation/stage/Starship-Poenix-Ascent/schema/013_fts_search.sql` | 2 KB |
| 60 | `consolidation/stage/Starship-Poenix-Ascent/schema/015_dns.sql` | 1 KB |
| 61 | `consolidation/stage/Starship-Poenix-Ascent/schema/016_fts_sync.sql` | 7 KB |
| 62 | `consolidation/stage/Starship-Poenix-Ascent/schema/mssql/010_mssql.sql` | 4 KB |
| 63 | `consolidation/stage/Starship-Poenix-Ascent/schema/mssql/011_meta.mssql.sql` | 1 KB |
| 64 | `consolidation/stage/Starship-Poenix-Ascent/schema/mssql/014_mssql_load.sql` | 3 KB |
| 65 | `consolidation/stage/starship-agent/schema/000_schema.sql` | 2 KB |
| 66 | `consolidation/stage/starship-agent/schema/001_circles.sql` | 1 KB |
| 67 | `consolidation/stage/starship-agent/schema/010_mssql.sql` | 4 KB |
| 68 | `consolidation/stage/starship-agent/schema/011_meta.mssql.sql` | 1 KB |
| 69 | `consolidation/stage/starship-agent/schema/011_meta.sql` | 1 KB |
| 70 | `consolidation/stage/starship-agent/schema/012_meta_sync.sql` | 1 KB |
| 71 | `consolidation/stage/starship-agent/schema/013_fts_search.sql` | 2 KB |
| 72 | `consolidation/stage/starship-agent/schema/014_mssql_load.sql` | 3 KB |
| 73 | `consolidation/stage/starship-agent/schema/015_dns.sql` | 1 KB |
| 74 | `game-data/alias/schema.sql` | 1 KB |
| 75 | `game-data/audit/schema.sql` | 1 KB |
| 76 | `game-data/care-circle/schema.sql` | 1 KB |
| 77 | `game-data/caretaker/schema.sql` | 2 KB |
| 78 | `game-data/check-ins/schema.sql` | 1 KB |
| 79 | `game-data/church-spiritual-awareness/schema.sql` | 1 KB |
| 80 | `game-data/comps/schema.sql` | 1 KB |
| 81 | `game-data/docs/schema.sql` | 1 KB |
| 82 | `game-data/emergency-responders/schema.sql` | 1 KB |
| 83 | `game-data/employees/schema.sql` | 1 KB |
| 84 | `game-data/file_transfers/schema.sql` | 1 KB |
| 85 | `game-data/finances/schema.sql` | 1 KB |
| 86 | `game-data/financial-check/schema.sql` | 1 KB |
| 87 | `game-data/fund/schema.sql` | 1 KB |
| 88 | `game-data/hipaa-compliance/schema.sql` | 4 KB |
| 89 | `game-data/home-safety/schema.sql` | 1 KB |
| 90 | `game-data/intake/schema.sql` | 1 KB |
| 91 | `game-data/manuelops/DUMP_BETA_2026-09-19.sql` | 6 KB |
| 92 | `game-data/manuelops/ManuelOps_MSSQL_AI.sql` | 24 KB |
| 93 | `game-data/medicare-home-health/schema.sql` | 1 KB |
| 94 | `game-data/organ-donation-end-of-life/schema.sql` | 1 KB |
| 95 | `game-data/phi/schema.sql` | 3 KB |
| 96 | `game-data/photos/schema.sql` | 1 KB |
| 97 | `game-data/staging/schema.sql` | 3 KB |
| 98 | `game-data/submissions/schema.sql` | 2 KB |
| 99 | `game-data/treasury/schema.sql` | 2 KB |
| 100 | `game-data/tx_journal/schema.sql` | 1 KB |
| 101 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/drive.sql` | 150 KB |
| 102 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/imessage.sql` | 368 KB |
| 103 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/mail.sql` | 1.3 MB |
| 104 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/notes.sql` | 195 KB |
| 105 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/photos.sql` | 11 KB |
| 106 | `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/reminders.sql` | 109 KB |
| 107 | `icloud-phase2/build/mac-mirror/notes.sql` | 131 KB |
| 108 | `music-library/schema.sql` | 2 KB |
| 109 | `pianomanuel-hub/calendar/schema.sql` | 2 KB |
| 110 | `pianomanuel-hub/catalog/schema.sql` | 1 KB |
| 111 | `pianomanuel-hub/contacts/schema.sql` | 2 KB |
| 112 | `pianomanuel-hub/inbox/schema.sql` | 1 KB |
| 113 | `pianomanuel-hub/photos/schema.sql` | 3 KB |
| 114 | `ts-spaces/amble/drizzle/0001_initial.sql` | 0 KB |
| 115 | `ts-spaces/amble/drizzle/0002_create_amble_road.sql` | 3 KB |
| 116 | `ts-spaces/amble/drizzle/0003_remove_fabricated_self_memories.sql` | 1 KB |
| 117 | `ts-spaces/dashboard/drizzle/0001_initial.sql` | 0 KB |
| 118 | `ts-spaces/dashboard/drizzle/0002_replace_entries_with_dashboard_snapshot.sql` | 0 KB |
| 119 | `ts-spaces/dashboard/drizzle/0003_add_option_decision_log.sql` | 0 KB |
| 120 | `ts-spaces/dashboard/drizzle/0004_add_database_inventory.sql` | 0 KB |
| 121 | `ts-spaces/dashboard/drizzle/0005_add_search_index_maintenance.sql` | 0 KB |
| 122 | `ts-spaces/dashboard/drizzle/0006_add_refreshed_tts_catalog.sql` | 0 KB |
| 123 | `ts-spaces/private-web-app/drizzle/0001_initial.sql` | 0 KB |
| 124 | `ts-spaces/private-web-app/drizzle/0002_create_private_admin_control_center.sql` | 2 KB |
| 125 | `ts-spaces/private-web-app/drizzle/0003_add_security_logs_and_bugs.sql` | 1 KB |
| 126 | `ts-spaces/private-web-app/drizzle/0004_add_package_vault.sql` | 3 KB |
| 127 | `ts-spaces/private-web-app/drizzle/0005_add_phone_login_settings.sql` | 0 KB |
| 128 | `ts-spaces/ship-s-world/drizzle/0001_initial.sql` | 0 KB |
| 129 | `ts-spaces/ship-s-world/drizzle/0002_create_crew_and_ship_logs.sql` | 1 KB |
| 130 | `ts-spaces/web-archive/drizzle/0001_initial.sql` | 0 KB |
| 131 | `ts-spaces/web-archive/drizzle/0002_create_archive_catalog_and_content_index.sql` | 1 KB |
| 132 | `ts-spaces/web-archive/drizzle/0003_normalized_archive_ingestion_ledger.sql` | 13 KB |
| 133 | `user/files/DUMP_BETA_2026-09-19.sql` | 6 KB |
| 134 | `user/files/ManuelOps_MSSQL_AI.sql` | 24 KB |

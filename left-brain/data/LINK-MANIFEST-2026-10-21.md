# LINK MANIFEST — Web-database loads — 2026-10-21

Approved by Robert ("Ok", Oct 21, 11:48 AM EDT) against `IMPORT-MENU-2026-10-21.md`.
Target: `~/workspace/data/ship-data.db` · Gate-1 backup (pre-load, verified):
`ship-data-backup-2026-10-21-20261021-154733.db`, sha256
`ebaf0ee292f3f69a2106cb8fd07783a324dab6133093f4de78d7bd61b48144f4`.
Post-load sha256 (after Items 2+5): `d1701ca39aecc67537b63795679e2135727b1c3e24f48b4cc6de59f522818797`.
Post-Item-1 sha256: `f1a0fde5b0e50d727cf0718624778441b8d4f3775e2e95e0198a6a6355c0fd7b` (see Item 1 section).

## Item 2 — Stories load (DONE)

- Source: `~/workspace/stories-board/all-stories-v2.json` → new table `stories` (+5 indexes).
- Rows: 0 → **1,192** (1,153 Jira + 39 Captain's-calls drafts), single transaction.
- Key handling as implemented: primary `key` = **USS-nnn** (live Jira prefix);
  original key in `former_key` (PMC-nnn); numeric parts verified equal on all 1,153 Jira
  rows; zero PMC-prefixed primary keys remain. `parent_key`/`epic_key` converted to USS
  form to match; each row's full original record is preserved verbatim in `raw_json`
  (load is fully reversible; rollback = Gate-1 backup).
- Drafts: source `key` was null for all 39 → synthetic keys `DRAFT-01`…`DRAFT-39`
  (source order), `is_draft=1`, status preserved as `DRAFT — not in Jira`, hierarchy
  epic text in `draft_epic`. Draft types: 34 Story (draft control panel) + 5 Epic (draft).
- Mission-500: `mission500=1` on exactly **500** rows (source `m500` objects in `m500_json`).
- Known gaps ride as-is: PMC-1001…1158 null Parent/Comment/Sprint exports stay null
  (USS-1001…1158 rows); nothing fabricated.
- Checks: `integrity_check` ok · `foreign_key_check` 0 violations · all 15 pre-existing
  tables row-identical before/after.
- Spot checks: USS-658 (former PMC-658, mission500=1, "[M500] Command & Bridge…");
  DRAFT-02 (draft-flagged, Epic A panel story); Epic USS-7 with 9 children via both
  `epic_key` and `parent_key` (USS-8/9/10 verified). Type distribution matches source
  exactly: Story 727 · Task 322 · Epic 58 · Subtask 29 · Bug 16 · Feature 1 · drafts 39.
- Note: first load attempt rolled back cleanly on a placeholder-count error in the
  loader (35 columns vs 36 placeholders) and the DB was restored from the Gate-1 backup
  (hash-verified) before the corrected run. No partial state at any point.

## Item 5 — Import-edition registry rows (DONE)

`imports` 5 → **8**, single transaction, metadata only (no content loaded):
- id 6 — Microsoft 365 (Outlook mail, calendar, contacts) · 845 · COMPLETE · 2026-10-20
  (845 = records retrieved per its MANIFEST: 290 mail + 538 contacts + 17 calendar events;
  contacts registered by count/reference only — no contact content in ship-data)
- id 7 — OneDrive (Mac synced-folder pull) · 13 · COMPLETE · 2026-10-20
- id 8 — iCloud Drive (web inventory) · 45 · INVENTORIED — read-only · 2026-10-20
Checks after: integrity ok · 0 FK violations · stories still 1,192.

## Item 1 — Registry reconcile (DONE — loaded after cleanup completed)

- Pre-load backup (current, post-stories-load): `ship-data-backup-2026-10-21-20261021-1558-registry.db`,
  sha256 `d1701ca39aecc67537b63795679e2135727b1c3e24f48b4cc6de59f522818797` (= live hash at backup
  time; integrity ok on the copy). Post-Item-1 sha256: `f1a0fde5b0e50d727cf0718624778441b8d4f3775e2e95e0198a6a6355c0fd7b`.
- Fresh inventory (Oct 21, post-cleanup tree): **264 real SQLite files, 264/264 integrity ok**,
  951,296,000 bytes; 3 non-SQLite extension files (same 3 as Oct 20). Vs. the menu's ~265:
  exactly one file vanished — `backups/private-books-backup-b/private-books/books.sqlite3`,
  retired by the Oct 21 cleanup (its backup-a twin survives); zero new real SQLite files.
  (The two ship-data backup artifacts in `data/` were excluded from the inventory as
  registry artifacts of these loads.)
- Load (single transaction): `databases` 11 → **267** — 256 inserted + 11 existing updated
  in place. Of the 267: 264 are live real-SQLite rows; id 2 `STARSHIP-DATABASE_MASTER.db`
  marked **VANISHED** (not found in tree; row retained, never silently dropped); ids 9/11
  (`.sql` scripts) flagged non-SQLite, retained. Row detail = path · size · table list ·
  integrity per Appendix A format (`name` = basename; duplicate basenames disambiguated
  by path in `detail`).
- `imports` 8 → **9**: id 9 — Registry reconcile (fresh inventory 2026-10-21), file_count
  264, COMPLETE, 2026-10-21.
- Flags honored: both `all_databases.sqlite` copies (ids 107, 119) registered as inventory
  rows flagged "undocumented 493-table aggregate — read-only reference only, provenance
  pending"; `KEYS-USS-NIMITZ-FURY-class.db` metadata-only (PRIVATE note); the Oct 21 corrupt
  full-mirror archive is not a database and does not register (cleanup record stands).
- Checks after: `integrity_check` ok · `foreign_key_check` 0 violations · `stories` still
  1,192. Spot checks: ship-data.db's own row (id 118), cross-comms.db (id 4),
  manuelops-beta.sqlite3 (id 157), ts-spaces/web-archive/app.db (id 265),
  icloud-phase2 pre-refresh backup drive.sqlite3 (id 150).
- **Items 3–4 (pathways layer, cross-comms minting)** — Copilot's build, not Eve's;
  waiting on `pathways-2026-10-20-v1.sqlite` (does not exist yet).

## Excluded (standing rules, honored)

Contacts content · key material/encrypted stores · the undocumented 493-table
aggregate · concurrent jobs' areas (contacts-dedupe, backups/mirror archives) untouched.

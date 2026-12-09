# Level 2 Macro View (God-view) — design + build record

Date: 2026-12-08. Built into: `combined/combined-2026-12-08-linked.db`.

## What it is
A second-level, higher macro view over the linked catalog — the Level 2 God-view.
It is a **view/derivation, not a separate copy**: it reads the catalog, link, story,
file, and site tables that the sync keeps current, so the macro view updates as the
sync runs. Nothing is duplicated; nothing goes stale on its own.

## What it shows
- `v_macro_overview` — one row: counts of databases, tables, cross-tags, locations,
  user stories, markdown/PDF/document/music/video files, sites; total file bytes;
  unique content bytes (deduped text); last sync time.
- `v_macro_databases` — one row per managed database: size, table/row counts,
  status, last verified, last integrity result, days since verified. Biggest first.
- `v_macro_files` — one row per file type (markdown/pdf/document/music/video):
  file count, total bytes, unique files (by sha256), unique text bytes.
- `v_macro_entities` — one row per entity kind (Story/Room/Track/...): entity count,
  location count, multi-location count.
- `v_macro_health` — open issues only: databases whose integrity is not ok,
  files not Imported, failed extractions.

## How it refreshes
- The five views are live SQLite views: they recompute from the base tables on every
  read, so any sync run that changes the base tables changes the macro view at once.
- `dbmgmt_macro_snapshot` is the append-only history: the sync script inserts one row
  per run (after the run finishes) with the overview numbers and the DB size, so the
  macro view can be charted over time. The build inserted the first snapshot row.
- The sync script (`sync-linked-db.py`) refreshes the base tables (catalog, links,
  small copied tables, file imports) and then appends the snapshot row; the views
  need no separate refresh step.

## Snapshot at build
- {'db_count': 185, 'table_count': 2653, 'cross_tag_count': 3062, 'location_count': 3788, 'story_count': 1200, 'md_count': 9462, 'pdf_count': 1025, 'doc_count': 1444, 'music_count': 3717, 'video_count': 282, 'site_count': 48, 'total_file_bytes': 42579264100, 'unique_content_bytes': 322632976}
- last_sync_utc at build: None
- db_size_bytes at build: 124444672

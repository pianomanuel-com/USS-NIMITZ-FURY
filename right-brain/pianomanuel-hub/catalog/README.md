# catalog/ — the hub index

`catalog.sqlite3` is the machine-readable index of the whole hub: which source
databases exist, how many rows each holds, when each last synced, and whether
each is healthy. It is GENERATED — never hand-edit it.

## Files

- `schema.sql` — DDL for the index (mirrors `build_catalog.py`).
- `build_catalog.py` — standalone generator. Run after the per-source DB
  workers finish:
  ```
  python3 build_catalog.py
  ```
  Re-runs are safe (idempotent; writes to a temp file, then atomically
  replaces `catalog.sqlite3`). Missing or unreadable source DBs are recorded
  as `health='missing'`/`'error'` — the run never crashes on a gap.
- `catalog.sqlite3` — the index itself.

## Tables

- `meta(key, value)` — build metadata: `built_utc`, `builder_version`,
  `hub_root`.
- `sources(...)` — one row per source slug: display name, db path, table and
  row counts, `last_sync_utc` / `watermark` / `builder_version` copied from
  the source's `sync_state`, `schema_hash`, `health`, `checked_utc`, `notes`.
- `source_tables(source_name, table_name, row_count)` — per-table row counts.

Health values: `ok` · `degraded` · `missing` · `error`.

The catalog is the integration point for the future web layer and for the
Amble timeline app: both should read hub data through this index (read-only)
rather than guessing paths.

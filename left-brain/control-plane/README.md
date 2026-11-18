# Control Plane

One database to rule the databases: a registry of every sqlite database in
the workspace.

## Contents

- `control.sqlite3` — the registry. Tables:
  - `databases(id, path, purpose, tables_json, row_counts_json, integrity, checked_at)`
    — one row per database found under `~/workspace`, with its table list,
    per-table row counts, `PRAGMA integrity_check` result, and the time it
    was inspected.
  - `meta(key, value)` — copyright, author, and build timestamp.
- `build_control_db.py` — repeatable builder. Re-run it any time; it
  rediscovers every `*.sqlite3` under `~/workspace` (read-only), rebuilds
  `control.sqlite3` from scratch, and reports any integrity failures.
- `secure-entry.html` — "single point of secure entry": a static start page
  of clearly-labeled Microsoft/Azure sign-in and portal bookmarks. Navigation
  only — it performs no sign-ins and stores no credentials.

## Current inventory (2026-09-18)

49 databases, all integrity `ok`:

| Group | Count | What |
|---|---|---|
| Social master | 1 | `social-two-way/social_master.sqlite3` — platforms, accounts, social graph, follow targets |
| Per-platform slices | 5 | `social-two-way/db-per-platform/` — instagram, facebook, threads, soundcloud, tiktok |
| Monopoly card DBs | 40 | `.../monopoly-level-2/databases/card-*.sqlite3` — one per board square, all dimensions horizontal |
| Personal memories | 1 | Private memory archive |
| Apple maintenance | 1 | Devices, Apple IDs, services, tasks |
| PDF catalog | 1 | PDF documents and sources |

Encrypted backups (`*.enc`) are intentionally excluded — they are not live
databases. Re-run `build_control_db.py` after adding databases.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

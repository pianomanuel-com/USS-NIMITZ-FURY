# pianomanuel-hub — layout & conventions (finalized 2026-09-18)

The hub is a local, private data backbone for pianomanuel.com. One directory per
source, one SQLite database per source, one shared catalog index, and one
domain-ops folder. Nothing here is web-servable on its own; the hub is the data
layer a web front door will read from later.

```
~/workspace/pianomanuel-hub/
├── HUB.md                  # this file: layout + naming + contracts
├── photos/                 # worker-owned
│   ├── schema.sql
│   ├── photos.sqlite3
│   ├── README.md
│   └── sync_photos.py
├── calendar/               # worker-owned  (schema.sql, calendar.sqlite3, README.md, sync_calendar.py)
├── notes/                  # worker-owned
├── inbox/                  # worker-owned
├── contacts/               # worker-owned
├── shortcuts/              # worker-owned
├── catalog/                # hub-owned (this design track)
│   ├── schema.sql          # catalog.sqlite3 DDL (mirrors build_catalog.py)
│   ├── catalog.sqlite3     # the index; (re)built by build_catalog.py
│   ├── build_catalog.py    # standalone generator; idempotent; tolerates missing DBs
│   └── README.md
└── domain/                 # hub-owned (this design track)
    └── requirements.md     # registrar/DNS/hosting/TLS/safety investigation
```

## Naming conventions (hub-wide)

- Source slugs: lowercase singular — `photos`, `calendar`, `notes`, `inbox`,
  `contacts`, `shortcuts`.
- Per-source directory: exactly the slug (`photos/`).
- Files inside each source dir: `schema.sql`, `<slug>.sqlite3`, `README.md`,
  `sync_<slug>.py` (e.g. `sync_calendar.py`).
- SQL: `snake_case` table and column names. Timestamps are UTC ISO-8601 with
  `Z` (`2026-09-18T19:30:00Z`); timestamp columns are named `*_utc`.
- Every source table SHOULD have a stable natural id column (`source_id TEXT`)
  so syncs are idempotent.

## sync_state contract (required in every source DB)

`sync_state(key TEXT PRIMARY KEY, value TEXT)` with at minimum:

| key             | value                                              |
|-----------------|----------------------------------------------------|
| `last_sync_utc` | ISO-8601 Z timestamp of last successful sync      |
| `watermark`     | opaque resume token (may be empty on first sync)   |
| `builder_version` | e.g. `sync_photos/1.0.0`                         |

## Sync script contract

- Idempotent: safe to re-run; use `INSERT OR REPLACE` / natural keys, never
  blind `INSERT`.
- After writing: `PRAGMA integrity_check` (or `quick_check`); record outcome.
- Update `sync_state` only after a fully successful pass.
- Never write credentials, tokens, or secrets into the DB or files.

## Catalog contract

- `catalog/catalog.sqlite3` is GENERATED — never hand-edit. Rebuild with
  `python3 catalog/build_catalog.py`. It must tolerate missing/unreadable
  source DBs (marks `health='missing'`/`'error'`, never crashes).
- Health values: `ok` · `degraded` · `missing` · `error`.
- The catalog is the integration point for the future web layer and for the
  separate Amble timeline app (read-only).

## Privacy posture (standing)

This whole tree is private by default. No file under this hub is ever copied to
a static host, committed to a public repo, or exposed without an auth gate
until the safety review in `domain/requirements.md` is satisfied. End-to-end
encryption rules still apply to any export leaving the VM.

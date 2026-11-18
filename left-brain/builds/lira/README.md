# Lira — timestamped, versioned, verified builds

Lira is Robert's build system, ordered 2026-09-20: *"a daily and hourly
time stamped lira generated build major minor as links are checked in a vm."*

**Provisional-name note:** "Lira" is the name Robert gave the build system.
"Checked" is interpreted here as **verified in this VM sandbox** — every
build runs a real verification pass locally before it is recorded.
Nothing is claimed as verified unless the pass actually ran.

## Versioning — major.minor

- `VERSION` holds the current version (started at `1.0`).
- Every run of `build.sh` **auto-bumps MINOR**: `1.0` → `1.1` → `1.2` …
- **Major bumps are manual** — they mark a deliberate milestone, not a
  passing hour. To bump major: edit `VERSION` (e.g. `1.14` → `2.0`) and
  the next run continues from there (`2.1`, `2.2` …).
- Each build is stamped twice: UTC (`2026-09-20T19:58:00Z`) and
  America/New_York (`2026-09-20T15:58:00-0400`).

## Scopes and schedules

| Scope  | Schedule | Cron job           | Verification |
|--------|----------|--------------------|--------------|
| daily  | daily ~6:05 AM America/New_York | `lira-daily-build` | **Full**: `PRAGMA integrity_check` across all trunk SQLite DBs in `~/workspace/game-data/` |
| hourly | top of each hour (interval 1h) | `lira-hourly-build` | **Light**: timestamp + quick manifest of build inputs (DB count, log count) |
| manual | on demand | — | Same as daily; used for ad-hoc proof runs |

Each build records one row in the staging DB's `builds` table
(`~/workspace/game-data/staging/staging.sqlite3`):
`id, built_at_utc, version, scope (daily|hourly|manual), verify_result (PASS|FAIL), log_path`.

## Logs

- Timestamped logs live in `~/workspace/builds/lira/logs/`:
  `lira-<version>-<scope>-<UTC-stamp>.log`.
- The last **72** logs are kept; older ones are pruned automatically.

## Files

- `build.sh` — the build script. Usage: `build.sh [daily|hourly|manual]`
  (default `manual`).
- `VERSION` — current version, `major.minor`.
- `README.md` — this file.
- `logs/` — timestamped build logs.

## Boundaries

- Local VM only. Builds verify what is on this machine; they do not push,
  publish, or commit anything to GitHub, Jira, or any cloud.
- Databases never leave the workspace in build output; the `builds` table
  stores paths and PASS/FAIL only.

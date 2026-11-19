# Emergency Responders DB

Trunk database of local emergency dispatch responders for the break-glass
emergency UI. Lives at `~/workspace/game-data/emergency-responders/`.

## Contents
- `schema.sql` — tables: `responders`, `meta`
- `build_emergency.py` — idempotent builder (wipes and rebuilds `responders`)
- `emergency_responders.sqlite3` — the database

## Verification rule
Every number verified against a public directory on 2026-09-18 (sources in the
`source` column). **Never invent responder numbers.** Re-verify before live
dispatch use.

## Roadmap
- Yellow-button chat system ("I need to speak to someone now") — new database + chat build, future.
- Contacts maintenance: auto read / sort / reclaim space.

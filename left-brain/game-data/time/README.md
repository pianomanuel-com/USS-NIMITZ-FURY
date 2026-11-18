# time — the beta's canonical time spine

`time.sqlite3` (file perms 600).

## Schema

`events(id INTEGER PRIMARY KEY, ts TEXT ISO/date, label TEXT, detail TEXT, source TEXT)`

## Seed sources

Only dated events verified from Robert's own records were seeded (2026-09-29).
Nothing invented; uncertain dates were left out rather than guessed.

| ts | label | source |
|---|---|---|
| 1988 | B.M. Music Performance, Northwestern | my_life_2026.docx (Robert's words) |
| 1990 | King's College, Cambridge | my_life_2026.docx (Robert's words) |
| 2026-09-16 | ManuelOps project begins | MEMORY.md (Robert's records) |
| 2026-09-29 | reMarkable wipe complete | MEMORY.md (Robert's records) |
| 2026-09-29 | Site database built | MEMORY.md (Robert's records) |
| 2026-09-29 | Starship demo built | MEMORY.md (Robert's records) |

## Rules

- New dated events may be appended only with a cited source.
- No PHI. No invented facts about Robert.
- Integrity: `PRAGMA integrity_check` = ok (verified at build).

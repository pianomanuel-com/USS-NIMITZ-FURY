# Trunk SQA pass — 2026-09-29

Read-only full-trunk integrity pass over every SQLite database under
`~/workspace/game-data/`. Method per database: `PRAGMA integrity_check` plus
`PRAGMA foreign_key_check`, opened read-only (`mode=ro`). No database was
modified. The literal zero-byte file `staging/*.db` (a glob accident, not a
database) was excluded and is noted below.

## Result: 28 / 29 PASS

| Database (relative to `game-data/`) | Result | Detail |
|---|---|---|
| alias/alias.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| audit/audit.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| balance/balance.sqlite3 | PASS | integrity ok; 0 FK violations; 8 tables |
| cards/cards.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| care-circle/care_circle.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| caretaker/caretaker.sqlite3 | PASS | integrity ok; 0 FK violations; 6 tables |
| check-ins/check_ins.sqlite3 | PASS | integrity ok; 0 FK violations; 3 tables |
| church-spiritual-awareness/church-spiritual-awareness.sqlite3 | PASS | integrity ok; 0 FK violations; 4 tables |
| comps/comps.sqlite3 | PASS | integrity ok; 0 FK violations; 3 tables |
| docs/docs.sqlite3 | PASS | integrity ok; 0 FK violations; 3 tables |
| emergency-responders/emergency_responders.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| employees/employees.sqlite3 | PASS | integrity ok; 0 FK violations; 5 tables |
| file_transfers/file_transfers.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| finances/finances.sqlite3 | PASS | integrity ok; 0 FK violations; 4 tables |
| financial-check/financial_check.sqlite3 | PASS | integrity ok; 0 FK violations; 4 tables |
| fund/fund.sqlite3 | PASS | integrity ok; 0 FK violations; 4 tables |
| hipaa-compliance/hipaa_compliance.sqlite3 | PASS | integrity ok; 0 FK violations; 7 tables |
| home-safety/home_safety.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| intake/intake.sqlite3 | PASS | integrity ok; 0 FK violations; 3 tables |
| medicare-home-health/medicare_home_health.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| organ-donation-end-of-life/organ_donation_end_of_life.sqlite3 | PASS | integrity ok; 0 FK violations; 4 tables |
| phi/phi.sqlite3 | PASS | integrity ok; 0 FK violations; 6 tables |
| photos/all-photos.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |
| photos/photos.sqlite3 | **FAIL** | integrity ok; **1 FK violation**; 3 tables (see below) |
| staging/photos-clean-2026-09-20/photos-clean-catalog.sqlite3 | PASS | integrity ok; 0 FK violations; 1 table |
| staging/staging.sqlite3 | PASS | integrity ok; 0 FK violations; 5 tables |
| submissions/submissions.sqlite3 | PASS | integrity ok; 0 FK violations; 4 tables |
| treasury/treasury.sqlite3 | PASS | integrity ok; 0 FK violations; 4 tables |
| tx_journal/tx_journal.sqlite3 | PASS | integrity ok; 0 FK violations; 2 tables |

## The one FAIL — photos/photos.sqlite3

`PRAGMA foreign_key_check` returns one row: `('duplicates', 2, 'files', 0)` —
the `duplicates` row with `id=2` (group `dup-001`) references `files.id = 8`,
but the `files` table holds ids 1–7, 9–12 (no 8). The row is the
`'removed-by-owner'` duplicate entry; its referenced file row is gone, leaving
a documented dangling reference. The database file itself is not corrupt
(`integrity_check` = ok).

Disposition: flagged for Robert's SQA review. Not auto-repaired — this pass is
read-only, and any cleanup of the orphan row needs his tap.

## Anomalies (not databases)

- `game-data/staging/*.db` — a literal zero-byte file whose name is the glob
  pattern `*.db` (created Sep 21). Not a database; excluded from checks. Cleanup
  needs Robert's tap.
- `~/workspace/finances`, `~/workspace/intake`, `~/workspace/file_transfers`,
  `~/workspace/tx_journal`, `~/workspace/docs` do not exist as top-level
  paths; those trunk databases live under `~/workspace/game-data/` and are
  covered above.

## Scope notes

- GitHub `pianomanuel/ManuelOps` main was not checked: no local checkout exists
  and this pass is read-only against the workspace trunk.
- Contacts stores were not touched: contacts are PROTECTED.

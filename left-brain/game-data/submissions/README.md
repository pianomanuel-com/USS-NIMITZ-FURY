# Submissions Database

Trunk database for app submissions and uploads.
`~/workspace/game-data/submissions/`

## Policy (standing)
1. **No PHI will be used.** Every submission row carries `phi_attestation='NO_PHI'`
   (CHECK-enforced). Anything found to contain PHI is rejected and purged, with
   the deletion recorded in `deletion_log`.
2. **Automatic deletion.** Submissions and uploads carry `auto_delete_at`.
   `purge.py` deletes due objects and logs each deletion. Nothing is deleted
   silently.

## Contents
- `schema.sql` — `submissions`, `uploads`, `deletion_log`, `meta`
- `build_submissions.py` — idempotent builder (seeds policy only, no fake rows)
- `purge.py` — auto-delete due objects, log them
- `submissions.sqlite3` — the database

## Verification
`~/workspace/game-data/verify_data.py` checks every trunk database and proves
actual data exists beyond titles (row counts + substantive-field coverage).
A fresh submissions DB honestly reports 0 submissions until real ones arrive.

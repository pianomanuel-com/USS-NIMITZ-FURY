# Snapshot — contacts deduplication

- Captured: 2026-09-16
- Approved deletions: exactly 1,035 exact duplicates.
- Live state: 900 deleted, 1 approved record already absent → 901/1,035 gone or absent. **134 remain pending** (iPad was offline).
- Approved plan: `~/workspace/.jarvis/contacts-dedupe/proposed-deletions.json`.
- Completion checklist (do not claim complete until all hold):
  1. Confirm iPad online.
  2. Reconcile approved IDs with live contacts.
  3. Delete only remaining approved records.
  4. Verify exactly one Aaron Wharton remains.
  5. Verify all six near-duplicate groups untouched.
  6. Confirm exactly 1,035 approved redundant records gone/absent.
- Protected — never alter without explicit approval: Deb Martz; `kcurrie@ccgf.org Varma`; Lindsay Elyse Sembrat; Robert Manuel; Ron LeJeune; Christopher Snyder / Christopher Snyder Snyder.
- Caveat: encrypted SQL exports represent intended post-dedupe state, not current live iPad state (134 deletions pending).
- Normalized labels applied: emails home/work/other; phones home/mobile/work/other/fax; originals kept in `label_raw`.
- pianomanuel.com database import: awaiting actual DB access/schema (engine, auth, tables, field mapping).

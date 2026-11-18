# Pre-release Sign-off — New Monopoly Cosmology Databases v1.0

**Date:** 2026-09-18
**Release:** pre-release v1.0 (`1.0-pre`)
**Status:** AWAITING SIGNATURE — Joseph Robert Manuel, IV

## Release contents

1. **Treasury — the Monopoly bank as a database** (`~/workspace/game-data/treasury/treasury.sqlite3`)
   - Row counts: design_laws 6 · accounts 4 · ledger 5 · meta 7
   - Release keys in `meta`: `release_status='pre-release'`, `release_version='1.0-pre'`, `release_date='2026-09-18'`
   - Builder: `build_treasury.py` (idempotent; reads `schema.sql`; atomic replace; ends with `PRAGMA integrity_check`)
   - Integrity: `ok` (verified twice after final rebuild)
   - README: `~/workspace/game-data/treasury/README.md` (release status section added)
2. **Church & spiritual awareness — content database** (`~/workspace/game-data/church-spiritual-awareness/church-spiritual-awareness.sqlite3`)
   - Row counts: themes 11 · figures 4 · reflections 11 · meta 8
   - Release keys in `meta`: same as above
   - Builder: `build_church_db.py` (idempotent; reads `schema.sql`; atomic replace; ends with `PRAGMA integrity_check`)
   - Integrity: `ok` (verified twice after final rebuild)
   - README: `~/workspace/game-data/church-spiritual-awareness/README.md` (release status section added)

## SQA / V&V

- SQA trail: `sqa-trail-new-databases-2026-09-18.md` — verification evidence, validation review, sign-off table.
- V&V: `vv-complete-new-databases-2026-09-18.md` — VERIFICATION COMPLETE, VALIDATION COMPLETE, V&V COMPLETE for pre-release.

## Known pending items (not in this release)

- **Bankruptcy legal documents + ownership consolidation** — awaiting Robert's decision: in-game Monopoly components vs. real legal paperwork for a single product.
- **New Monopoly card area** — awaiting the same decision above.
- These items are deliberately untouched in this release.

## Note for the daily release book

`build_release_doc.py` builds tomorrow's chapter automatically from its scanned dirs (`monopoly-level-2`, `dev-lifecycle-files`) and DB watches (social_master, personal-memories, apple-maintenance) — it does **not** scan `~/workspace/game-data/`. Please ensure tomorrow's daily book edition (2026-09-19) includes this pre-release explicitly — either by adding `~/workspace/game-data/` to `SCAN_DIRS`/`DB_WATCH` or by manual note in the chapter. (Main agent: this needs your hand; the builder auto-appends one dated chapter per run and has no staged-chapter mechanism.)

## Signature blocks

> **Pre-release approval**
>
> I have reviewed the release contents, the SQA trail, and the V&V documentation above, and I approve this pre-release (v1.0) of the Treasury and Church & spiritual awareness databases.
>
> Name: Joseph Robert Manuel, IV
>
> Signature: ________________________________________
>
> Date: ________________________________________

*Signature lines intentionally left blank. A signature is never rendered, forged, or faked by the automation — only Robert's own hand signs.*

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

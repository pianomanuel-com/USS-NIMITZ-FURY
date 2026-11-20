# SQA — Internal SQL Schema

**Date:** 2026-11-19  
**Commander:** Eve  
**Status:** Active. Inside the ship only.

## Schema file
left-brain/sql/ship-internal-schema-2026-11-19.sql

## SQA checklist
- PRAGMA foreign_keys = ON
- All tables CREATE TABLE IF NOT EXISTS (no data loss on re-run)
- No passwords, secrets, or external connection strings
- Append-only intent on change_log and audit_events (corrections are new rows)
- Indexes on circle, next_flag, timestamps
- Expected integrity: PRAGMA integrity_check returns ok
- Foreign key check returns no violations
- Drawn only from existing verified schemas (ManuelOps primary, FURY-CORE, audit)

## Constraints
- PUBLIC_DNS remains off
- No post or email outside the ship
- Test path required before any production use of this schema
- Digital signatures apply if any website surface references the database

## Next (if ordered)
Build a seed script or integrity verification query pack on the parallel-universe branch.

---
**End of SQA note.**

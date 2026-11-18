# schema/mssql — Microsoft SQL Server only (T-SQL)

Run in SSMS / Azure Data Studio, never against SQLite. `scripts/migrate_beta.sh`
only reads `schema/NNN_*.sql` (not this folder) and also skips any file with
`mssql` in its name.

- `010_mssql.sql` — MSSQL schema
- `011_meta.mssql.sql` — meta keys for MSSQL (run after 010)
- `014_mssql_load.sql` — CR-MSSQL-001 load. Signed 2026-09-19 but **not run for go-live** (Robert, 2026-10-09). Do not run without his go-ahead.

Moved here from `schema/` on 2026-10-09 (file contents unchanged).

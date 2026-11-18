# drive.db — iCloud Drive inventory (2026-09-21)
585 entries (273 files, 312 directories; 2,697,039,335 file bytes). Source: MacBook Pro ~/Library/Mobile Documents/com~apple~CloudDocs via files.list recursion (read-only).
Schema: entries(id, path, size_bytes, modified_at, is_directory) + import_log.
Names/paths/sizes/dates ONLY — no file contents were opened; ManuelOps-Secure-Store entries recorded by name only, contents never read.
Caveat: 2 directories are incomplete — files.list returns at most 200 entries per call with no pagination (ManuelOps-Backup-2026-09-12/Documents: 200 of 259; .../prod-mc-asset-server: 200 of 370). Details in import_log.
Integrity: PRAGMA integrity_check = ok. Rebuild: sqlite3 drive.db < drive.sql

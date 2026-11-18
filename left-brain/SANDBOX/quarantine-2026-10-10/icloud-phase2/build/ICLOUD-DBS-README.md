# iCloud Databases — 2026-09-21

Six searchable SQLite databases built from Robert's iCloud data (read-only collection; nothing on any device was modified).

## Reconciliation

| Database | Rows | Source | Coverage |
|---|---|---|---|
| notes.db | 169 notes | MacBook Pro Apple Notes | 165 full reads; 1 truncated at 64 KiB API cap; 4 undecodable (placeholders with `read_error`); **Mac mirror: 1 note body withheld from transfer** (placeholder with `read_error`; original in workspace canonical notes.db and Apple Notes) |
| reminders.db | 445 reminders, 0 completed | reminders-cleanup-2026-09-21.md (plan referenced, NOT applied) | Snapshot as-is: 403 kept-group copies + 38 meaningless + 3 stale + 1 junk |
| photos.db | 28 photos | VM media_library scan + canonical Sep-20 catalog | All sha256 verified live, read-only |
| imessage.db | 7 threads / 1,789 messages | MacBook Pro iMessage | Metadata only — no bodies (by design); cursor to oldest history |
| mail.db | 4,447 emails | MacBook Pro Apple Mail | Headers only — no bodies (by design); full archive |
| drive.db | 585 entries (273 files, 312 dirs; ~2.7 GB) | iCloud Drive via files.list | Names/paths/sizes/dates only; 2 dirs incomplete (200-entry API cap, no pagination) |

All databases: `PRAGMA integrity_check = ok`. Full-text search (FTS5) on notes, reminders, and mail (subject+sender).

## Files

- `<name>.db` — the SQLite database (canonical copies in the workspace)
- `<name>.sql` — full schema + data dump; rebuild with `sqlite3 <name>.db < <name>.sql`
- `build-icloud-dbs.sh` — rebuilds all six: `bash build-icloud-dbs.sh`
- `README-<name>.md` — per-database notes, schema, caveats

## Mirror locations (2026-09-21)

- Workspace (canonical): `~/workspace/your_files/icloud-dbs-2026-09-21/`
- MacBook local: `~/Documents/ManuelOps-Mirrors/icloud-dbs-2026-09-21/`
- External: `/Volumes/1TB Fast/sequence/icloud/`, plus copies on SANDBOX, TRANSFER, WD 2TB TM
- The Mac carries the hash-verified `.sql` dumps + `build-icloud-dbs.sh`; run the script once on the Mac to materialize the `.db` files locally (macOS ships sqlite3).

## Standing exclusions (honored)

- iCloud Family Calendar: never touched.
- Contacts: protected — read-only, never imported into these databases.
- Passwords/Keychain: never touched.
- ManuelOps-Secure-Store: names recorded, contents never opened.
- Reminders cleanup plan: referenced only, NOT applied. Live re-check available via the iPhone Reminders permission tap.

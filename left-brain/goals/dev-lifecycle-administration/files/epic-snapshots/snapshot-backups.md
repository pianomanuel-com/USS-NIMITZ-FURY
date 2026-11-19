# Snapshot — encryption, backups, cloud mirrors

- Captured: 2026-09-16
- Policy: all encryption exports end-to-end encrypted (AES-256-CBC with PBKDF2); Robert holds the keys. Key copies only on Google Drive, OneDrive, iCloud.

## Local

- Key: `~/workspace/Root/All my Files Robert/contacts-encryption-key.txt` — 505 bytes, mode 600.
- Encrypted exports: `contacts-post-dedupe.sql.enc`, `contacts-post-dedupe.sqlite3.enc`.
- Plaintext originals removed after verified round trips. Temporary decrypted files and passphrase data cleaned.

## Restore test (2026-09-16)

- SQL: 1,873 inserts. SQLite integrity_check: ok. Counts: 566 contacts, 596 contact_emails, 711 contact_phones.
- Report: `~/workspace/Root/All my Files Robert/sqa-backup-vv-report.md`.

## Cloud mirrors

- Google Drive `Keys` folder: key + both encrypted backups present and byte-matched (verified 2026-09-16).
- OneDrive `Keys` folder (pianomanuel@gmail.com Microsoft 365): key (pre-existing) + both encrypted backups uploaded and verified 2026-09-16 05:17 EDT.
- iCloud: key placement pending — no direct write path from here. Big-three mirror not complete until iCloud verified.

# SQA Verification & Validation — Encrypted Contacts Backup
Date: 2026-09-16 · Run by Eve for Robert Manuel

## Scope
End-to-end encrypted backups of the post-dedupe contacts database:
- `contacts-post-dedupe.sql.enc` (AES-256-CBC, PBKDF2)
- `contacts-post-dedupe.sqlite3.enc` (AES-256-CBC, PBKDF2)
- `contacts-encryption-key.txt` (passphrase, stored per user instruction)

## Verification (built right?)

| # | Check | Result |
|---|-------|--------|
| V1 | Encrypted exports decrypt with the stored passphrase | PASS — round-trip decrypt OK for both files |
| V2 | Restored data matches source exactly | PASS — 566 contacts, 596 contact_emails, 711 contact_phones; `PRAGMA integrity_check` = ok; SQL dump has all 1,873 INSERTs |
| V3 | No plaintext originals remain | PASS — filesystem sweep found no non-.enc copies |
| V4 | Owner-only permissions on key, exports, and source data | PASS — all 600 (dirs 700); temp passphrase files shredded after use |
| V5 | Key mirrored on big-three clouds only | PARTIAL — Google Drive ✓ (verified just now), OneDrive ✓ (verified 01:05, private), iCloud — pending user action |
| V6 | Passphrase not retained in Eve's memory | PASS — lives only in the user-requested key file |
| V7 | All encryption exports end-to-end encrypted (standing rule) | PASS — encrypted before transit; Robert holds the key |

## Validation (right thing built?)

- Restore path confirmed: `openssl enc -d -aes-256-cbc -pbkdf2 -in <file>.enc -out <file>` + passphrase.
- Key recoverable from 2 of 3 cloud copies today; third copy is a user-side move.
- Passphrase loss is recoverable: source contacts data retained, exports rebuildable.

## Open items
1. iCloud Drive copy of the key file — user action pending.
2. Residual: passphrase appears in this chat's history (cannot be erased); password-manager storage recommended.

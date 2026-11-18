# PMC-39 — Key-custody write-up (Sprint 1, Ruth Calloway, Senior QA)

**Date:** 2026-09-19
**Type:** LOCAL documentation. No new keys were generated. No passphrases were read, echoed, stored, or persisted in the course of this write-up.
**Rule honored:** Robert holds all backup passphrases; none are requested, stored, echoed, or persisted here.

## 1. The existing cipher practice (verified, not invented)

All encrypted backups in this workspace use the same scheme:

| Parameter | Value | Verified how |
|---|---|---|
| Cipher | AES-256-CBC | backup README; `build_backup.sh`; restore manifest |
| KDF | PBKDF2-HMAC-SHA256, **600,000** iterations | backup README; `build_backup.sh`; restore manifest |
| Tool/format | `openssl enc` (Salted__ header format) | first 8 bytes of three `.enc` files read directly — all begin `Salted__` (see §3) |
| Decrypt command | `openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000` | backup README + restore registry |

## 2. Artifacts covered by this practice

- `~/workspace/backups/workspace-backup-2026-09-19T022231Z.tar.enc` — full-workspace backup, 820,981,792 bytes (783 MB), 38,130 entries. SHA-256 `8189b249d5909e1bf410b76a9249444a199a09cd0353bfb28d16a0691e03e4db` (matches README and restore manifest).
- Contacts encrypted snapshots (all `Salted__`, all present, sizes nonzero):
  - `~/workspace/contacts-build/contacts-post-dedupe.sqlite3.enc` (233,504 B) + `.prev-2026-09-16`
  - `~/workspace/contacts-build/contacts-post-fbimport-2026-09-18.sqlite3.enc` (495,648 B)
  - `~/workspace/contacts-build/contacts-post-fieldclean-2026-09-18.sqlite3.enc` (340,000 B)
  - `~/workspace/contacts-build/contacts-pre-fieldclean-2026-09-18.sqlite3.enc` (278,560 B)
  - `~/workspace/Root/All my Files Robert/contacts-post-dedupe.sql.enc` (401,696 B) + `.prev-2026-09-16` (symlink)
  - `~/workspace/Root/All my Files Robert/contacts-post-fbimport-2026-09-18.sql.enc` (661,888 B)
  - `~/workspace/Root/All my Files Robert/contacts-post-fieldclean-2026-09-18.sql.enc` (513,120 B)
  - `~/workspace/Root/All my Files Robert/contacts-pre-fieldclean-2026-09-18.sql.enc` (403,792 B)
  - `~/workspace/pianomanuel-hub/contacts/backups/contacts-iphone-live-20260918T234343Z.sqlite3.enc` (188,448 B)
- Restore registry: `~/workspace/backups/restore/manifest.json` — recorded SHA-256 values for the two contacts snapshots were recomputed from the files and **match exactly** (contacts-dedupe `71f0c414…`, iphone-live `91267b34…`).

## 3. Salted__ header verification (read-only, first 8 bytes)

| File | Header |
|---|---|
| `contacts-build/contacts-post-dedupe.sqlite3.enc` | `Salted__` |
| `pianomanuel-hub/contacts/backups/contacts-iphone-live-20260918T234343Z.sqlite3.enc` | `Salted__` |
| `backups/workspace-backup-2026-09-19T022231Z.tar.enc` | `Salted__` |

No file was decrypted. No plaintext exists in `contacts-build/` (only `.enc`, `.enc.prev-*`, `.py`).

## 4. Key custody — two different key materials (do not conflate)

**A. Workspace-backup passphrase (2026-09-19).** Generated fresh at backup time by `build_backup.sh` (`openssl rand -base64 48`), printed once for delivery to Robert in chat, then destroyed with `shred -u`. The backup README states: *"Robert holds the passphrase. It is not stored anywhere in the workspace, in chat memory, or in any file."* **Verified:** the build script's shred step is in the source; no passphrase file for this backup exists in the workspace.

**B. Contacts standing passphrase file.** The contacts `.enc` snapshots are encrypted under a standing passphrase file that **does exist in the workspace**: `~/workspace/goals/icloud-contacts-deduplication/files/contacts-encryption-key.txt` (505 bytes, mode 600, dated 2026-09-16), referenced by a symlink at `~/workspace/Root/All my Files Robert/contacts-encryption-key.txt` and consumed by `~/workspace/pianomanuel-hub/contacts/sync_contacts.py` (`KEY_FILE`) via `openssl enc -pass file:`. Its content was never opened for this write-up.

**⚠ V&V flag (discrepancy, needs Robert's call):** the blanket statement *"never stored in the workspace, chat memory, or any file"* is TRUE for passphrase (A) but FALSE for passphrase (B) — the contacts passphrase file is in the workspace at the path above. Likewise, `~/workspace/backups/restore/manifest.json` notes *"Robert holds all passphrases; none are stored here"* — true of the `restore/` directory only. If the intent is that NO passphrase ever lives in the workspace, then item (B) is a live custody violation to remediate (rotate the contacts passphrase, re-encrypt, remove the file, keep key copies only on the big-three clouds). If (B) is intentional standing practice, the write-up should say so explicitly. **Do not treat this as resolved.**

## 5. Storage boundary

Key copies belong only on Google Drive, OneDrive, and iCloud — Robert's big-three-clouds storage boundary. No other platforms. (Standing rule; the workspace is not a key store.)

## 6. What was NOT done

- No keys generated, rotated, or derived.
- No passphrase read, echoed, copied, or persisted — including in this file.
- No decryption performed (verification was header + hash only).
- No Jira writes; no contacts touched.

## Standing note

Anything touching contacts stays out of "done" until Robert clarifies "Update all contacts" (PMC-34) and the 536-vs-2,638 count discrepancy is resolved. This write-up documents custody only; it does not bless the current contacts state.

## Verdict

Documentation complete. Cipher practice verified against three independent sources (README, build script, restore manifest) plus direct header reads. **Custody: one discrepancy flagged** (§4, item B) — blocked on Robert's call before this can be marked done.

# Beta Test Report — Sub-tasks

**Date:** 2026-09-16 (test window 05:15:56–05:16:28 UTC / 01:15:56–01:16:28 EDT)
**Tester:** Eve (subagent beta pass, time-boxed ~60 min; actual elapsed 0 min 32 s)
**Scope:** Everything verifiable from this machine. Anything needing a live browser (GitHub, Jira, OneDrive, iCloud) is marked **PENDING-BROWSER** and was not tested.

---

## 1. Encrypted SQL backup — decrypt round-trip

- **Screen:** Terminal on this workstation; `~/workspace/your_files/contacts-post-dedupe.sql.enc` (329,856 bytes) decrypted to a temp file in `/tmp`, then shredded.
- **Intent:** Prove the encrypted SQL export is restorable end-to-end with the passphrase in `~/workspace/your_files/contacts-encryption-key.txt`, before anyone ever needs it for real.
- **Steps:** Read the passphrase from the key file (value after `": "` on line 3 — see note below; never echoed or stored elsewhere). `openssl enc -d -aes-256-cbc -pbkdf2` (default sha256) to `/tmp`. Count `^INSERT` lines. Shred the temp file and unset the passphrase variable.
- **Expected:** Decrypt succeeds; exactly 1,873 INSERT statements; temp file shredded afterward.
- **Actual:** Decrypt succeeded; **1,873** INSERT lines; temp file shredded and confirmed gone.
- **Status:** PASS

## 2. Encrypted SQLite backup — decrypt + integrity

- **Screen:** Terminal; `~/workspace/contacts-build/contacts-post-dedupe.sqlite3.enc` (233,504 bytes) decrypted to a temp file in `/tmp`, then shredded.
- **Intent:** Prove the encrypted SQLite database is restorable and internally consistent (row counts match the intended post-dedupe state).
- **Steps:** Same decrypt method as sub-task 1. Ran `PRAGMA integrity_check` and `COUNT(*)` on `contacts`, `contact_emails`, `contact_phones`. Shredded the temp file.
- **Expected:** `integrity_check` = `ok`; 566 contacts / 596 contact_emails / 711 contact_phones; temp shredded.
- **Actual:** `integrity_check` = **ok**; **566 / 596 / 711** — all match; temp file shredded and confirmed gone.
- **Status:** PASS

> **Passphrase note (for future runs):** The key file is a 14-line formatted document, not a bare passphrase. The working passphrase is the value after `": "` on **line 3** (32 chars). Passing it via `-pass env:PASSPHRASE` avoids shell mangling; `openssl enc -d -aes-256-cbc -pbkdf2` defaults (sha256) decrypt correctly. Earlier failures in this pass were wrong guesses (first line / whole file), not corruption.

## 3. Encryption key — local presence and permissions

- **Screen:** Terminal file listing of `~/workspace/your_files/contacts-encryption-key.txt`.
- **Intent:** The key must exist locally and be readable only by the owner, since it unlocks every encrypted backup.
- **Steps:** `ls -l` and `stat` on the key file.
- **Expected:** File exists, 505 bytes, mode 600.
- **Actual:** Exists, **505 bytes, mode 600**.
- **Status:** PASS

## 4. Google Drive Keys folder — mirror contents

- **Screen:** Google Drive folder `Keys` (id `1DxoLquaa-6pXQShO5rg_nO-WN2hbXcWe`), listed via the Drive API.
- **Intent:** Confirm the big-three cloud mirror holds the key plus both encrypted backups, so a local machine loss is recoverable.
- **Steps:** `drive files list` with query `'<folder_id>' in parents and trashed=false`; compared names and sizes against local files.
- **Expected:** Exactly `contacts-encryption-key.txt`, `contacts-post-dedupe.sql.enc`, `contacts-post-dedupe.sqlite3.enc`; sizes match local.
- **Actual:** All three present; sizes match local exactly (505 / 329,856 / 233,504 bytes).
- **Status:** PASS

## 5. Hygiene sweep — no plaintext remnants, correct permissions

- **Screen:** Terminal `find` sweep across the whole home directory.
- **Intent:** Guarantee no unencrypted copy of the contacts export exists anywhere and every sensitive file is owner-only.
- **Steps:** Searched `~` for files named `contacts-post-dedupe.sql` or `contacts-post-dedupe.sqlite3` (plaintext names); checked modes on the key and both `.enc` files; listed all `*.enc` under `~`; checked `/tmp` for stray decrypted/passphrase temps.
- **Expected:** Zero plaintext matches; key + both `.enc` files mode 600; only the two expected `.enc` files exist; no stray temps.
- **Actual:** Zero plaintext matches; all three files **600**; only the two expected `.enc` files found; `/tmp` clean.
- **Status:** PASS

## 6. Automation health — daily AI sync

- **Screen:** Scheduler state for job `daily-ai-sync-update` (owner: `goal:dev-lifecycle-administration`).
- **Intent:** The unattended Eve↔Grok daily sync must be enabled and healthy so context stays fresh without manual runs.
- **Steps:** `cron.list`, `cron.status`, `cron.runs` (limit 5) for `daily-ai-sync-update`.
- **Expected:** Enabled, zero consecutive failures, next run scheduled.
- **Actual:** **Enabled**, 0 failures; next run **Wed 2026-09-16 07:14:00 EDT**. No runs recorded yet — expected, since the job was created today and its first run is still ahead.
- **Status:** PASS

## 7. Automation health — weekly holistic performance pass

- **Screen:** Scheduler state for job `weekly-holistic-performance-pass` (owner: `goal:dev-lifecycle-administration`).
- **Intent:** The weekly unattended pull/verify/improve pass must be enabled and healthy.
- **Steps:** `cron.list`, `cron.status`, `cron.runs` (limit 5) for `weekly-holistic-performance-pass`.
- **Expected:** Enabled, zero consecutive failures, next run scheduled.
- **Actual:** **Enabled**, 0 failures; next run **Mon 2026-09-21 06:14:00 EDT**. No runs recorded yet — expected, first run is next Monday.
- **Status:** PASS

## 8. GitHub issues — assignee verification

- **Screen:** `pianomanuel/ManuelOps` issues list: #13 (TRK-015 · SQA Level IV · environment, parent) and #16–#23 (the eight dimension sub-issues). Assignees column should show `pianomanuel` on all nine.
- **Intent:** Confirm the "add me to the fourth and all dimension" assignment actually landed on every issue and nothing else on those issues changed.
- **Steps:** (Not performed — needs the signed-in browser.)
- **Expected:** All nine issues list `pianomanuel` as assignee; titles/bodies/labels/state unchanged.
- **Actual:** Untested from this machine.
- **Status:** PENDING-BROWSER

## 9. Jira PMC project — GitHub link and backfill

- **Screen:** Jira project `PMC` (pianomanuel.com) — Development page; GitHub for Atlassian app configuration showing the connection and the six-month backfill status.
- **Intent:** Confirm `ManuelOps` appears in PMC's Development view and the backfill has moved past queued/pending.
- **Steps:** (Not performed — needs the signed-in browser.)
- **Expected:** "pianomanuel is now connected!"; `ManuelOps` visible on the Development page; backfill complete or actively processing.
- **Actual:** Untested from this machine.
- **Status:** PENDING-BROWSER

## 10. OneDrive Keys folder — mirror contents

- **Screen:** OneDrive root → `Keys` folder, signed in as Robert Manuel (`pianomanuel@gmail.com`). Should contain `contacts-encryption-key.txt` plus the two `.enc` files.
- **Intent:** Confirm the second big-three cloud mirror holds the key and both encrypted backups.
- **Steps:** (Not performed — needs the signed-in browser; the session expired during this pass and the user re-signed in.)
- **Expected:** Key file plus both `.enc` files present in the private `Keys` folder.
- **Actual:** Untested from this machine.
- **Status:** PENDING-BROWSER

## 11. iCloud Keys copy — user-side placement

- **Screen:** iCloud Drive `Keys` folder on the user's Apple device.
- **Intent:** Complete the big-three key mirror; this copy can only be placed from Robert's side.
- **Steps:** (Not performed — no write path to iCloud from this environment.)
- **Expected:** `contacts-encryption-key.txt` present in iCloud Drive `Keys`.
- **Actual:** Untested; pending user-side placement.
- **Status:** PENDING-BROWSER

---

## Summary

| # | Sub-task | Status |
|---|----------|--------|
| 1 | Encrypted SQL backup — decrypt round-trip (1,873 inserts) | PASS |
| 2 | Encrypted SQLite backup — integrity ok, 566/596/711 rows | PASS |
| 3 | Key file local — exists, 600 | PASS |
| 4 | Google Drive Keys mirror — 3 files, sizes match | PASS |
| 5 | Hygiene sweep — no plaintext, perms 600, /tmp clean | PASS |
| 6 | Daily AI sync cron — enabled, healthy, next run 09-16 07:14 EDT | PASS |
| 7 | Weekly performance pass cron — enabled, healthy, next run 09-21 06:14 EDT | PASS |
| 8 | GitHub issues #13, #16–#23 assignees | PENDING-BROWSER |
| 9 | Jira PMC GitHub link + backfill | PENDING-BROWSER |
| 10 | OneDrive Keys mirror | PENDING-BROWSER |
| 11 | iCloud Keys copy | PENDING-BROWSER |

**Totals: 7 PASS · 0 FAIL · 4 PENDING-BROWSER**
**Elapsed test time:** 0 min 32 s (budget was ~60 min)

**Notes:**
- No failures found in anything testable from this machine. All encrypted backups decrypt and verify; mirrors on Google Drive are complete; both scheduled jobs are enabled with zero failures.
- The four PENDING-BROWSER items are the remaining verification surface for a live-browser pass: GitHub issue assignees, Jira PMC Development view/backfill, OneDrive Keys folder, iCloud Keys copy.
- All decrypted temp files and passphrase variables were shredded/unset during the pass; no secrets were written anywhere outside the original key file.

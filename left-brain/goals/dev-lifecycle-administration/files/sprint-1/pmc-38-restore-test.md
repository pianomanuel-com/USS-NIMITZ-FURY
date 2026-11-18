# PMC-38 — Restore test re-run (Sprint 1, 2026-09-19)

**Runner:** Dana Whitfield, Squad A tech lead (read-only re-run; zero Jira writes, zero code changes, zero live contacts touches)
**Restore tool:** `~/workspace/backups/restore/` (`restore.sh` + `restore.py`, `manifest.json`) — built by parent today; out of scope for changes.
**Mode:** dry-run only (`restore.sh restore <id>`, no `--live`). No passphrase was entered, requested, or stored.
**Old PMC-38 approach reference:** `~/workspace/your_files/contacts-post-dedupe.sql.enc` (1,873 INSERTs) — **NOT FOUND**: file does not exist. The current manifest registers the equivalent encrypted sqlite at `~/workspace/contacts-build/contacts-post-dedupe.sqlite3.enc` (see below). Note: `snapshot-backups.md` still references this old path/context — flag for refresh.

## Per-backup results

### 1. `contacts-dedupe` — Contacts post-dedupe encrypted snapshot — **PASS**
- File: `/home/hatch/workspace/contacts-build/contacts-post-dedupe.sqlite3.enc`
- Size: 233504 bytes (manifest: 233504) — exact match
- sha256: `71f0c4148b88d00d949af02088e0ecabee62ebef1dc4bb9fa86bd1d239066c74` — match
- Header: `Salted__` openssl salt header present (openssl enc -aes-256-cbc -pbkdf2 -iter 600000)
- Dry-run: file ok, size ok, sha256 ok, header ok → DRY-RUN PASS

### 2. `contacts-iphone-live-20260918` — iPhone live contacts 2026-09-18 23:43 UTC (encrypted) — **PASS**
- File: `/home/hatch/workspace/pianomanuel-hub/contacts/backups/contacts-iphone-live-20260918T234343Z.sqlite3.enc`
- Size: 188448 bytes (manifest: 188448) — exact match
- sha256: `91267b34003dcdc76dedb8b3d539105fb7a3cfefe40913df2947a5221fcb225a` — match
- Header: `Salted__` openssl salt header present
- Dry-run: file ok, size ok, sha256 ok, header ok → DRY-RUN PASS
- Note: **live contacts data — read-only handling observed** (no decrypt attempted, no contact content inspected).

### 3. `hospital-records-2026-09-18` — Hospital records backup 2026-09-18 (plaintext sqlite) — **PASS**
- File: `/home/hatch/workspace/health/hospital-records-backup-2026-09-18.sqlite3`
- Size: 32768 bytes (manifest: 32768) — exact match
- sha256: `702e7f339615f20503dba588e39fb1310630330b0b81cedc84b82b42d2499c76` — match
- Header: valid SQLite3 header (plaintext, unencrypted by design)
- Dry-run: file ok, size ok, sha256 ok, header ok → DRY-RUN PASS
- **Extra (per task): `PRAGMA integrity_check` on a COPY in /tmp (original never touched): result `ok`.** Tables found: health_timeline, conditions, medications, visits, metrics_summary. **The /tmp copy was shredded (`shred -u`) immediately after — verified.**

### 4. `workspace-2026-09-19` — Full workspace backup 2026-09-19 02:22 UTC — **PASS**
- File: `/home/hatch/workspace/backups/workspace-backup-2026-09-19T022231Z.tar.enc`
- Size: 820981792 bytes (~783 MB; manifest: 820981792) — exact match
- sha256: `8189b249d5909e1bf410b76a9249444a199a09cd0353bfb28d16a0691e03e4db` — match
- Header: `Salted__` openssl salt header present
- Dry-run: file ok, size ok, sha256 ok, header ok → DRY-RUN PASS

## Summary

| Backup id | Size | sha256 | Header | Verdict |
|---|---|---|---|---|
| contacts-dedupe | 233504 B | match | openssl Salted__ | **PASS** |
| contacts-iphone-live-20260918 | 188448 B | match | openssl Salted__ | **PASS** |
| hospital-records-2026-09-18 | 32768 B | match | sqlite3 | **PASS** (+integrity_check ok on /tmp copy, shredded after) |
| workspace-2026-09-19 | 820981792 B (~783 MB) | match | openssl Salted__ | **PASS** |

**4/4 PASS. No failures, no errors.**

## Live decrypt — explicitly out of scope
The `--live` decrypt path requires the passphrase, which **Robert holds** (manifest note: "Robert holds all passphrases; none are stored here"). A live decrypt/restore was NOT attempted and remains **pending Robert's tap/passphrase**. Same applies to the plaintext hospital-records backup's restore step (no passphrase needed, but `--live` still moves data — out of scope here per read-only mandate; flag to coordinator for Robert's call).

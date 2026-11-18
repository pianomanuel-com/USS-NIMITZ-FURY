# Game Data — Master Database Index

**Generated:** 2026-11-04 (Eve cleanup pass)
**All databases verified:** `PRAGMA integrity_check` = ok on every file.

## Core Databases

| Logical Name | Path | Size | Rows | Purpose |
|---|---|---|---|---|
| `eve` | `eve/eve.db` | 16 MB | 55,962 | Master file index — 55,960 files metadata + import log |
| `repos` | `repos/repos.db` | 21 MB | 1,855 | GitHub repo contents import (7 repos so far; import in progress) |
| `spirit` | `spirit/spirit.db` | 24 KB | 4 | Spiritual experiences, visits, photos, SLS sessions |
| `holy-spirit` | `spirit/holy-spirit.db` | 24 KB | 5 | Connections, heavenly army, beckonings, care tiers |
| `health-records` | `health-records/records.db` | 96 KB | 8 | Clinical records (through Dec 31, 2023 retained unaltered) |
| `photos` | `photos/unified-photos.sqlite3` | 4.0 MB | 15,839 | Unified photo catalog (6,523 files, 1,359 duplicates, 7,957 tags) |
| `memories` | `memories/memories.sqlite3` | 20 KB | 11 | Memory entries, dreams, AI requests |
| `crew` | `crew/crew.sqlite3` | 12 KB | 19 | Ship crew roster (19 members) |

## Operations Databases

| Logical Name | Path | Size | Rows | Purpose |
|---|---|---|---|---|
| `balance` | `balance/balance.sqlite3` | 64 KB | 121 | Balance/trunk workstreams, sync log, integrity log |
| `mission-ops` | `mission-ops/mission_ops.sqlite3` | 16 KB | 22 | Mission assignments (19), demo requests (3) |
| `audit` | `audit/audit.sqlite3` | 32 KB | 18 | Audit events and metadata |
| `logs` | `logs/logs.sqlite3` | 12 KB | 1 | Application logs |
| `tx-journal` | `tx_journal/tx_journal.sqlite3` | 16 KB | 3 | Transaction journal (empty tx) |
| `staging` | `staging/staging.sqlite3` | 36 KB | 59 | Build staging queue, 48 builds |
| `file-transfers` | `file_transfers/file_transfers.sqlite3` | 16 KB | 3 | File transfer tracking (empty) |
| `submissions` | `submissions/submissions.sqlite3` | 24 KB | 5 | Submissions/uploads/deletion log (empty) |
| `intake` | `intake/intake.sqlite3` | 20 KB | 3 | Intake pending writes / validation (empty) |

## People & Care Databases

| Logical Name | Path | Size | Rows | Purpose |
|---|---|---|---|---|
| `employees` | `employees/employees.sqlite3` | 32 KB | 22 | Org structure (13 positions, 0 real employees — by rule) |
| `care-circle` | `care-circle/care_circle.sqlite3` | 16 KB | 4 | Care circle contacts (empty — awaiting Robert's names) |
| `caretaker` | `caretaker/caretaker.sqlite3` | 52 KB | 33 | Care principles, scripts, routines, robot notes |
| `check-ins` | `check-ins/check_ins.sqlite3` | 20 KB | 5 | People check-in log (empty) |
| `circular-contacts` | `circular-contacts/circular_contacts.sqlite3` | 16 KB | 5 | Contact circles |
| `emergency-responders` | `emergency-responders/emergency_responders.sqlite3` | 16 KB | 11 | Verified local emergency numbers (7 responders) |
| `medicare-home-health` | `medicare-home-health/medicare_home_health.sqlite3` | 16 KB | 10 | Local Medicare home-health directory (6 providers) |
| `organ-donation` | `organ-donation-end-of-life/organ_donation_end_of_life.sqlite3` | 24 KB | 9 | Donation resources (5); personal log empty |
| `patient-guidance` | `patient-guidance/patient_guidance.sqlite3` | 32 KB | 19 | Daily steps, routines, wins, guidance notes |
| `phi` | `phi/phi.sqlite3` | 52 KB | 126 | Synthetic/bogus demo patient data ONLY (28 patients, 60 encounters) |
| `hipaa-compliance` | `hipaa-compliance/hipaa_compliance.sqlite3` | 44 KB | 17 | Policies (10), training/bAA/risks empty |
| `home-safety` | `home-safety/home_safety.sqlite3` | 16 KB | 19 | Home safety equipment (15 items) |
| `financial-check` | `financial-check/financial_check.sqlite3` | 28 KB | 12 | Financial check-in questions (8) |
| `church-awareness` | `church-spiritual-awareness/church-spiritual-awareness.sqlite3` | 32 KB | 34 | Themes, figures, reflections |

## Content & Reference Databases

| Logical Name | Path | Size | Rows | Purpose |
|---|---|---|---|---|
| `cards` | `cards/cards.sqlite3` | 876 KB | 3,510 | Card facts (3,504 cards) |
| `docs` | `docs/docs.sqlite3` | 20 KB | 65 | Document entries (24) + cross-refs (38) |
| `private-books` | `private-books/books.sqlite3` | 12 KB | 32 | Private books (4) + tags (28) |
| `action-log` | `action-log/private-books-action.sqlite3` | 20 KB | 36 | Book actions, files, backups, pending taps |
| `build-instructions` | `build-instructions/build_instructions.sqlite3` | 32 KB | 80 | Build instructions (80) |
| `requirements` | `requirements/requirements.sqlite3` | 32 KB | 74 | Requirements (24), scenarios (48), follow-ups (2) |
| `comps` | `comps/comps.sqlite3` | 32 KB | 20 | Comparisons (15) |
| `alias` | `alias/alias.sqlite3` | 20 KB | 15 | Aliases (10) |
| `alpha-normalized` | `alpha-normalized/alpha_normalized.sqlite3` | 12 KB | 12 | Normalized memories (10) + log |
| `treasury` | `treasury/treasury.sqlite3` | 28 KB | 22 | Design laws, accounts, ledger |
| `fund` | `fund/fund.sqlite3` | 24 KB | 4 | Funds (1), allocations/contributions empty |
| `finances` | `finances/finances.sqlite3` | 24 KB | 3 | Accounts/transactions/budgets (all empty) |
| `time` | `time/time.sqlite3` | 8 KB | 6 | Time events (6) |
| `big-picture-time` | `big-picture-time/big_picture_time.sqlite3` | 16 KB | 18 | Epochs (18) |
| `manuelops-beta` | `manuelops/manuelops-beta.sqlite3` | 84 KB | 31 | ManuelOps beta data |

## iCloud Phase 2 (Live + Pre-Refresh Backup)

| Logical Name | Path | Size | Rows | Purpose |
|---|---|---|---|---|
| `icloud-drive` | `icloud-phase2/drive.sqlite3` | 940 KB | 2,564 | iCloud Drive entries (2,537) |
| `icloud-imessage` | `icloud-phase2/imessage.sqlite3` | 404 KB | 1,847 | iMessage threads (18), messages (1,828) |
| `icloud-notes` | `icloud-phase2/notes.sqlite3` | 332 KB | 574 | Notes (176) + FTS index |
| `icloud-photos` | `icloud-phase2/photos.sqlite3` | 56 KB | 46 | iCloud photo refs (45) |
| `icloud-reminders` | `icloud-phase2/reminders.sqlite3` | 148 KB | 481 | Reminders (480) |

Pre-refresh backups (2026-09-30) in `icloud-phase2/backups/pre-refresh-2026-09-30/` — retained intentionally, do not delete.

## Staging

| Logical Name | Path | Size | Rows | Purpose |
|---|---|---|---|---|
| `photos-clean-catalog` | `staging/photos-clean-2026-09-20/photos-clean-catalog.sqlite3` | 8 KB | 12 | Cleaned photo catalog (12) |

## Notes

- **Total databases:** 57 (after removing 1 junk 0-byte file)
- **All integrity checks:** PASS
- **Protected:** `~/workspace/backups/full-mirror-2026-10-22T061408Z.tar.gz.enc` (23 GB) — never touched.
- **repos.db:** Import in progress (7 of 19 repos). Do not modify until the import subagent completes.
- **PHI rule:** `phi/phi.sqlite3` holds synthetic/bogus demo rows only. No real PHI exists.
- **Clinical archive rule:** `health-records/records.db` — records through Dec 31, 2023 retained unaltered.

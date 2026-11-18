# Database Inventory — Consolidated

**Date:** 2026-10-15
**Ordered by:** Captain ("fold in old search for all db locally in root and docs files and one drive files")
**Scope:** `.db` / `.sqlite` / `.sqlite3` files across workspace, Mac Documents/Desktop, and OneDrive

---

## Section 1: Workspace (`~/workspace`)

**Live files (excluding `.jarvis` archive mirrors): 171 files, 168,112,128 bytes (~160.3 MB)**
**Archive mirrors (`.jarvis/` only): 73 files, 747,995,136 bytes (~713.3 MB)**
**Total found: 244 files, ~873.6 MB**

> Note: parent reported 113 files in a prior count; fresh scan finds 171 live + 73 archive-mirror copies. The `.jarvis/mac-archive-pull` copies include older duplicates of the same Mac MainDB databases (files_main.db, photos_main.db appear 3+ times at different sizes) — prime dedupe candidates.

### Notable top-level databases (live)
| Path | Size |
|------|------|
| `social-two-way/outreach-staging.sqlite3` | — |
| `control-plane/control.sqlite3` | — |
| `music-library/sheet_music.sqlite3` | — |
| `health/hospital-records.sqlite3` | — |
| `ship-build/crew.sqlite3` | — |
| `site-database/site.db` | — |

### Full live listing (171 files, largest first)
| `ts-spaces/web-archive/app.db` | 41541632 |
| `ts-spaces/web-archive/.space-build/data-workspaces/7bbee2c9-3ce5-4b7c-a772-5ca79befd6ec/app.db` | 27770880 |
| `database-aggregate/all_databases.sqlite` | 26411008 |
| `SANDBOX/quarantine-2026-10-10/your_files/database-handoff/all_databases.sqlite` | 26411008 |
| `backups/metadata-catalog/catalog.db` | 14172160 |
| `nimitz-fury-naming/MEMORY-USS-NIMITZ-FURY.db` | 8601600 |
| `game-data/photos/unified-photos.sqlite3` | 4120576 |
| `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/mail.db` | 1462272 |
| `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/mail.db` | 1462272 |
| `social-two-way/social_master.sqlite3` | 1359872 |
| `pianomanuel-hub/contacts/contacts.sqlite3` | 1122304 |
| `game-data/icloud-phase2/drive.sqlite3` | 962560 |
| `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/drive.sqlite3` | 905216 |
| `game-data/cards/cards.sqlite3` | 897024 |
| `social-two-way/db-per-platform/facebook.sqlite3` | 774144 |
| `import-pipeline/conversations.sqlite3` | 655360 |
| `game-data/icloud-phase2/imessage.sqlite3` | 413696 |
| `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/imessage.sqlite3` | 413696 |
| `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/imessage.db` | 409600 |
| `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/imessage.db` | 409600 |
| `social-two-way/db-per-platform/threads.sqlite3` | 397312 |
| `contacts-inventory/contacts-inventory-2026-09-29.sqlite3` | 380928 |
| `game-data/icloud-phase2/notes.sqlite3` | 339968 |
| `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/notes.sqlite3` | 339968 |
| `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/notes.db` | 327680 |
| `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/notes.db` | 327680 |
| `pianomanuel-hub/inbox/inbox.sqlite3` | 323584 |
| `social-two-way/db-per-platform/instagram.sqlite3` | 299008 |
| `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/drive.db` | 253952 |
| `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/drive.db` | 253952 |
| `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/reminders.db` | 159744 |
| `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/reminders.db` | 159744 |
| `ts-spaces/private-web-app/app.db` | 155648 |
| `ts-spaces/dashboard/app.db` | 155648 |
| `game-data/icloud-phase2/reminders.sqlite3` | 151552 |
| `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/reminders.sqlite3` | 151552 |
| `pianomanuel-hub/calendar/calendar.sqlite3` | 102400 |
| `game-data/health-records/records.db` | 98304 |
| `sprint-cycle/sprint-test.sqlite3` | 86016 |
| `sprint-cycle/sprint-dev.sqlite3` | 86016 |
| `game-data/manuelops/manuelops-beta.sqlite3` | 86016 |
| `social-two-way/db-per-platform/tiktok.sqlite3` | 61440 |
| `social-two-way/db-per-platform/soundcloud.sqlite3` | 61440 |
| `mac-home-mirror/daily_tasks.sqlite` | 57344 |
| `game-data/icloud-phase2/photos.sqlite3` | 57344 |
| `game-data/icloud-phase2/backups/pre-refresh-2026-09-30/photos.sqlite3` | 57344 |
| `game-data/balance/balance.sqlite3` | 57344 |
| `game-data/phi/phi.sqlite3` | 53248 |
| `game-data/caretaker/caretaker.sqlite3` | 53248 |
| `ts-spaces/amble/app.db` | 49152 |
| `pianomanuel-hub/photos/photos.sqlite3` | 49152 |
| `control-plane/control.sqlite3` | 49152 |
| `backups/photos_all-pre-camera-sync-2026-09-21.sqlite3` | 49152 |
| `backups/photo-db-archive-2026-10-10/photos_all.sqlite3` | 49152 |
| `Root/All my Files Robert/photos-control/photo_graph.sqlite3` | 49152 |
| `scripts-knowledge/scripts.sqlite3` | 45056 |
| `nimitz-fury-naming/cross-comms.db` | 45056 |
| `game-data/hipaa-compliance/hipaa_compliance.sqlite3` | 45056 |
| `backups/photo-db-archive-2026-10-10/all-photos.sqlite3` | 45056 |
| `ts-spaces/ship-s-world/app.db` | 40960 |
| `standup/standup.sqlite3` | 36864 |
| `health/hospital-records.sqlite3` | 36864 |
| `game-data/staging/staging.sqlite3` | 36864 |
| `Root/All my Files Robert/photos-control/photo_metadata.sqlite3` | 36864 |
| `health/hospital-records-backup-2026-09-18.sqlite3` | 32768 |
| `goals/dev-lifecycle-administration/files/pdf-catalog/pdf-catalog.sqlite3` | 32768 |
| `game-data/requirements/requirements.sqlite3` | 32768 |
| `game-data/patient-guidance/patient_guidance.sqlite3` | 32768 |
| `game-data/employees/employees.sqlite3` | 32768 |
| `game-data/comps/comps.sqlite3` | 32768 |
| `game-data/church-spiritual-awareness/church-spiritual-awareness.sqlite3` | 32768 |
| `game-data/build-instructions/build_instructions.sqlite3` | 32768 |
| `game-data/audit/audit.sqlite3` | 32768 |
| `backups/photos-catalog-pre-aggressive-2026-09-20T2035Z.sqlite3` | 32768 |
| `backups/photo-db-archive-2026-10-10/photos.sqlite3` | 32768 |
| `social-two-way/outreach-staging.sqlite3` | 28672 |
| `pianomanuel-hub/catalog/catalog.sqlite3` | 28672 |
| `music-library/sheet_music.sqlite3` | 28672 |
| `goals/social-friends-and-icloud-data-databases/files/icloud-dbs-2026-09-21/photos.db` | 28672 |
| `game-data/treasury/treasury.sqlite3` | 28672 |
| `game-data/financial-check/financial_check.sqlite3` | 28672 |
| `ai-assistant/ai.sqlite3` | 28672 |
| `SANDBOX/quarantine-2026-10-10/icloud-phase2/build/dbs/photos.db` | 28672 |
| `ship-world/secret-room/secret-room.sqlite3` | 24576 |
| `scripts-knowledge/learnings.sqlite3` | 24576 |
| `nimitz-fury-naming/crew.db` | 24576 |
| `goals/dev-lifecycle-administration/files/apple-maintenance/apple-maintenance.sqlite3` | 24576 |
| `game-data/submissions/submissions.sqlite3` | 24576 |
| `game-data/spirit/spirit.db` | 24576 |
| `game-data/spirit/holy-spirit.db` | 24576 |
| `game-data/organ-donation-end-of-life/organ_donation_end_of_life.sqlite3` | 24576 |
| `game-data/fund/fund.sqlite3` | 24576 |
| `game-data/finances/finances.sqlite3` | 24576 |
| `Root/All my Files Robert/photos-control/photo_backup.sqlite3` | 24576 |
| `site-database/site.db` | 20480 |
| `security/office/security_logs.db` | 20480 |
| `security/office/mac-bundle/security-office-backup/security_logs.db` | 20480 |
| `music-workflows/music-workflows.sqlite3` | 20480 |
| `goals/dev-lifecycle-administration/files/alpha-single-entry/personal-memories.sqlite3` | 20480 |
| `game-data/memories/memories.sqlite3` | 20480 |
| `game-data/intake/intake.sqlite3` | 20480 |
| `game-data/docs/docs.sqlite3` | 20480 |
| `game-data/check-ins/check_ins.sqlite3` | 20480 |
| `game-data/alias/alias.sqlite3` | 20480 |
| `game-data/action-log/private-books-action.sqlite3` | 20480 |
| `security/office/phi_secured.db` | 16384 |
| `security/office/mac-bundle/security-office-backup/phi_secured.db` | 16384 |
| `scripts-knowledge/test_suite.sqlite3` | 16384 |
| `quotes-book/quotes.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-40-the-cloud.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-39-the-harvest.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-38-the-vault.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-37-sprint.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-36-vm-tst-site.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-35-beta-1-02.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-34-standup.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-33-manuelops.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-32-pianomanuel-com.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-31-the-detour.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-30-mac.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-29-backups.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-28-ipad.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-27-iphone.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-26-vm-tst-integr.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-25-studio.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-24-gloria-2201.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-23-sprint.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-22-piano.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-21-uptime.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-20-azure-central.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-19-azure-west.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-18-standup.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-17-azure-east.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-16-vm-tst-mirrors.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-15-icloud.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-14-onedrive.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-13-encryption.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-12-google-drive.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-11-merge-conflict.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-10-confluence.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-09-jira.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-08-sprint.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-07-github.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-06-vm-tst-backup.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-05-seed-money.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-04-sunset.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-03-standup.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-02-sunrise.sqlite3` | 16384 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-01-deploy.sqlite3` | 16384 |
| `game-data/tx_journal/tx_journal.sqlite3` | 16384 |
| `game-data/mission-ops/mission_ops.sqlite3` | 16384 |
| `game-data/medicare-home-health/medicare_home_health.sqlite3` | 16384 |
| `game-data/home-safety/home_safety.sqlite3` | 16384 |
| `game-data/file_transfers/file_transfers.sqlite3` | 16384 |
| `game-data/emergency-responders/emergency_responders.sqlite3` | 16384 |
| `game-data/circular-contacts/circular_contacts.sqlite3` | 16384 |
| `game-data/care-circle/care_circle.sqlite3` | 16384 |
| `game-data/big-picture-time/big_picture_time.sqlite3` | 16384 |
| `ts-spaces/private-web-app/blobs/index.sqlite` | 12288 |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/work-streams.sqlite3` | 12288 |
| `game-data/private-books/books.sqlite3` | 12288 |
| `game-data/logs/logs.sqlite3` | 12288 |
| `game-data/crew/crew.sqlite3` | 12288 |
| `game-data/alpha-normalized/alpha_normalized.sqlite3` | 12288 |
| `backups/private-books-backup-b/private-books/books.sqlite3` | 12288 |
| `backups/private-books-backup-a/private-books/books.sqlite3` | 12288 |
| `templates/templates.sqlite3` | 8192 |
| `game-data/time/time.sqlite3` | 8192 |
| `game-data/staging/photos-clean-2026-09-20/photos-clean-catalog.sqlite3` | 8192 |
| `ship-build/crew.sqlite3` | 0 |
| `game-data/staging/*.db` | 0 |

### Archive-mirror listing (`.jarvis/` only — 73 files, dedupe candidates)

| `.jarvis/mac-archive-pull/Documents/MainDB/files_main.db` | 185921536 |
| `.jarvis/mac-archive-pull/Documents/Documents/MainDB/files_main.db` | 176377856 |
| `.jarvis/mac-archive-pull/Documents/MainDB/photos_main.db` | 91152384 |
| `.jarvis/mac-archive-pull/Documents/Documents/MainDB/photos_main.db` | 89149440 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/files_main copy 2.db` | 67141632 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/files_main copy 3.db` | 49664000 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_main copy 3.db` | 38658048 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_people_places.db` | 13680640 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_main.db` | 5898240 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/tags_main copy.db` | 3665920 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_main copy 2.db` | 2732032 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/main_thing copy 2.db` | 1867776 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/main_thing copy 3.db` | 1798144 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/photos_main copy.db` | 1638400 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/bookmarks_main.db` | 1527808 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/bookmarks_main copy 2.db` | 1527808 |
| `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/mail.db` | 1462272 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/onedrive_main.db` | 1335296 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/main_thing copy.db` | 1236992 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/files_main.db` | 1118208 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/bookmarks_main copy.db` | 1105920 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/files_main copy.db` | 1101824 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/safari.db` | 1044480 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/safari-checkpoint.db` | 1044480 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/History.db` | 1044480 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/bookmarks_main_import.db` | 913408 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/favorites.db` | 634880 |
| `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/imessage.db` | 409600 |
| `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/notes.db` | 327680 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/chrome.db` | 294912 |
| `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/drive.db` | 253952 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/social_main copy 2.db` | 237568 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/social_contacts.db` | 212992 |
| `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/reminders.db` | 159744 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/tags_main copy 3.db` | 131072 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/tags_main copy 2.db` | 122880 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/social_main copy.db` | 122880 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/tags_main copy copy.db` | 102400 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/medical_records.db` | 86016 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/public_records.db` | 77824 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/health_main copy 2.db` | 69632 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/chief_of_staff_mirror.db` | 69632 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/crossref_index copy.db` | 65536 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/ai_cross.db` | 53248 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/onedrive_main copy.db` | 49152 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/health_main.db` | 49152 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/health_main copy.db` | 49152 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/crossref_index.db` | 45056 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/system_prefs copy.db` | 40960 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/circles_of_joy.db` | 40960 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/index_mirror.db` | 32768 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/ai_imports.db` | 32768 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/system_prefs.db` | 28672 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/dns_resolve.db` | 28672 |
| `.jarvis/artifacts-backup-2026-10-11/file-artifacts/icloud-dbs-2026-09-21/photos.db` | 28672 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/sheet_music copy 2.db` | 24576 |
| `.jarvis/mac-archive-pull/Documents/MainDB/system_prefs.db` | 20480 |
| `.jarvis/mac-archive-pull/Documents/MainDB/bookmarks_main.db` | 20480 |
| `.jarvis/mac-archive-pull/Documents/Documents/MainDB/system_prefs.db` | 20480 |
| `.jarvis/mac-archive-pull/Documents/Documents/MainDB/bookmarks_main.db` | 20480 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/webapps_main.db` | 20480 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/system_prefs copy 3.db` | 20480 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/system_prefs copy 2.db` | 20480 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/security copy.db` | 20480 |
| `.jarvis/mac-archive-pull/Documents/MainDB/webapps_main.db` | 16384 |
| `.jarvis/mac-archive-pull/Documents/Documents/MainDB/webapps_main.db` | 16384 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/webapps_main copy.db` | 16384 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/webapps_main copy 2.db` | 16384 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/sheet_music.db` | 16384 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/sheet_music copy.db` | 16384 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/sheet_music copy 3.db` | 16384 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/security.db` | 12288 |
| `.jarvis/mac-archive-pull/Documents/Documents from Oct 1, 2026 at 11.34.49 AM/Documents/security copy copy.db` | 12288 |

---

## Section 2: Mac — Documents & Desktop (`/Users/pianomanuel/`)

**Found: 6 files, 322,480,176 bytes (~307.5 MB)**
**Searched:** `/Users/pianomanuel/Documents` (top level + MainDB, Codex, NEW KEEP, Saved from Ext 1tbfast, MY DESKTOP ALL ! subdirs) and `/Users/pianomanuel/Desktop` (top level + LOCAL GIT REPO, MY DESKTOP ALL !, pianomanel-com-sync/schema subdirs)
**Method:** `device.invoke` / `files.list` via paired MacBook Pro

| Path | Size (bytes) | Size (human) | Modified |
|------|-------------|--------------|----------|
| `/Users/pianomanuel/Documents/MainDB/files_main.db` | 223,870,976 | ~213.5 MB | 2026-10-13 |
| `/Users/pianomanuel/Documents/MainDB/photos_main.db` | 98,377,728 | ~93.8 MB | 2026-10-13 |
| `/Users/pianomanuel/Documents/MainDB/tags_main.db` | 176,128 | ~172 KB | 2026-10-14 |
| `/Users/pianomanuel/Documents/MainDB/bookmarks_main.db` | 20,480 | 20 KB | 2026-09-30 |
| `/Users/pianomanuel/Documents/MainDB/system_prefs.db` | 20,480 | 20 KB | 2026-09-30 |
| `/Users/pianomanuel/Documents/MainDB/webapps_main.db` | 16,384 | 16 KB | 2026-09-30 |

**Notes:**
- `NEW KEEP/` contains only music files (.m4p/.m4a/.pdf/.vcf) — no databases.
- `Saved from Ext 1tbfast/` is empty.
- `pianomanel-com-sync/schema/` contains only `tags_main.sql` (2,097 bytes) — schema dump, not a database.
- Desktop top level has no `.db` files (videos, .ics, folders only).
- **Dedupe flag:** `.jarvis/mac-archive-pull` in the workspace already holds OLDER copies of `files_main.db` (185.9 MB) and `photos_main.db` (91.2 MB / 89.1 MB) plus a `files_main copy 2.db` (67.1 MB) — the live Mac versions are NEWER and LARGER. These archive copies are dedupe candidates once the Mac versions are confirmed canonical.

---

## Section 3: OneDrive

**Status: BLOCKED — permission denied on `/Users/pianomanuel/OneDrive` via device file API.**

The Mac's OneDrive sync folder is walled off from `device.invoke` / `files.list` ("Manage file access and blocked folders in Muse Settings → File system access"). No database search was possible there.

**Needs:** browser route (onedrive.com via live browser task) or the Captain granting OneDrive folder access in the Mac's Muse file-access settings.

---

## Totals

| Location | Files | Bytes | Human |
|----------|-------|-------|-------|
| Workspace (live, excl. `.jarvis`) | 171 | 168,112,128 | ~160.3 MB |
| Workspace (`.jarvis` archive mirrors) | 73 | 747,995,136 | ~713.3 MB |
| Mac Documents/Desktop | 6 | 322,480,176 | ~307.5 MB |
| OneDrive | — | — | BLOCKED |
| **Accessible total** | **250** | **1,238,587,440** | **~1.15 GB** |

**Dedupe opportunities flagged:**
1. `.jarvis/mac-archive-pull` holds 3+ stale copies of the Mac MainDB databases — superseded by the live Mac versions.
2. `files_main copy 2.db` (67 MB) in the archive — likely a manual copy, verify then remove.
3. Game-data (56 files) and goals (50 files) in the workspace may contain per-goal/per-game duplicates — needs review.

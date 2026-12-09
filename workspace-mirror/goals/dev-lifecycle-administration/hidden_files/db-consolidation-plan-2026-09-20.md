# Database Consolidation Plan — 2026-09-20 (read-only groundwork)

Prepared 2026-09-20 ~2:10 PM EDT. **No database was modified.** Everything below is
inventory + proposal only. The attach target is Robert's call (marked TBD).

## Headline numbers

- **94 SQLite databases** under `~/workspace/`
- **Total size: ~7.3 MB** (7,491,584 bytes) — the largest is `cards.sqlite3` (876 KB) and
  the hub contacts DB (1,096 KB)
- **`PRAGMA integrity_check`: ok on all 94.** Zero corruption found.
- WAL companions exist for the two active ts-spaces `app.db` files (app-managed; not touched).

## Consolidation verdict (high level)

| Group | Count | Verdict |
|---|---|---|
| App-managed artifact DBs (private-web-app, amble, amble harness probe) | 3 | **STAY SEPARATE** — owned by their apps' builder interface; Drizzle-managed; per AGENTS.md rule read only via artifact inspect |
| PHI / real-health DBs (`phi/phi.sqlite3`, `health/hospital-records*.sqlite3`) | 3 | **STAY SEPARATE, isolated** — never merged into a general store |
| Live contacts hub (`pianomanuel-hub/contacts`, `calendar`, `inbox`, `photos`, `catalog`) | 5 | **STAY SEPARATE** — contacts are PROTECTED; sync-loss unresolved; no merge/delete/restore authorized |
| Append-only audit (`game-data/audit/audit.sqlite3`) | 1 | **STAY SEPARATE** (or merge only as a trigger-protected append-only table with triggers recreated) |
| Encrypted contact backups (`.tar.enc` in `~/workspace/backups/`) | n/a | **Out of scope** — encrypted, stay as-is; never opened or merged |
| Trunk infra DBs (`finances`, `intake`, `file_transfers`, `tx_journal`, `docs`) | 5 | Mergeable into one `trunk_infra.sqlite3` with namespaced tables |
| Care/ops game-data DBs (`care-circle`, `caretaker`, `check-ins`, `church-spiritual-awareness`, `comps`, `emergency-responders`, `employees`, `financial-check`, `fund`, `hipaa-compliance`, `home-safety`, `medicare-home-health`, `organ-donation-end-of-life`, `submissions`, `treasury`, `alias`) | 16 | Mergeable into one `ops.sqlite3` with namespaced tables |
| Social (`social-two-way/social_master` + 5 per-platform + outreach-staging) | 7 | `social_master` already consolidates; per-platform mirrors are builder-owned — retire only through the builder |
| Friends cards (`game-data/cards/cards.sqlite3`, 3,504 cards) | 1 | Mergeable as `friends_cards` table (never into live contacts) |
| Monopoly Level 2 board DBs (card-01..40 + work-streams) | 41 | Mergeable into one `monopoly_level2.sqlite3` (cards table keyed by card_no) |
| Photos control (photo_backup, photo_graph, photo_metadata) | 3 | Mergeable into one `photos.sqlite3` |
| Scripts knowledge (learnings, scripts, test_suite) | 3 | Mergeable into one `knowledge.sqlite3` |
| Goal/project DBs (personal-memories, apple-maintenance, pdf-catalog, ai-assistant, control-plane catalog) | 5 | Mergeable into one `goals.sqlite3` (control-plane as the registry table) |
| Music library (sheet_music) | 1 | Mergeable (media namespace) |

**Proposed unified core:** 4 DBs max after merge — `trunk_infra.sqlite3`, `ops.sqlite3`,
`monopoly_level2.sqlite3`, `media_knowledge.sqlite3` (photos + scripts + sheet_music +
goals DBs) — while `phi`, `health`, `contacts hub`, `audit`, and the 3 app DBs stay
isolated. Every merged table gets a `source_db` provenance column; each source DB's
`meta` table rows are preserved as rows in a `meta_<source>` table so builder notes,
rules, and copyright lines survive.

## Schema approach (high level)

- One unified DB per merge group; tables namespaced by origin
  (e.g. `checkins_people`, `hipaa_policies`, `fund_funds`, `monopoly_cards`).
- Preserve each source `meta` table as data (provenance + standing rules live there).
- Re-apply CHECK constraints that encode policy (e.g. `phi`'s `data_class` CHECK;
  finances' "amounts NULL until Robert provides" rule becomes a CHECK/documented constraint).
- Migration order: (1) fresh encrypted full backup, (2) copy-based migration into NEW
  files only (never in-place), (3) row-count reconciliation per table against this
  inventory, (4) per-group integrity_check, (5) apps re-pointed one group at a time,
  (6) old files archived to a dated snapshot dir, never deleted outright.
- The 41 Monopoly card DBs merge trivially: identical schemas (`card` + `meta`);
  work-streams becomes a `work_streams` table.

## Special constraints found (honored, not changed)

- `phi.sqlite3`: `policy.no_real_phi=1`, `policy.audit_append_only=1`, data_class
  `SYNTHETIC|REAL (CHECK-enforced)`; keys held by Robert; clinical_status `DEMO ONLY`;
  patients/encounters/consents tables hold the 28/60/25 BOGUS rows; never merge real PHI.
- `audit.sqlite3`: triggers block UPDATE/DELETE on `audit_events`; corrections are new rows.
- `finances.sqlite3`: "Never invent financial figures; amounts stay NULL until Robert provides them."
- `hospital-records*.sqlite3`: real health timeline (15 rows) — isolated; the `-backup-2026-09-18` copy
  is a point-in-time snapshot, keep as-is.
- `pianomanuel-hub/contacts.sqlite3`: 3,071 contacts — PROTECTED. Christopher Snyder duplicate pair
  protected; sync-loss discrepancy unresolved; no merge/delete/restore authorized.
- `game-data/cards/cards.sqlite3`: 3,504 friends cards built read-only from social_master —
  never imported into live contacts (standing rule).
- `treasury.sqlite3`: Monopoly bank DB, copyright `(C) 2026 Joseph Robert Manuel, IV. Never for sale.`
- `private-web-app/app.db` + `amble/app.db`: managed by their apps (AGENTS.md house rule);
  read only via artifact inspect, changed only through the app's own actions.

## Attach-to-website assessment

- **The private full-stack web app (slug `private-web-app`) exists locally and is the real
  attach candidate.** Its DB touchpoints today (Drizzle migrations 0001–0005): `users`,
  `sessions`, `auth_pathways`, `phone_login_settings`, `audit_events`, `security_logs`,
  `bugs`, `document_packages`, `package_bundles`, `package_bundle_items`, `resources`,
  `backup_snapshots`. Per its DATA-PLAN: no external data sources; uploads go to owned
  blob storage; phone numbers masked; passwords/secrets/OAuth tokens never stored.
  Currently 1 user row, 1 session row, 2 audit rows, 3 auth pathways.
- **Attaching a consolidated DB to it would require:** (a) Robert's pick of which
  namespaces actually need to be queryable from the site (e.g. audit log read-only,
  memories, memories stream — NOT raw contacts/PHI), (b) new Drizzle migrations adding
  those tables with namespaced names, (c) one-shot import scripts from the merged DBs,
  (d) an encryption/access boundary decision for anything personal — the app's current
  posture is explicitly "no PII beyond masked phone", so contact/PHI attach needs his
  explicit decision, never a default.
- **The static site (ManuelOps repo `site/`, i.e. the pianomanuel.com pages) has no
  database.** Plainly: it is static HTML; there is nothing to attach there. Any "website
  database" implies a host with a runtime — the private-web-app or a new service —
  and that choice is Robert's call. **Attach target: TBD.**

## What's missing before any consolidation can safely run

1. **Attach target + scope** — Robert's call: which app/service gets the consolidated DB,
   and which namespaces it may read (contacts/PHI need an explicit yes; default is no).
2. **Fresh end-to-end encrypted full backup** — last recorded full backup was Sep 19 ~16:42 UTC;
   a new one must precede any merge (standing rule: backup prior to major changes).
3. **Robert's explicit tap on the merge plan** — destructive/irreversible-adjacent work
   requires his plan approval (standing rule); nothing merges on my authority alone.
4. **Contacts-loss resolution** — the iPhone/iPad sync discrepancy is unresolved; the
   contacts hub stays untouched until he resolves it.
5. **Builder-owned DBs** — `social-two-way` and the ts-spaces apps change only through
   their own builders; plan covers them, execution routes through them.

## Full inventory (read-only scan 2026-09-20)

Format: path (relative to ~/workspace) | size | integrity | tables with row counts.
All 94 rows read with `sqlite3` in read-only mode; nothing written.

| path | size | integrity | tables (row counts) |
|---|---|---|---|
| `Root/All my Files Robert/photos-control/photo_backup.sqlite3` | 24.0 KB | ok | backup_runs(1); photos(0) |
| `Root/All my Files Robert/photos-control/photo_graph.sqlite3` | 48.0 KB | ok | photo_links(0); photo_security(0); places(1); photo_places(0); photo_contacts(0); record_links(1) |
| `Root/All my Files Robert/photos-control/photo_metadata.sqlite3` | 36.0 KB | ok | metadata_reads(0); tags(1); photo_tags(0); tag_policy(1); tag_runs(2) |
| `ai-assistant/ai.sqlite3` | 28.0 KB | ok | help_topics(16); chat_logs(0); cards(1) |
| `control-plane/control.sqlite3` | 48.0 KB | ok | databases(57); meta(3) |
| `game-data/alias/alias.sqlite3` | 20.0 KB | ok | aliases(10); meta(5) |
| `game-data/audit/audit.sqlite3` | 32.0 KB | ok | audit_events(13); meta(5) |
| `game-data/cards/cards.sqlite3` | 876.0 KB | ok | card(3504); meta(6) |
| `game-data/care-circle/care_circle.sqlite3` | 16.0 KB | ok | circle_contacts(0); meta(4) |
| `game-data/caretaker/caretaker.sqlite3` | 52.0 KB | ok | care_principles(8); interaction_scripts(7); routines(3); robot_notes(6); identity_card(4); meta(5) |
| `game-data/check-ins/check_ins.sqlite3` | 20.0 KB | ok | people(0); checkin_log(0); meta(5) |
| `game-data/church-spiritual-awareness/church-spiritual-awareness.sqlite3` | 32.0 KB | ok | meta(8); themes(11); figures(4); reflections(11) |
| `game-data/comps/comps.sqlite3` | 32.0 KB | ok | comps(15); meta(5) |
| `game-data/docs/docs.sqlite3` | 20.0 KB | ok | entries(22); xrefs(36); meta(3) |
| `game-data/emergency-responders/emergency_responders.sqlite3` | 16.0 KB | ok | responders(7); meta(4) |
| `game-data/employees/employees.sqlite3` | 32.0 KB | ok | departments(2); teams(1); positions(13); employees(0); meta(6) |
| `game-data/file_transfers/file_transfers.sqlite3` | 16.0 KB | ok | files(0); meta(3) |
| `game-data/finances/finances.sqlite3` | 24.0 KB | ok | accounts(0); transactions(0); budgets(0); meta(3) |
| `game-data/financial-check/financial_check.sqlite3` | 28.0 KB | ok | check_questions(8); check_sessions(0); check_responses(0); meta(4) |
| `game-data/fund/fund.sqlite3` | 24.0 KB | ok | funds(1); allocations(0); contributions(0); meta(3) |
| `game-data/hipaa-compliance/hipaa_compliance.sqlite3` | 44.0 KB | ok | policies(10); training_records(0); baa_vendors(0); risk_assessments(0); incident_log(0); audit_summaries(1); meta(6) |
| `game-data/home-safety/home_safety.sqlite3` | 16.0 KB | ok | equipment_items(15); meta(4) |
| `game-data/intake/intake.sqlite3` | 20.0 KB | ok | pending_writes(0); validation_errors(0); meta(3) |
| `game-data/medicare-home-health/medicare_home_health.sqlite3` | 16.0 KB | ok | providers(6); meta(4) |
| `game-data/organ-donation-end-of-life/organ_donation_end_of_life.sqlite3` | 24.0 KB | ok | resources(5); donor_registration(0); advance_documents(0); meta(4) |
| `game-data/phi/phi.sqlite3` | 52.0 KB | ok | audit_log(5); meta(8); patients(28); encounters(60); consents(25); focus_group_roster(0) |
| `game-data/submissions/submissions.sqlite3` | 24.0 KB | ok | submissions(0); uploads(0); deletion_log(0); meta(5) |
| `game-data/treasury/treasury.sqlite3` | 28.0 KB | ok | meta(7); design_laws(6); accounts(4); ledger(5) |
| `game-data/tx_journal/tx_journal.sqlite3` | 16.0 KB | ok | tx(0); meta(3) |
| `goals/dev-lifecycle-administration/files/alpha-single-entry/personal-memories.sqlite3` | 20.0 KB | ok | memories(5) |
| `goals/dev-lifecycle-administration/files/apple-maintenance/apple-maintenance.sqlite3` | 24.0 KB | ok | devices(3); apple_ids(1); services(3); maintenance_tasks(6); maintenance_log(6) |
| `goals/dev-lifecycle-administration/files/pdf-catalog/pdf-catalog.sqlite3` | 32.0 KB | ok | sources(3); pdfs(16) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-01-deploy.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-02-sunrise.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-03-standup.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-04-sunset.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-05-seed-money.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-06-vm-tst-backup.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-07-github.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-08-sprint.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-09-jira.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-10-confluence.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-11-merge-conflict.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-12-google-drive.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-13-encryption.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-14-onedrive.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-15-icloud.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-16-vm-tst-mirrors.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-17-azure-east.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-18-standup.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-19-azure-west.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-20-azure-central.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-21-uptime.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-22-piano.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-23-sprint.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-24-gloria-2201.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-25-studio.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-26-vm-tst-integr.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-27-iphone.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-28-ipad.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-29-backups.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-30-mac.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-31-the-detour.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-32-pianomanuel-com.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-33-manuelops.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-34-standup.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-35-beta-1-02.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-36-vm-tst-site.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-37-sprint.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-38-the-vault.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-39-the-harvest.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/card-40-the-cloud.sqlite3` | 16.0 KB | ok | card(1); meta(2) |
| `goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/databases/work-streams.sqlite3` | 12.0 KB | ok | cards(16) |
| `health/hospital-records-backup-2026-09-18.sqlite3` | 32.0 KB | ok | health_timeline(15); conditions(0); medications(0); visits(1); metrics_summary(7) |
| `health/hospital-records.sqlite3` | 36.0 KB | ok | health_timeline(15); conditions(0); medications(0); visits(1); metrics_summary(7); records_requests(5) |
| `music-library/sheet_music.sqlite3` | 28.0 KB | ok | scores(0); import_runs(2) |
| `pianomanuel-hub/calendar/calendar.sqlite3` | 100.0 KB | ok | events(115); sync_state(6) |
| `pianomanuel-hub/catalog/catalog.sqlite3` | 28.0 KB | ok | meta(3); sources(6); source_tables(8) |
| `pianomanuel-hub/contacts/contacts.sqlite3` | 1096.0 KB | ok | contacts(3071); contact_emails(1126); contact_phones(827); sync_state(5) |
| `pianomanuel-hub/inbox/inbox.sqlite3` | 316.0 KB | ok | messages(507); sync_state(4) |
| `pianomanuel-hub/photos/photos.sqlite3` | 48.0 KB | ok | albums(4); assets(4); sync_state(4); sync_runs(2) |
| `scripts-knowledge/learnings.sqlite3` | 24.0 KB | ok | learnings(30); meta(2) |
| `scripts-knowledge/scripts.sqlite3` | 44.0 KB | ok | scripts(42); meta(3) |
| `scripts-knowledge/test_suite.sqlite3` | 16.0 KB | ok | tests(11); meta(1) |
| `social-two-way/db-per-platform/facebook.sqlite3` | 756.0 KB | ok | platforms(1); accounts(1); profiles(0); social_graph(1958); posts(0); capabilities(7); sync_runs(7); follow_targets(1958) |
| `social-two-way/db-per-platform/instagram.sqlite3` | 292.0 KB | ok | platforms(1); accounts(1); profiles(1); social_graph(620); posts(50); capabilities(9); sync_runs(12); follow_targets(620) |
| `social-two-way/db-per-platform/soundcloud.sqlite3` | 60.0 KB | ok | platforms(1); accounts(1); profiles(1); social_graph(0); posts(0); capabilities(1); sync_runs(3); follow_targets(0) |
| `social-two-way/db-per-platform/threads.sqlite3` | 388.0 KB | ok | platforms(1); accounts(1); profiles(1); social_graph(926); posts(5); capabilities(6); sync_runs(11); follow_targets(926) |
| `social-two-way/db-per-platform/tiktok.sqlite3` | 60.0 KB | ok | platforms(1); accounts(1); profiles(1); social_graph(0); posts(3); capabilities(1); sync_runs(3); follow_targets(0) |
| `social-two-way/outreach-staging.sqlite3` | 28.0 KB | ok | candidates(3); stage_gates(4); send_log(0); exclusions(18) |
| `social-two-way/social_master.sqlite3` | 1328.0 KB | ok | platforms(5); accounts(5); profiles(4); social_graph(3504); posts(58); capabilities(20); sync_runs(32); follow_targets(3504) |
| `ts-spaces/amble/.harness/probe-ui/databases/94494513-29fd-4082-b769-9c80269b2009/app.db` | 44.0 KB | ok | __drizzle_migrations(3); source_snapshots(4); sqa_notes(1); release_state(1); memories(0) |
| `ts-spaces/amble/app.db` | 48.0 KB | ok | __drizzle_migrations(3); source_snapshots(4); sqa_notes(0); release_state(1); memories(0) |
| `ts-spaces/private-web-app/app.db` | 152.0 KB | ok | __drizzle_migrations(5); users(1); sessions(1); resources(0); backup_snapshots(0); audit_events(2); security_logs(0); bugs(0); document_packages(0); package_bundles(0); package_bundle_items(0); auth_pathways(3); phone_login_settings(0) |

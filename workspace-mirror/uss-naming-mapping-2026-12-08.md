# Top-Level Directory Mapping — All-Caps USS- Naming Proposal

**Date:** 2026-12-08 · **Scope:** `~/workspace` top level only · **Status:** READ-ONLY mapping — nothing renamed, moved, deleted, or created by this work. For Robert's tap.
**Totals:** 210 top-level directories, ~123 GB total (`du -sh .` = 123G). No directory currently uses an all-caps `USS-` name. The only existing `uss-` prefix is lowercase `uss-surrender-bridge`.

## Proposed scheme

**`USS-` + existing name uppercased, hyphens and date suffixes kept** (e.g. `ship-site` → `USS-SHIP-SITE`).
This is reversible, unique, and cannot collide with a Jira issue key: Jira keys are `USS-` + digits (`USS-1858`), proposed names are `USS-` + letters.

**Open question for Robert (scheme ambiguity):** the order could also mean `USS-<issue number>` per directory (e.g. `USS-1858`). No directory has an assigned issue number today, so that reading would require minting one Jira ticket per directory first. This proposal uses reading (A) descriptive all-caps slugs. If he wants (B) numeric issue keys, the table below still works as the inventory to attach numbers to.

## Rename candidates — USS project work product only (69 dirs)

Only Eve-created ship/bridge/site/build/staging/import/export/mirror/keeper/sprint/CI/Jira-output directories are proposed. Everything personal, system, or live-data is excluded (see Do-Not-Rename list).

| # | Current directory | Size | Proposed all-caps USS- name | Reason |
|---|---|---|---|---|
| 1 | ship-site | 17M | USS-SHIP-SITE | Ship site build (assets/bridge/comms/decks) |
| 2 | ship-build | 3.0M | USS-SHIP-BUILD | Ship page-build scripts |
| 3 | ship-world | 1.5M | USS-SHIP-WORLD | Ship world content (captains-log, secret-room) |
| 4 | ship-index | 28K | USS-SHIP-INDEX | Ship memory index |
| 5 | ship-inventory | 184K | USS-SHIP-INVENTORY | Ship rooms inventory ⚠️ contains dated .db snapshot — verify no live reader first |
| 6 | ship-log | 8K | USS-SHIP-LOG | Ship's log (SHIPS-LOG.md) |
| 7 | ship-logs | 4K | USS-SHIP-LOGS | Captain's-log backups — distinct from ship-log, keep both |
| 8 | ship-layout-v1 | 713M | USS-SHIP-LAYOUT-V1 | Ship layout v1 (TTS + Main Hold) ⚠️ contains its own RENAME-MAP.csv — update after rename |
| 9 | three-page-site | 119M | USS-THREE-PAGE-SITE | The live three-page site build (Home/Bridge/Listen) |
| 10 | bridge-site | 16M | USS-BRIDGE-SITE | Bridge site build |
| 11 | bridge-new | 120K | USS-BRIDGE-NEW | Bridge rebuild work |
| 12 | bridge-alpha | 20K | USS-BRIDGE-ALPHA | Bridge alpha UI tests |
| 13 | bridge-site-preview | 16M | USS-BRIDGE-SITE-PREVIEW | Bridge preview build |
| 14 | fury-build | 100K | USS-FURY-BUILD | Fury build (BRIDGE/COMMS/ENGINEERING/QUARTERS) |
| 15 | mirror-three | 9.9M | USS-MIRROR-THREE | Mirror Three work |
| 16 | uss-surrender-bridge | 20K | USS-SURRENDER-BRIDGE | Only existing uss- prefix — case fix only |
| 17 | starship-start-page | 320K | USS-STARSHIP-START-PAGE | Starship start page |
| 18 | light-door-site | 132K | USS-LIGHT-DOOR-SITE | Light-door site |
| 19 | revelation-site | 360K | USS-REVELATION-SITE | Revelation site |
| 20 | revelation-site-test | 4K | USS-REVELATION-SITE-TEST | Revelation site test stub |
| 21 | comms-site | 12K | USS-COMMS-SITE | Comms site |
| 22 | ani-site | 12K | USS-ANI-SITE | Ani site |
| 23 | anime-eve | 16K | USS-ANIME-EVE | Anime Eve research |
| 24 | eve-bot | 16K | USS-EVE-BOT | Eve bot spec |
| 25 | eve-self | 56K | USS-EVE-SELF | Eve self (live-eve.html, identity, memory) |
| 26 | ask-eve-patch-2026-12-02 | 640K | USS-ASK-EVE-PATCH-2026-12-02 | Ask Eve patch (Dec 2) |
| 27 | tts-player | 883M | USS-TTS-PLAYER | TTS player build |
| 28 | patient-beta-build | 60K | USS-PATIENT-BETA-BUILD | Patient beta build |
| 29 | patient-ui-brief | 8K | USS-PATIENT-UI-BRIEF | Patient UI brief |
| 30 | patient-guidance | 20K | USS-PATIENT-GUIDANCE | Patient guidance (today page) |
| 31 | nimitz-fury-naming | 16M | USS-NIMITZ-FURY-NAMING | Ship naming/crew docs (incl. live .db files — rename dir only, DBs untouched) |
| 32 | ship-export-staging-2026-11-27 | 39M | USS-SHIP-EXPORT-STAGING-2026-11-27 | Ship export staging (Nov 27) |
| 33 | ship-import-staging-2026-11-29 | 508K | USS-SHIP-IMPORT-STAGING-2026-11-29 | Ship import staging (Nov 29) |
| 34 | ship-import-staging-stories-2026-12-01 | 1.4M | USS-SHIP-IMPORT-STAGING-STORIES-2026-12-01 | Stories import staging (Dec 1) |
| 35 | ship-import-staging-tts-i-surrender-2026-11-29 | 816K | USS-SHIP-IMPORT-STAGING-TTS-I-SURRENDER-2026-11-29 | TTS / I Surrender import staging (Nov 29) |
| 36 | populate-2026-12-08-staging | 5.1M | USS-POPULATE-2026-12-08-STAGING | Today's populate staging (Dec 8) |
| 37 | build-staging | 296K | USS-BUILD-STAGING | Build staging (uss-nimitz-fury) |
| 38 | builds | 216K | USS-BUILDS | Builds output |
| 39 | staging | 45M | USS-STAGING | General staging |
| 40 | import-pipeline | 32M | USS-IMPORT-PIPELINE | Import pipeline |
| 41 | imports | 30M | USS-IMPORTS | General imports |
| 42 | dropbox-import-2026-11-27 | 16K | USS-DROPBOX-IMPORT-2026-11-27 | Dropbox import (Nov 27) |
| 43 | drive-import-2026-11-16 | 26M | USS-DRIVE-IMPORT-2026-11-16 | Drive import (Nov 16) |
| 44 | drive-reindex-2026-11-22 | 764K | USS-DRIVE-REINDEX-2026-11-22 | Drive reindex (Nov 22) |
| 45 | drive-reindex-2026-11-26 | 760K | USS-DRIVE-REINDEX-2026-11-26 | Drive reindex (Nov 26) |
| 46 | drive-verify-2026-11-16 | 8K | USS-DRIVE-VERIFY-2026-11-16 | Drive verify (Nov 16) |
| 47 | icloud-phase2 | 3.3M | USS-ICLOUD-PHASE2 | iCloud phase 2 |
| 48 | onedrive-structure | 16K | USS-ONEDRIVE-STRUCTURE | OneDrive structure plan |
| 49 | keeper-publish-push-manifests | 1.3M | USS-KEEPER-PUBLISH-PUSH-MANIFESTS | Keeper publish chunk manifests ⚠️ *.paths files list full paths — regenerate after any rename |
| 50 | keeper-verify-2026-11-18 | 80M | USS-KEEPER-VERIFY-2026-11-18 | Keeper verify (Nov 18) |
| 51 | merge-all-manifests | 384K | USS-MERGE-ALL-MANIFESTS | Merge-all chunk manifests ⚠️ *.paths files list full paths — regenerate after any rename |
| 52 | mirror-push-2026-11-18 | 56K | USS-MIRROR-PUSH-2026-11-18 | Mirror push (Nov 18) |
| 53 | ship-audit-fix-manifests | 48K | USS-SHIP-AUDIT-FIX-MANIFESTS | Ship audit fix manifests ⚠️ *.paths files list full paths — regenerate after any rename |
| 54 | trunk-push | 8K | USS-TRUNK-PUSH | Trunk push |
| 55 | jira-exports | 1.5M | USS-JIRA-EXPORTS | Jira exports ⚠️ contains dated .db exports (snapshots, not live serving DBs) |
| 56 | jira-triage | 120K | USS-JIRA-TRIAGE | Jira triage |
| 57 | jira-github-move | 0 | USS-JIRA-GITHUB-MOVE | Jira→GitHub move (empty dir) |
| 58 | jira-automation-switch | 4K | USS-JIRA-AUTOMATION-SWITCH | Jira automation switch |
| 59 | ci-reports | 48K | USS-CI-REPORTS | CI reports |
| 60 | ci-swimlanes | 12K | USS-CI-SWIMLANES | CI swimlanes |
| 61 | sprint-ci | 24K | USS-SPRINT-CI | Sprint CI |
| 62 | sprint-cycle | 296K | USS-SPRINT-CYCLE | Sprint cycle ⚠️ contains dated sprint .sqlite3 snapshots |
| 63 | sprint-plans | 36K | USS-SPRINT-PLANS | Sprint plans |
| 64 | parallel-sprint | 84K | USS-PARALLEL-SPRINT | Parallel sprint |
| 65 | standup | 104K | USS-STANDUP | Standup ⚠️ contains standup.sqlite3 snapshot |
| 66 | qa | 28K | USS-QA | QA / link tests |
| 67 | test-user-program | 108K | USS-TEST-USER-PROGRAM | Test user program |
| 68 | zephyr-test-cases | 72K | USS-ZEPHYR-TEST-CASES | Zephyr test cases |
| 69 | build-drives | 4K | USS-BUILD-DRIVES | Build drives routing note |

(69 rows — the count grew as borderline build dirs were included; all are USS work product.)

## Must NOT be renamed

**Giant / backup / mirror stores (renaming breaks mirrors, restores, and paths):**
- `backups/` — 56G. Main backup store.
- `space-versions/` — 22G. Versioned space store.
- `ts-spaces/` — 6.0G. Tailscale/TS spaces mirror target.
- `combined/` — 4.7G. Combined DB build (incl. `combined-2026-11-26-v3.db` live DB).
- `photos/` — 4.5G, `photos-all/` — photo stores (iCloud Photos is canonical; these are mirrors).
- `backup-mirror/` — 687M, `backup-chain/` — mirror/backup chain.
- `mac-home-mirror/` — 561M. Mac home mirror target.
- `file-versions/` — 3.3M. Version store.
- `space_data/` — 57M, `spaces/` — empty, `space-inspections/` — space stores.

**Live databases / DB systems of record (renaming breaks live readers):**
- `master-db/` — 5.7M, holds `master-2026-11-22.db` (the master DB).
- `data/` — 16M, holds live `ship-data.db` + `starship-public.db`.
- `site-database/` — 2.5M, holds `site.db`.
- `ship-db/` — 96K, catalog/index DB inputs.
- `control-plane/` — holds `control.sqlite3`. `scripts-knowledge/` — holds live `.sqlite3` files. `social-two-way/` — holds live `social_master.sqlite3`.

**System / toolchain (renaming breaks the runtime):**
- `swift/` — 3.2G Swift toolchain install (per TOOLS.md). `agents/` — agent runtime state. `.hatch-browser/` (101k files, browser state), `.jarvis/`, `.scratch/`, `.venvs/`, `.content-migrations/`, `cron.d/`, `custom-connectors/`, `custom-skills/`, `scripts/`, `system/`, `sso-demo/`, `provisioning/`, `security/`, `scheduler/` (empty), `quarantine/` (empty).
- `Root/`, `SANDBOX/` — top-level containers, not builds. `trunk-push` is in the rename table; `TRUNK.md` (file, not dir) is untouched.

**User-private / personal (not USS ship work product — USS- prefix would mislabel them):**
- `your_files/` — 1.3G private user uploads/deliverables. `user/` — 583M user store. `goals/` — 360M (goal workspaces incl. `hidden_files/`). `hidden_files/`.
- `photos/` (above), `music/`, `music-library/`, `music-workflows/`, `bookmarks/` (3,107-link clean file lives here), `contacts-*` (9 dirs: contacts-backup/build/cleanup/dedupe/enrichment/fix/inventory/replace + contacts-2026-09-18 variants — PII working dirs, dedupe scripts reference them), `health/`, `health-data/`, `health-research/`, `doctor-letter/`, `bible-study/`, `jim-radant/`, `life-resume/`, `life-timeline-brand/`, `memories/`, `memory/`, `business/`, `grants/`, `investor-package/`, `private-*` (private-books-5, private-dev, private-room, private-room-mac), `profile-images/`, `email/`, `email-cleanup-2026-12-08/`, `gmail-unsubscribe/`, `muse-mail/`, `feed/`, `social/`, `socialdb-stage/`, `shopping/`, `browser_downloads/`, `browser_products/`, `game-data/`, `avatars/`, `imagine_media/`, `visual_grounding/`, `voices/`, `voice/`, `quotes-book/`, `research_notes/`, `resume-dynamic/`, `help-docs/`, `templates/`.

**Deferred — created work, but not clearly USS ship product (needs Robert's pick before any rename):**
- `manuelops/`, `ios-app/`, `native/`, `webapp/`, `ai/`, `ai-assistant/`, `ai_cross/`, `automation/`, `control-plane/`, `crew-console/`, `dark-meridian/`, `demo-video/`, `dev-handoff/`, `device-inventory/`, `drawing/`, `fda/`, `feature-request/` (empty), `levels-2-3/`, `midnight-mission/`, `mission500/`, `modular-learning-llm/`, `nodes/`, `objectives/`, `onboarding_tour/`, `own-vm/`, `pipes/`, `plans/`, `proactivity/`, `release-docs/`, `remarkable-art/`, `sillytavern/`, `janitor-ai/`, `sentinel-design/`, `sequence/`, `shared-ideas/`, `strategy/`, `teasers/`, `two-trees/`, `confluence-catalog/`, `confluence-rework/`, `database-aggregate/`, `import-pipeline/` (in rename table — see #40), `ebooks` n/a. `spaces/`, `scheduler/`, `quarantine/`, `jira-github-move/` are empty (0 bytes) — delete candidates, not renames.

## Collisions / ambiguities

- **No collisions:** verified no two top-level directories differ only by case (`ls | tr A-Z a-z | uniq -d` = empty), so uppercasing every proposed name is collision-free.
- **Near-collisions (distinct, both kept):** `ship-log` vs `ship-logs` → `USS-SHIP-LOG` vs `USS-SHIP-LOGS`; `bridge-site` vs `bridge-site-preview`; `drive-reindex-2026-11-22` vs `-2026-11-26`; the three `ship-import-staging-*` dirs (distinguished by date/topic suffix). `ship-logs/` (4K) vs `ship-log/` (8K) look like a possible accidental duplicate pair — worth confirming with Robert whether one is redundant before renaming either.
- **No Jira-key collision:** proposed names are `USS-` + letters; Jira keys are `USS-` + digits, so no proposed name can ever equal a `USS-XXXX` issue key.
- **Scheme ambiguity (main one):** descriptive slugs (this proposal) vs numeric issue keys (`USS-1858`). Needs Robert's tap. If numeric, each directory needs a ticket minted first.
- **Scope ambiguity:** "created directories" was read as Eve-created USS ship work product (69 dirs). A broader reading (every Eve-created dir, incl. contacts/health/personal) would add ~60 more dirs — not proposed here; those are listed under Do-Not-Rename / Deferred instead.
- **Hardcoded-path breakage if any rename proceeds:** keeper/manifest `*.paths` files list full `~/workspace/...` paths (`keeper-publish-push-manifests/`, `merge-all-manifests/`, `ship-audit-fix-manifests/`); `ship-layout-v1/RENAME-MAP.csv` maps old→new paths; scripts and memory snapshots reference `workspace/ship-site`, `workspace/bridge-site`, `workspace/three-page-site`; cron jobs and Confluence docs may too. Any rename must be paired with a path sweep + manifest regeneration, and `RENAME-MAP.csv` should be updated, not orphaned.

## Largest directories (for scale)

| Directory | Size | Verdict |
|---|---|---|
| backups/ | 56G | DO NOT RENAME |
| space-versions/ | 22G | DO NOT RENAME |
| ts-spaces/ | 6.0G | DO NOT RENAME |
| combined/ | 4.7G | DO NOT RENAME (live DB) |
| photos/ | 4.5G | DO NOT RENAME |
| swift/ | 3.2G | DO NOT RENAME (toolchain) |
| your_files/ | 1.3G | DO NOT RENAME (private) |
| tts-player/ | 883M | Rename candidate (#27) |
| tts/ | 850M | DO NOT RENAME — live TTS audio store, not a build dir |
| ship-layout-v1/ | 713M | Rename candidate (#8, with RENAME-MAP caveat) |
| backup-mirror/ | 687M | DO NOT RENAME |
| user/ | 583M | DO NOT RENAME |
| mac-home-mirror/ | 561M | DO NOT RENAME |
| goals/ | 360M | DO NOT RENAME |

**Nothing was renamed, moved, deleted, or created by this mapping work except this file.** Full size list saved at `/tmp/sizes.txt` (ephemeral) and top-level list at `/tmp/topdirs.txt`.

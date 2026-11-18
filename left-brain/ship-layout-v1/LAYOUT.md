# Ship Layout v1 — The Two-Top-Folder Rule (PILOT)

*Ordered by the Captain, Oct 20, 2026. Piloted in staging at
`~/workspace/ship-layout-v1/` — **nothing has been moved out of its current
home and nothing has been deleted.** This document is the spec, the map, and
the pilot test record.*

## The rule

The ship's storage has exactly **two main top folders**:

1. **`01-TTS/`** — all TTS audio work: compiled renders, audiobooks, scripts, research.
2. **`02-Main-Hold/`** — everything that is not TTS: documents, bookmarks,
   stories, imports, goals data, memory exports, project work — the ship's main hold.

Backups stay **protected (encrypted), redundancy cleaned, with at least
triple coverage** for the critical set — audited separately in
[BACKUP-AUDIT.md](sandbox://workspace/ship-layout-v1/BACKUP-AUDIT.md).

Prefixes `01-` / `02-` keep the two folders sorted at the top of any listing
and make the rule self-evident to any future reader.

## Pilot structure (as built and tested, Oct 20, 2026)

```
ship-layout-v1/
├── 01-TTS/
│   └── TTS-MANIFEST.md          ← what WOULD live here (46 files, ~231 MB); audio NOT copied yet
└── 02-Main-Hold/
    └── Bookmarks/
        ├── bookmarks-master-2026-10-20-v1.json   (1,975 records, 1,855,416 B)
        └── bookmarks-master-2026-10-20-v1.html   (311,997 B)
```

The bookmarks master was chosen as the pilot cargo: small, freshly cleaned,
and already mirrored to Drive — a safe first test of the copy-and-verify path.

## Naming & versioning rules (binding on the layout)

- **Dated, numbered versions — no silent overwrites** (Captain's versioning
  rule, Oct 20, 2026; PMC-834 amendment). A revised file ships as
  `name-YYYY-MM-DD-v2.ext` beside v1; the old version is retired only on the
  Captain's explicit tap.
- Every change is attributable (who/what/when) and reversible to the prior version.
- Archives keep the house pattern: `name-YYYY-MM-DDTHHMMZ.tar[.gz].enc`.
- One canonical copy per document inside the layout; duplicates by design
  live only in the backup vault, never as working files.

## The map — where every current top-level workspace area goes

Measured Oct 20, 2026. Workspace total ≈ 74 GB, of which `backups/` alone is 65.4 GB.

### → `01-TTS/`
| Current area | Size | Notes |
|---|---|---|
| `tts/` | 231 MB | The TTS tree itself — see TTS-MANIFEST.md (46 files) |
| `tts-speed-test/` | 0.6 MB | Render speed tests |
| `ts-spaces/` | 1.16 GB | Name indicates TTS working space; contents not audited this pass — confirm before slotting |

### → `02-Main-Hold/`
| Current area | Size | Proposed sub-home |
|---|---|---|
| `backups/` | 65.4 GB | `02-Main-Hold/Backups-Vault/` — the vault; see BACKUP-AUDIT.md |
| `your_files/` | 721 MB | `02-Main-Hold/Documents/` — the Captain's deliverables (720 MB, 334 files) |
| `goals/` | 350 MB | `02-Main-Hold/Goals/` (681 files; goal workspaces + their crons) |
| `user/` | 339 MB | `02-Main-Hold/Documents/User-Library/` (media library, handed-over files) |
| `mac-home-mirror/` | 561 MB | `02-Main-Hold/Mirrors/` — a copy of the Mac's home; a mirror, not an original |
| `imports/` | 7.7 MB | `02-Main-Hold/Imports/` (46 files; MS 365 + cloud imports) |
| `stories-board/` | 2.7 MB | `02-Main-Hold/Stories/` (all-stories datasets + inventories) |
| `mission500/` | 1.1 MB | `02-Main-Hold/Stories/` (M500 bundle + WARC) |
| `bookmarks/` | 6.6 MB | `02-Main-Hold/Bookmarks/` (canonical + cleaned-2026-10-20) |
| `bible-study/` | <0.1 MB | `02-Main-Hold/Documents/` |
| `business/` | 0.6 MB | `02-Main-Hold/Documents/` (ManuelOps charter/org/plan) |
| `ai_cross/` | <0.1 MB | `02-Main-Hold/Comms/` (Grok pipe, Copilot pipe, pigeon) |
| `nimitz-fury-naming/` | 15.3 MB | `02-Main-Hold/Ship/` (holds cross-comms.db) |
| `bridge-site/`, `bridge-site-preview/`, `ship-site/`, `pianomanuel-hub/`, `light-door-site/`, `starship-start-page/`, `uss-surrender-bridge/`, `ship-build/`, `ship-world/`, `dark-meridian/`, `site-database/`, `site-maintenance/`, `webapp/` | ~48 MB combined | `02-Main-Hold/Ship/Sites/` — bridge & site builds |
| `consolidation/` | 5.1 MB | `02-Main-Hold/Ship/` (consolidation stage; PR #8 lives here) |
| `native/`, `ios-app/`, `spaces/`, `space_data/`, `space-inspections/` | ~22 MB | `02-Main-Hold/Ship/Apps/` |
| `release-docs/` | 9.9 MB | `02-Main-Hold/Documents/Release-Book/` (daily book builder + editions) |
| `data/`, `database-aggregate/`, `site-database/` | ~28 MB | `02-Main-Hold/Data/` (ship-data.db and aggregates) |
| `game-data/` | 10.1 MB | `02-Main-Hold/Data/` |
| `social/`, `social-two-way/`, `socialdb-stage/`, `feed/` | ~24 MB | `02-Main-Hold/Comms/` |
| `email/`, `gmail-unsubscribe/` | ~0.4 MB | `02-Main-Hold/Comms/` (saved Gmail copies) |
| `contacts-*` (build/enrichment/fix/inventory/replace), `device-inventory/`, `health/`, `health-data/`, `doctor-letter/`, `jim-radant/`, `patient-*`, `profile-images/` | ~7 MB | `02-Main-Hold/Documents/` by topic |
| `music/`, `music-library/`, `music-workflows/`, `remarkable-art/`, `drawing/`, `imagine_media/`, `demo-video/`, `quotes-book/`, `book/`, `private-books-5/`, `private-room*/`, `private-dev/` | ~140 MB | `02-Main-Hold/Creative/` (Right-side work) |
| `Root/`, `SANDBOX/`, `staging/`, `own-vm/`, `quarantine/`, `hidden_files/`, `trunk-*`, `.scratch/` | ~195 MB | `02-Main-Hold/Staging/` — working/scratch areas, review before slotting |
| `icloud-phase2/`, `icloud-photos/`, `onedrive-structure/`, `photos-all/` | ~3 MB | `02-Main-Hold/Mirrors/` |
| `browser_downloads/`, `browser-extension/` | 8 MB | `02-Main-Hold/Imports/` |
| `agents/`, `ai/`, `ai-assistant/`, `automation/`, `control-plane/`, `crew-console/`, `nodes/`, `pipes/`, `queues/`, `scheduler/`, `sprint-*`, `parallel-sprint/`, `standup/`, `ci-swimlanes/`, `sprint-ci/`, `builds/`, `build-drives/`, `provisioning/`, `sentinel-design/`, `security/`, `objectives/`, `strategy/`, `feature-request/`, `grants/`, `investor-package/`, `self_improvement/`, `onboarding_tour/`, `templates/`, `scripts/`, `scripts-knowledge/`, `mac-tools/`, `jira-*`, `zephyr-test-cases/`, `qa/`, `confluence-rework/`, `research_notes/`, `health-research/`, `help-docs/`, `life-timeline-brand/`, `midnight-mission/`, `modular-learning-llm/`, `manuelops/`, `patient-guidance/`, `patient-ui-brief/`, `sequence/`, `shared-ideas/`, `ship-logs/`, `sso-demo/`, `system/`, `import-pipeline/`, `custom-skills/`, `custom-connectors/` | ~50 MB combined | `02-Main-Hold/Ship/Ops/` — ops, automation, and project working dirs |

### Flagged: infrastructure that should move LAST (or be exempted by the Captain)
| Current area | Size | Why flagged |
|---|---|---|
| `swift/` | 4.16 GB | Swift 6.2.3 toolchain — tools reference this absolute path (TOOLS.md) |
| `ts-spaces/` | 1.16 GB | If it is live TTS tooling space, moving it mid-flight risks renders |
| `.venvs/`, `.jarvis/`, `.hatch-browser/`, `.content-migrations/` | — | Runtime internals; not ship's cargo at all |
| `cron.d/` (+ goal-owned `crons/` under `goals/`) | — | Read-only copies of saved job definitions; the live definitions are runtime-managed |

### Outside the layout's reach (flagged honestly)
- `~/MEMORY.md` and `~/memory/` (4.5 MB) live in the home directory, **not**
  in `~/workspace/`. A two-folder layout of the workspace does not cover them;
  they enter the layout only as exported copies inside `02-Main-Hold/`.
- The Mac, iPhone, iPad, EVE drive, and the three clouds are separate
  storage lands; the layout governs this VM's workspace.

## What a full migration would touch — the risk, stated plainly

A directory move is never just a move on this ship. Known hard-coded paths
that a full migration would break unless updated in the same step:

- **Cron jobs** — many saved jobs name absolute paths (e.g. the release-book
  builder `~/workspace/release-docs/build_release_doc.py`; the bookmarks daily
  maintenance job under the mirror goal; `grok-pipe-watch` reading
  `~/workspace/ai_cross/grok-pipe/`; the nightly mirror scripts).
- **Backup builders** — `~/workspace/backups/build_backup.sh`,
  `build_full_mirrors.sh`, `build_light_mirror.sh` name their source paths.
- **The cross-comms database** — `~/workspace/nimitz-fury-naming/cross-comms.db`
  is the pigeon; pipes and briefings reference it by path.
- **Toolchain** — Swift at `~/workspace/swift/…` is invoked by absolute path.
- **Git working trees** — `consolidation/stage/` and repo clones carry
  remotes and in-flight PR state (PR #8); moving them is safe for git itself
  but every script that points at them must move too.
- **Memory of the ship** — dozens of documents (MEMORY.md, goal files, this
  audit) cite `~/workspace/…` paths as evidence. A migration orphans those
  citations unless a path map is published with it.

**Recommended migration shape (for the Captain's approval, not yet ordered):**
one area at a time — copy → checksum-verify → update that area's path
references (crons, scripts, docs) → only then retire the old location on the
Captain's tap. Never a big-bang move. A symlink shim at the old path is an
acceptable bridge for exactly one transition, and should be logged when used.

## Pilot test record — TEST FIRST, per the Captain's word

Run Oct 20, 2026, before any of this was reported:

| # | Test | Result |
|---|---|---|
| T1 | Folder structure exists: `ship-layout-v1/01-TTS/` and `ship-layout-v1/02-Main-Hold/Bookmarks/` | ✅ PASS — verified by `find` listing |
| T2 | Bookmarks JSON copy checksum-matches source | ✅ PASS — md5 `0ed8b6f5790e4cf6fcb70b2bc5df94dd` on both source and pilot copy |
| T3 | Bookmarks HTML copy checksum-matches source | ✅ PASS — md5 `7b781621d784b7492b79ba151cfaf683` on both |
| T4 | Manifest counts match a fresh recount — bookmarks master records | ✅ PASS — 1,975 records counted in source JSON and in pilot copy (identical) |
| T5 | Manifest counts match a fresh recount — TTS sources | ✅ PASS — `~/workspace/tts`: 46 files total (compiled 32, audiobooks 7, scripts 6, research 1); 231 MB |
| T6 | No source file moved or deleted by the pilot | ✅ PASS — pilot used `cp` only; sources verified in place by the same checksums |
| T7 | Backup claims in BACKUP-AUDIT.md spot-verified | ✅ PASS — Drive "Mirrors" folder listed directly (empty — see audit); light-mirror .enc size matches the verified build record byte-for-byte (1,220,700,192 B) |

**Pilot verdict: the layout holds.** The two-folder tree stands, the first
cargo crossed with checksums intact, and nothing in the ship was disturbed.
Awaiting the Captain's word to populate `01-TTS/` and to schedule the
area-by-area migration.

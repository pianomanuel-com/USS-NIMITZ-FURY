# PMC-47 — September snapshot archive prep manifest (Sprint 1, 2026-09-19)

**Runner:** Dana Whitfield, Squad A tech lead (read-only prep; **DO NOT MOVE ANY FILES — the move needs Robert's approval**)
**Source:** `~/workspace/goals/dev-lifecycle-administration/files/epic-snapshots/`
**Target (proposed):** `~/workspace/goals/dev-lifecycle-administration/files/epic-snapshots/archive-2026-09/`

## Inventory (all files under epic-snapshots/)

| # | Name | Size | Captured (header) | File mtime |
|---|---|---|---|---|
| 1 | `00-epic-overview.md` | 1314 bytes | 2026-09-16 ~01:40 EDT | 2026-09-16 05:38 UTC |
| 2 | `snapshot-github.md` | 1254 bytes | 2026-09-16 | 2026-09-16 05:38 UTC |
| 3 | `snapshot-beta.md` | 1165 bytes | 2026-09-16 | 2026-09-16 05:38 UTC |
| 4 | `snapshot-backups.md` | 1157 bytes | 2026-09-16 | **2026-09-18 21:15 UTC** (touched; header still Sep 16) |
| 5 | `snapshot-contacts.md` | 1218 bytes | 2026-09-16 | 2026-09-16 05:38 UTC |
| 6 | `snapshot-azure-lab.md` | 1424 bytes | 2026-09-16 | 2026-09-16 05:38 UTC |
| 7 | `snapshot-jira.md` | 842 bytes | 2026-09-16 | 2026-09-16 05:38 UTC |

Total: 7 files, 8,374 bytes.

## Reflection in September program snapshot material
- **All 7 files are reflected** — they collectively ARE the September program snapshot material (the complete point-in-time snapshot set of the ManuelOps program, stored under one Jira PMC Epic per 00-epic-overview.md).
- No file under `epic-snapshots/` is orphaned or missing from the set index; 00-epic-overview.md enumerates all six snapshot files plus itself.
- Companion files outside this dir that the snapshots reference (not proposed for this move): `beta-report-subtasks.md` and `sqa-backup-vv-report.md` (both in `files/` root), `~/workspace/Root/All my Files Robert/sqa-backup-vv-report.md`.

## Proposed move plan (PENDING ROBERT'S APPROVAL — not executed)

1. Create `epic-snapshots/archive-2026-09/` (new dir; Robert approves).
2. Copy (not move) the 7 files into `archive-2026-09/` — copy-first so the live set stays in place until he taps.
3. Add a header file `archive-2026-09/README.md` noting: capture date (2026-09-16), provenance (Eve), content hash list (sha256 per file, recorded at copy time), and this manifest's coverage caveat.
4. On his tap, optionally move the originals (keep copies; never delete without his say).

## Retrieval path
- Live/working copy: `~/workspace/goals/dev-lifecycle-administration/files/epic-snapshots/<name>`
- Proposed archived copy: `~/workspace/goals/dev-lifecycle-administration/files/epic-snapshots/archive-2026-09/<name>`
- This manifest: `~/workspace/goals/dev-lifecycle-administration/files/sprint-1/pmc-47-archive-manifest.md`

## Coverage statement (feeds from PMC-45/46 findings)
- The archived set covers the **2026-09-16 program baseline**: Epic/Jira, GitHub, beta testing, backups/encryption/mirrors, contacts dedupe, Azure lab plan.
- **Caveat for the archive record:** ~20+ active workstreams from Sep 17–19 (Monopoly levels, Amble 1.0, PHI/doctor portal, emergency system, care DBs, employees/dev-team, SDLC/audit, trunk queues, VM environments, restore registry, the 783 MB full workspace backup, PMC-78..126 change requests, social-two-way, etc.) have **no snapshot in this set**. The archive should be labeled "September 16, 2026 baseline — not current state" so nobody treats it as complete.
- Standing rules captured with the set (per 00-epic-overview.md + PMC-45/46 audit): encryption end-to-end with Robert holding keys (reflected); zero-Jira-writes spirit and "no beta push without sign-off" (reflected); approval-card rule, iCloud Family Calendar rule, "Monopoly never for sale" rule (absent — postdate the set).

## Blocked / awaiting
- The move itself: **awaiting Robert's approval** (per task). No files moved.
- Recommendation for coordinator: a fresh snapshot capture cycle (Squad B or coordinator, browser-enabled agent for any Jira/GitHub read-only verification) should run before archive closure so the September archive reflects the month, not just Sep 16.

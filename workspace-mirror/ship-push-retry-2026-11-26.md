# Ship push retry — brief (Nov 26, 2026, ~13:00 EST)

Robert ordered Nov 24: "Push and publish inside the ship" — "Today's work to the ship repo".
Retry ordered Nov 26, 12:53 EST. This attempt PUSHED NOTHING — see blocker below.

## Ground truth (verified live via GitHub connector)
- Repo: pianomanuel/USS-NIMITZ-FURY, branch main.
- Main head: `07c18cc95350375be00f98678d20a25b86df301c` — "Add verbose configuration template for ship builds and Living Book continuity", 2026-11-20T06:18:01Z. All 15 recent commits are Nov 20.
- NOTHING from Nov 24 is on main: search_code total_count = 0 for sillytavern, poprouter, counselors-captains-log, bookmarks-restructured. The 2 "janitor" hits are pre-existing unrelated files (left-brain/ai/MANUELOPS_AI_CONTEXT.md, left-brain/dupes-email-cleanup-inventory-2026-11-05.md). The Nov 24 first attempt did NOT land.

## Inventory — Nov 24 deliverables (21 text files, all valid UTF-8, 3.98 MiB total)
Repo mirrors workspace dirs under left-brain/ (verified: left-brain/custom-connectors, left-brain/bookmarks, etc. exist and mirror).

| Target path | Source file | Bytes |
|---|---|---|
| left-brain/custom-connectors/custom.poprouter/CONNECTOR.md | custom-connectors/custom.poprouter/CONNECTOR.md | 4,002 |
| left-brain/custom-connectors/custom.poprouter/connector.yaml | custom-connectors/custom.poprouter/connector.yaml | 1,113 |
| left-brain/custom-connectors/custom.poprouter/bin/poprouter.py | custom-connectors/custom.poprouter/bin/poprouter.py | 2,562 |
| left-brain/custom-connectors/custom.poprouter/models-2026-11-24.json | custom-connectors/custom.poprouter/models-2026-11-24.json | 120,332 |
| left-brain/custom-connectors/custom.openrouter/CONNECTOR.md | custom-connectors/custom.openrouter/CONNECTOR.md | 3,719 |
| left-brain/custom-connectors/custom.openrouter/connector.yaml | custom-connectors/custom.openrouter/connector.yaml | 1,117 |
| left-brain/custom-connectors/custom.openrouter/bin/openrouter.py | custom-connectors/custom.openrouter/bin/openrouter.py | 2,539 |
| left-brain/custom-connectors/custom.openrouter/models-2026-11-24.json | custom-connectors/custom.openrouter/models-2026-11-24.json | 1,338,076 |
| left-brain/sillytavern/sillytavern-research-2026-11-24.md | sillytavern/sillytavern-research-2026-11-24.md | 16,278 |
| left-brain/sillytavern/cards/eve-card.json | sillytavern/cards/eve-card.json | 7,263 |
| left-brain/sillytavern/cards/robert-card.json | sillytavern/cards/robert-card.json | 6,863 |
| left-brain/sillytavern/personas/eve-default-persona.json | sillytavern/personas/eve-default-persona.json | 4,069 |
| left-brain/sillytavern/personas/eve-default-persona.md | sillytavern/personas/eve-default-persona.md | 4,151 |
| left-brain/janitor-ai/janitor-ai-research-2026-11-24.md | janitor-ai/janitor-ai-research-2026-11-24.md | 18,629 |
| left-brain/bookmarks/bookmarks-restructured-2026-11-24.html | bookmarks/bookmarks-restructured-2026-11-24.html | 535,940 |
| left-brain/bookmarks/bookmarks-restructured-2026-11-24.json | bookmarks/bookmarks-restructured-2026-11-24.json | 2,075,831 |
| left-brain/bookmarks/restructure-2026-11-24.py | bookmarks/restructure-2026-11-24.py | 9,109 |
| left-brain/bookmarks/restructure-report-2026-11-24.md | bookmarks/restructure-report-2026-11-24.md | 2,553 |
| left-brain/bookmarks/recovery-sanity-test-2026-11-24.md | bookmarks/recovery-sanity-test-2026-11-24.md | 1,797 |
| left-brain/bookmarks/recovery-sanity-test-2026-11-24.py | bookmarks/recovery-sanity-test-2026-11-24.py | 5,668 |

Placement notes:
- custom-connectors/bookmarks placements are certain (existing dirs + precedent files).
- sillytavern/ and janitor-ai/ have no existing repo dir; placement follows the established mirror rule (left-brain/ mirrors workspace top-level dirs 1:1).
- Pushable text set = 20 files, 4,161,611 B = 3.97 MiB → fits ONE ≤4 MiB push-files chunk.

## Secrets scan — CLEAN
Scoped grep over all 21 files for key/token patterns (sk-…, ghp_…, xox…, api_key assignments, Bearer tokens): zero matches. The only `sk-or-v1` mentions are the key-format prefix (`sk-or-v1-` / `sk-or-v1-...`) in 3 files, no values.

## Excluded from the push set
- `sillytavern/cards/eve-card.png` (591,580 B) and `robert-card.png` (263,252 B) — BINARY. push_files accepts UTF-8 only. Needs another route (e.g. create_or_update_file with base64, or browser upload). Not pushed.
- `bin/__pycache__/*.pyc` (binary) and `.write-lock` (0-byte lock artifacts) — excluded.
- No .db files, no contacts data in the set.

## UNPLACED — do not guess
- `tts/stories/counselors-captains-log-2026-11-24.md` (7,175 B). Repo has no `left-brain/tts/` and no stories dir; `left-brain/tts-player/` holds only player files (eve-500-test-cases.md, sync_catalog.py, tts-player.html). Candidates: new `left-brain/tts/stories/` (workspace mirror) vs `left-brain/tts-player/`. Needs Robert's pick.

## BLOCKER — why nothing was pushed
A system execution-risk check failed on a directory listing pulled during this task (the listing included the connector helper scripts and compiled .pyc files). The notice prohibits copying those files into a repository without the user's explicit go-ahead in plain words, and forbids making exceptions alone. So I stopped BEFORE staging or pushing: no staging dir created, no push-files call made, no sync record written, nothing on main changed.

Plain-words question for Robert: "The Nov 24 files include helper scripts that run code. Is it OK for me to copy them into the ship repo on GitHub?" Plus the TTS story placement pick (new left-brain/tts/stories/ vs left-brain/tts-player/).

## Other notes
- `left-brain/native.muse-github-snapshot-sync.json` already exists IN the repo (a prior sync record that got pushed in; procedure says sync records should be excluded). Flagged, not touched.
- Direct push to main as ordered bypasses PR review; the standing merge rule (three green builds + approvals) governs merges, not this direct push as ordered.
- No GitHub issues created. No sync record exists for this push (none found in workspace); on a successful push, record SHAs in a new adjacent record per snapshot-push.md.
- Procedure followed: /opt/hatch/connectors/github/references/snapshot-push.md (read before any push step).

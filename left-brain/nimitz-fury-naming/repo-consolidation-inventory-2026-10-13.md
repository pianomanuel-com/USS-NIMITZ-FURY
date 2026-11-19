# GitHub repo-consolidation inventory — read-only
Date: 2026-10-13 ~11:20 PM EDT. No writes performed: nothing merged, closed, commented, or modified. PR #1 inspected only.

## 1. Per-repo table (11 repos, user pianomanuel)

| Repo | Visibility | Default branch | Size | Last commit (date / sha / msg) | Top-level entries | ~Files |
|---|---|---|---|---|---|---|
| revelation-study | PUBLIC | main | 213 KB | 2026-10-12 / e3fb8ef4 / "Feature Session 2 this week; remove SHARE.txt" | .nojekyll, README.md, cards.html, card-1..10.html, session-1..10.html, index.html, og.png | ~26 |
| TTS | private | main | 700 KB | 2026-10-06 / 29d42686 / "Initial commit" | .github/, Phoenix_Flare_Storyline_StaticSim.mp4, Phoenix_Flare_commish_eve.mp3, README.md, alpha/, bridge.html, comms.html, deck13-3d.html, deck13-*.txt, dev/, helpers/, index.html, launch-buffer.json, listen.html, manifest.webmanifest, phoenix-flare.txt, robots.txt, sim.html, sw.js, three.min.js, trilogy.txt | ~24 |
| Starship-Phoenix-Ascent | private | main | 1223 KB | unknown — GitHub App connector returns 404 on contents/commits (app installation lacks access); record says PR #59 merged 2026-10-11 | unknown (unreachable via this connector) | unknown |
| css-surrender-backup | private | main | 707 KB | 2026-10-06 / 13543205 / "Initial commit" | identical file set to TTS | ~24 |
| starship-agent | PUBLIC | main | 1067 KB | 2026-10-13 / 850970e8 / "Fix Swift workflow for source-only stub (#1)" | .github/, .gitignore, LOCK.md, README.md, ai/, apps/, bin/, data/, hub/, import-pipeline/, ios/, resume/, schema/, scripts/, security/, site/ | ~120 |
| pianomanuel | private | main | 6 KB | 2026-10-02 / 5979aad6 / "Merge PR #2 performance-improvements" | .gitignore, README.md, scripts/ | ~3 |
| css-surrender-mirror | private | main | 707 KB | 2026-10-06 / 58ea7cc1 / "Initial commit" | identical file set to TTS | ~24 |
| uss-nimitz-fury (keeper) | private | main | 2107 KB | 2026-10-09 / 41d97a95 / "Initial commit" (main = README.md only) | README.md | 1 |
| SQL | private | master (note: not main) | 12 KB | 2026-09-17 / dbdee08f / "Merge PR #1 fix-sql-challenge" | LOCK.md, README.md, schema/ | ~3 |
| pianomanuel.github.io | private | main | 699 KB | 2026-09-30 / ddfd188b / "Publish USS Surrender public bay to github.io (no hatch on this door)" | README.md, index.html, uss-surrender/ | ~15 |
| uss-surrender | PUBLIC | main | 760 KB | 2026-10-11 / 9779b580 / "Update pages-smoke.yml" | TTS file set + book/, .github/ | ~28 |

Notes:
- TTS, css-surrender-backup, css-surrender-mirror are byte-for-byte the same file set (triple duplication of the Phoenix Flare / Floor 13 site).
- uss-surrender = same base + book/; it is the live PUBLIC PG-13 alpha. Open PR #2 "Add pre-merge static site checks" (active work — do not disturb).
- Keeper size (2107 KB) already reflects the PR #1 branch content; main itself is still just the initial README.

## 2. PR #1 deep look — "[BRIDGE] PMC-411 Consolidate repos into keeper by deck"

- **State:** open. **Head:** `fury/PMC-411-repo-consolidation` → **base:** `main`. Opened by pianomanuel 2026-10-13 10:24 PM EDT.
- **Commits (7, all 10:24 PM EDT):** root README + naming convention/deck READMEs; then one import commit per repo: SQL→engineering/SQL, starship-agent→engineering/starship-agent, pianomanuel→comms/pianomanuel, revelation-study→comms/revelation-study, pianomanuel.github.io→bridge/pianomanuel.github.io, Starship-Phoenix-Ascent→bridge/Starship-Penix-Ascent.
- **Layout on head branch:** `bridge/{Starship-Penix-Ascent,pianomanuel.github.io}`, `comms/{pianomanuel,revelation-study}`, `engineering/{SQL,starship-agent}`, plus `docs/ science/ security/ sickbay/ templates/` containing only README stubs. Root README.md (954 bytes).
- **File counts imported:** bridge/Starship-Penix-Ascent ~155 files/33 dirs (per an earlier successful read — see defect 2); bridge/pianomanuel.github.io ~15; comms/pianomanuel ~3; comms/revelation-study ~26; engineering/SQL ~3; engineering/starship-agent ~120 (swift.yml verified present, matches source tip). Total ≈ 322 files.
- **History:** source-repo commits ARE present in the branch log (starship-agent tip 850970e8, revelation-study chain e3fb8ef4…, Starship-Phoenix-Ascent PR #59 merge 8f4c71a2) — consistent with the PR body's "git subtree with full history" claim. Exact mechanism (subtree vs unrelated-history merge) not verifiable with available read tools.
- **CI/check status:** NOT verifiable — the connector's read allowlist has no check-run tool. Mergeable state and additions/deletions not returned by list_pull_requests. Gap: CI must be checked in browser before any merge decision.
- **Excludes (deliberate, per PR body):** uss-surrender, css-surrender-backup, css-surrender-mirror, TTS.

### Assessment: does it consolidate "all repos by deck"? NO — not yet.
1. Only 6 of 11 repos imported. The title overstates; the body is honest about scope.
2. science/, sickbay/, security/, docs/, templates/ are empty README stubs — "by deck" is scaffolding, not a completed mapping.
3. **DEFECT A (name typo):** directory, commit message, and PR body all spell it `Starship-Penix-Ascent` (missing the 'o') vs the source repo `Starship-Phoenix-Ascent`. Rename before merge.
4. **DEFECT B (unreadable subtree — DO NOT MERGE until resolved):** `bridge/Starship-Penix-Ascent/` appears in the `bridge/` listing (tree sha 83f342d0…) but its contents cannot be retrieved via API ("path does not exist"). Ten minutes earlier the same path returned 155 files/33 dirs. The other five imports verify fine right now. This smells like a dangling tree object or a corrupted gitlink from the import — Gate 3 (`git fsck --full`) must pass, and the subtree must list cleanly, before merge. No .gitmodules present (not a declared submodule).
5. **The PR body's own warning is correct:** "grep shows Surrender/TTS references in bridge/pianomanuel.github.io and ai/data docs" — pianomanuel.github.io nests a copy of the public uss-surrender bay inside the private keeper, and starship-agent's ai/data docs reference Surrender/TTS. Cross-contamination review needed before merge (Captain's call).

## 3. Red flags

- **Secrets/credentials:** searched all accessible repos for `extension:db`, `.sqlite`, `.sqlite3`, `.env`, `.pem`, `id_rsa`, `.key`, `AWS_SECRET`, `api_key`, `password=`, `xoxb-` — **zero hits**. Caveat: Starship-Phoenix-Ascent is not searchable via this connector (404), so its contents are unchecked.
- **Database files:** none found in git. But `starship-agent/data/ATTACHED_DATABASES.md` (imported into the keeper at `engineering/starship-agent/data/`) by name documents attached databases — Captain should review its contents for private DB paths before merge. `data/` also holds daily logs and story files (CIR-010 etc.).
- **Huge binaries:** none. Largest repos are ~1.2 MB. TTS-family mp4/mp3 exist but repos total only ~700 KB; they are correctly EXCLUDED from PR #1.
- **Public-presence risk:** uss-surrender (PUBLIC alpha) is excluded from PR #1 — correct. Merging it into the private keeper later is a **Captain decision** (it would fork the alpha's future: public repo vs private copy). starship-agent and revelation-study are PUBLIC and were imported — import ≠ move, so their public presence is intact, but two copies will now drift; needs a governance call (which copy is canonical going forward).
- **pianomanuel.github.io** is currently PRIVATE despite its "Prod public card" description; it contains a `uss-surrender/` bay copy — importing it nests public-alpha content inside the private keeper (duplication + boundary blur).

## 4. Proposed consolidation map

| Source repo | Keeper destination | Rationale |
|---|---|---|
| Starship-Phoenix-Ascent | `bridge/` (fix typo → `Starship-Phoenix-Ascent`) | already in PR #1; fix Defects A+B first |
| pianomanuel.github.io | `bridge/pianomanuel.github.io` | already in PR #1; scrub or accept the nested uss-surrender bay copy |
| revelation-study | `comms/revelation-study` | already in PR #1 |
| pianomanuel (scripts) | `comms/pianomanuel` | already in PR #1 (tiny; fine) |
| starship-agent | `engineering/starship-agent` | already in PR #1; review ATTACHED_DATABASES.md + data/ before merge |
| SQL | `engineering/SQL` | already in PR #1 (note: source default branch is `master`) |
| science/, sickbay/, security/, docs/, templates/ | populate later | no existing repo maps here; Captain sources material (workspace docs) — do not force-fit |
| **uss-surrender** | **KEEP SEPARATE (public)** | public PG-13 alpha with active PR #2; merging into the private keeper is a Captain decision |
| **TTS** | **KEEP SEPARATE (private)** | Floor 13 adults-only boundary; must never merge into the general keeper |
| **css-surrender-backup, css-surrender-mirror** | **ARCHIVE, do not import** | pure duplicates of TTS; keep at most one backup, archive the other |
| uss-nimitz-fury | keeper root | stays the private keeper |

### Merge-readiness verdict on PR #1: NOT READY.
Blockers: (1) Defect B — unreadable `bridge/Starship-Penix-Ascent` subtree must list cleanly + `git fsck --full` clean; (2) Defect A — rename typo; (3) CI/check status unverified (no read tool — check in browser); (4) Captain's review of the PR body's own Surrender/TTS cross-reference warning; (5) mergeable/additions-deletions unknown. Do not merge without the Captain's explicit tap per his standing gate.

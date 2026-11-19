# CI Blocker Review — 2026-10-21

Scope: read-only review + local test runs. Nothing merged, pushed, edited, or deleted.
Reviewer: Eve (subagent) for Robert, Lead SQA Overseer.

## 1. Test suites run (local, Wed Oct 21, 2026)

Runner in both trees: `python3 test-bridge-ui.py` (34 checks; the same command the
`bridge-ci.yml` workflow runs). There is no package.json / npm suite in either tree.

### bridge-site — 34 passed, 0 failed (exit 0)
All 34 checks PASS, including "Title contains USS-NIMITZ-FURY", the 5 stations
(music, podcast, about, photos, contact), station labels, SoundCloud embed,
merged content, contact links, keyboard handler, responsive CSS, no Three.js/WebGL,
and tag-integrity checks.

### bridge-site-preview — 33 passed, 1 failed (exit 1)
Failing test, verbatim from the run:

```
[FAIL] Title contains USS Surrender
...
Failed tests:
  - Title contains USS Surrender: 
```

Root cause (verified in source): the preview tree's `test-bridge-ui.py` is the old
USS Surrender suite. It still asserts `'USS Surrender' in html`, and — compounding
the problem — its `HTML_PATH` is hard-coded to
`/home/hatch/workspace/bridge-site/index.html`, i.e. it tests the *bridge-site*
page, not the preview tree's own `index.html`. The bridge-site page now carries the
USS-NIMITZ-FURY title, so the stale assertion fails. The test is stale; the site is
not broken. (The bridge-site copy of the suite was updated to USS-NIMITZ-FURY and
passes 34/34, but it has the same hard-coded path — harmless today because it
points at its own tree.)

## 2. CI configuration found

### bridge-site and bridge-site-preview (local trees)
Both contain `.github/workflows/bridge-ci.yml` ("Bridge CI"), identical in both trees:
- Triggers: push to `main`, pull_request to `main`.
- Steps: checkout → setup Python 3.12 → `python3 test-bridge-ui.py` → inline HTML
  structure validation (DOCTYPE, closing `</html>`, exactly 5 `data-station=`) →
  forbidden-tech grep (three.js / webgl).
- Caveat: neither local tree has a git remote configured (`git remote -v` is empty;
  local `main` only), so this workflow is not currently running on GitHub for these
  trees — it would run only if/when the trees are pushed to a GitHub repo.

### Keeper repo pianomanuel/uss-nimitz-fury (live, on main)
Exactly one workflow on main: `.github/workflows/sqa-full-stack.yml`
("SQA Full-Stack Build & Publish"):
- Triggers: push to `main`/`develop`, pull_request to `main`, workflow_dispatch.
- Jobs: **build** (html-validate across bridge/engineering/science/comms decks —
  warnings only; flake8 with `|| true`; packages decks into `dist/`) →
  **test** "Jira SQA Gate" (smoke/structure checks on the packaged decks;
  publish-to-Jira step is a placeholder needing a `JIRA_API_TOKEN` secret) →
  **deploy-prod** (only on push to `main` or manual prod dispatch: GitHub Pages
  deploy of `dist/`, plus optional Netlify/Vercel steps gated on secrets).
- What this means for a merge: a PR to main runs build + Jira SQA Gate. Merging
  fires the push pipeline, including deploy-prod's GitHub Pages deploy attempt.
  PR #7 (merged Oct 19) removed the old deploy-dev job precisely because Pages
  deploys were failing on this private repo (Pages not enabled); deploy-prod still
  attempts a Pages deploy on every push to main.

### consolidation/stage/ trees
- `USS_STARSHIP-NIMITZ-FURY/.github/workflows/`: `pages-smoke.yml` +
  `pages.yml.disabled` (Pages deploy, disabled by extension).
  NOTE: the staged `pages-smoke.yml` is a verbatim copy of the uss-surrender one —
  it polls/testing `https://pianomanuel.github.io/uss-surrender/` and asserts the
  title contains "USS Surrender". It is NOT installed in the keeper (keeper main
  has only sqa-full-stack.yml), but if it were copied in as-is it would test the
  wrong site.
- `uss-surrender/.github/workflows/`: same `pages-smoke.yml` (correct home) +
  `pages.yml.disabled`.
- `TTS/`, `css-surrender-backup/`, `css-surrender-mirror/`: only
  `pages.yml.disabled` (no active CI).
- `starship-agent/.github/workflows/swift.yml`: Swift source parse validation
  (macos-latest) on push/PR to main.
- `Starship-Poenix-Ascent/.github/workflows/python-sqa.yml`: Python SQA —
  `compileall hub import-pipeline` + `python -m unittest discover -s tests` on
  push/PR to main.
- PR #8 states "No workflow files touched," so merging it does not change the
  keeper's CI.

## 3. GitHub PR state — pianomanuel/uss-nimitz-fury (checked live, 2026-10-21)

### PR #9 — "Create SECURITY.md" — MERGED
- State changed during this review: the PR list read early in the session showed
  it open; a direct read shortly after showed **closed / merged = true**,
  merged_at 2026-10-21T18:48:21Z. Head `pianomanuel-patch-1-SECURITY`
  (bef9c5e) → base `main`. 1 file changed, +21 lines, 1 commit.
- No longer a blocker: SECURITY.md is on main.

### PR #8 — "Consolidation batch 2026-10-19 — 380 files, 8 repos" — OPEN
- state: open, draft: false, merged: false.
- mergeable_state: **clean** (no conflicts reported by GitHub).
- Head `consolidation/batch-2026-10-19` @ 272950fa → base `main` @ df2c2d7e.
- 363 changed files, +23,642 additions, 25 commits. Updated 2026-10-20T19:15:34Z.
- Checks status: **could not be read through the GitHub connector** — the
  combined-status and check-runs endpoints return `403 Resource not accessible by
  integration` for the Muse GitHub App. So no connector-verified check results
  exist for PR #8; whether Actions ran/passed on the branch is unverified here.
- Content risk flagged by the automated review already on the PR (Cursor Bugbot,
  Medium Risk): the batch includes client-side hatch passwords, explicit NSFW
  script pages, and hub code touching bookmarks/device permissions — fine as a
  private archive, risky if the keeper is ever shared or published without review.

## 4. BLOCKERS (ranked)

1. **[Needs Robert's tap] PR #8 merge decision.** The consolidation PR is open,
   mergeable_state "clean", 363 files / +23,642 lines. Per standing rules nothing
   merges without the Captain's tap. Unblocks: Robert reviews (incl. the Bugbot
   Medium-Risk note about passwords/NSFW content going into the keeper) and taps
   merge — or closes it.
2. **[Needs Robert's tap / awareness] Merging PR #8 triggers deploy-prod.**
   A merge is a push to main, which runs sqa-full-stack.yml including the
   deploy-prod GitHub Pages deploy. Pages deploys on this private repo were the
   failure that PR #7 removed deploy-dev for; deploy-prod still attempts Pages.
   Unblocks: Robert's call — accept a possibly-red post-merge run, or have the
   workflow adjusted (a code change needing its own approval) before merging.
3. **[Eve can fix locally] Stale preview test.** bridge-site-preview fails 33/34 on
   "Title contains USS Surrender" — a stale assertion in its test file (and the
   file hard-codes the bridge-site path). Unblocks: update the preview suite's
   title expectation (and ideally its HTML_PATH to its own tree) — a local edit,
   no Robert decision needed on the fix itself; pushing it anywhere still needs
   his tap.
4. **[Informational] PR checks are unverifiable via the connector.** The Muse
   GitHub App gets 403 on commit status / check-runs, so Eve cannot confirm from
   here whether PR #8's branch ever passed Actions. Unblocks: Robert glances at
   the PR's Checks tab, or the App installation is granted checks/status read
   (Robert's GitHub settings — his hands).
5. **[Informational] Staged pages-smoke.yml targets the wrong site.** The copy in
   the staged USS_STARSHIP-NIMITZ-FURY tree tests the uss-surrender Pages site and
   title. Not installed in the keeper today; only a blocker if someone installs
   staged workflows wholesale. Unblocks: fix or drop that staged copy before any
   workflow install (Eve can fix locally in the stage tree).
6. **RESOLVED during review: PR #9 (SECURITY.md) merged** 2026-10-21 18:48 UTC.
   No action needed.

Not blockers: bridge-site suite is fully green (34/34); the keeper's PR pipeline
(build + Jira SQA Gate) is warnings-tolerant by design (html-validate warns,
flake8 `|| true`), so a merge is unlikely to be stopped by those steps.

# Triple-Development Merge Gate — Spec

**Workflow:** `triple-dev-gate.yml` (this directory)
**Status:** Draft for the Captain's review — not enforced anywhere until he taps it.
**Date:** 2026-10-15

---

## 1. The philosophy: why triple development

One developer, one branch, one green run proves a change *compiles*.
It does not prove the change is *right*.

The Captain's order — **"triple developed before asking to merge"** — treats a
sprint like a ship's watch: no single point of failure. Three independent
development branches attack the same sprint goal from three angles. When all
three land green and independent, the odds that a defect hides in all three
the same way collapse. This mirrors the ship's own command rule: major
decisions need three to agree.

Triple development is not triple redundancy for its own sake:

- **Defect surface:** three independent implementations expose assumption
  errors that code review on a single line misses.
- **Design pressure:** knowing two other branches exist forces each line to
  be clean enough to merge alongside strangers.
- **Bus factor:** the sprint survives any one branch being thrown away.

## 2. The three cues

The workflow enforces three cues on every pull request targeting `main`
(or `trunk`). All three must pass; the workflow is designed to be registered
as a **required status check** in branch protection, so a failing cue keeps
the merge button red.

### Cue 1 — TRIPLE: three branches, each green

- The sprint declares its triple in `.github/sprint-manifest.json`:
  `target` (e.g. `main`) plus exactly three `dev_branches`.
- The gate fails unless the manifest names **exactly three** branches.
- Each branch must exist on `origin`.
- Each branch's tip commit must have CI check runs, **all green**.
  A branch with no checks, or any failing check, does not count.
  Untested code cannot count toward the triple.

### Cue 2 — INHERITANCE: rebase-clean on the parent

"Child branches must show clean inheritance from the parent." The gate
verifies this mechanically, per branch:

- **Rebase-clean:** `merge-base(branch, target)` must equal the target tip.
  The branch sits *on top of* the latest parent — not merged, not stale.
- **Linear delta:** zero merge commits between target and the branch tip.
  Inheritance reads as a straight line, auditable commit by commit.

A branch that merged `main` into itself instead of rebasing fails Cue 2
with instructions to rebase.

### Cue 3 — FLOW: independence + full inherit flow ("increasing inherit flows")

- **Pairwise independence:** no dev branch may be an ancestor of another.
  If `dev-b` contains `dev-a`'s commits, that is one line of development
  wearing two names — the triple is a fiction, and the gate fails.
- **Full inherit flow:** the PR head must contain *all three* dev tips
  (each is an ancestor of HEAD). The merge candidate demonstrably carries
  every line of the triple development, not just one of them.
- **Final hop clean:** the PR head itself must be rebase-clean on the
  target with a linear delta — the integration into trunk inherits cleanly too.

The intended flow, enforced end to end:

```
dev-a ─┐
dev-b ─┼─▶ integration / PR branch ─▶ main (trunk)
dev-c ─┘        (rebase-clean)          (required check)
```

Code flows dev → integration → trunk. Never sideways between dev branches,
never stale against the parent.

## 3. What blocks a merge

| Block reason | Cue | Fix |
|---|---|---|
| No `.github/sprint-manifest.json` | 1 | Declare the sprint's three branches |
| Manifest names ≠ 3 branches | 1 | Triple means three |
| A dev branch missing on origin | 1 | Push it |
| A dev tip with failing / missing CI | 1 | Fix CI, all green |
| A branch not rebased on latest target | 2 | `git rebase origin/<target>` |
| Merge commits in a branch delta | 2 | Rebase to linear history |
| One dev branch contains another | 3 | Re-branch independently |
| PR head missing a dev branch's commits | 3 | Merge/rebase all three in |
| PR head not rebase-clean on target | 3 | Rebase the PR branch |

## 4. Rollout

1. Copy `triple-dev-gate.yml` to `.github/workflows/` in each sprint repo.
2. Add `.github/sprint-manifest.json` per sprint (schema in the workflow header).
3. In repo settings → branch protection on `main`/`trunk`, require the
   **"Triple-Development Merge Gate"** status check.
4. Existing open PRs will be evaluated on their next push — no manifest,
   no merge.

## 5. Open questions for the Captain

- Should the three branches be required to come from three different
  authors/agents, or is three independent lines from one author enough?
- Draft PRs: gate on `ready_for_review` only (current), or also run
  informationally on drafts?
- `trunk` vs `main` as the protected target per repo — manifest covers it,
  but a fleet-wide default would help.

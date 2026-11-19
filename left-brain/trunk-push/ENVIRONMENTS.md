# Prod and Dev — pianomanuel.com / ManuelOps

Set up 2026-09-19 by Eve, per Robert.

## The model

| | Prod | Dev |
|---|---|---|
| Git branch | `main` (the trunk) | `dev` |
| Purpose | What the world sees | Where changes land and get verified first |
| Deploys to | pianomanuel.com (production) | dev preview (target TBD — e.g. dev.pianomanuel.com) |
| Source | `site/` on `main` | `site/` on `dev` |

## Promotion flow

1. Work lands on `dev` first — site changes, content updates, experiments.
2. Verified on dev (V&V: verified built right, validated built the right thing).
3. Merged `dev` → `main`. Only merges go to main; no direct commits except hotfix notes.
4. Prod deploys only from `main`.

## Standing rules

- `main` is the trunk: never force-push, never rewrite history. Roll back with a revert commit.
- Never push secrets, passwords, tokens, contacts, PHI, inbox content, private notes/photos, or databases to either branch.
- Public publishing (going live on pianomanuel.com) is Robert's tap. Staging the branches is not publishing.
- `data/` and `ai/` are ops content — they ride the repo but are not part of the website deployment.

## Status

- `dev` branch: created 2026-09-19 from `main` (initially identical).
- Prod deployment: source ready on `main`; hosting + DNS target pending Robert's decision.
- Dev deployment: target pending Robert's decision.

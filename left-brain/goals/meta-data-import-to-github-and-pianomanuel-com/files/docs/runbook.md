# Import Runbook

## Workflow

```
assess → map → export → transform → validate(dry-run) → load → validate → sign-off
```

1. **Assess** — run the inventory; open one tracking issue per data category from
   `.github/ISSUE_TEMPLATE/`; confirm scope with Robert.
2. **Map** — lock `config/field-mapping.yaml` + `config/user-map.yaml` against
   real fields. Tag the config (`config-v1`).
3. **Export** — `scripts/export_jira.py` and `scripts/export_git.py` write
   read-only dumps to `exports/`. Sources are never modified.
4. **Transform** — `scripts/transform.py` normalizes to GitHub format per the
   mapping. Output inspected by a human before any load.
5. **Dry-run** — `load_github.py --dry-run` against a scratch repo; `validate.py`
   checks counts and links.
6. **Load** — production run in batches with checkpointing. Logs to
   `exports/runs/<timestamp>/`.
7. **Validate** — `validate.py` compares source vs. destination; failures
   quarantined, fixed, re-run.
8. **Sign-off** — tracking issues closed only after validation passes; run
   appended to `docs/run-log.md`.

## Testing / validation process

- **Pilot first:** one small repo + a sample of Jira issues (all types, all
  statuses) before any production load.
- **Validation checks** (`validate.py`):
  - Issue counts match per project/type/status
  - Every `[PIAN-123]` reference resolves to a GitHub issue
  - Comment counts match per issue
  - Attachment links resolve (HTTP 200)
  - Git history: commit counts and SHAs match between mirror and new remote
  - Spot-check 5% of issues by hand
- **Acceptance bar:** 100% of issues migrated, zero unresolved references,
  pilot sign-off by Robert before production.

## Failure handling

- Loads are **idempotent**: re-running never duplicates (issues keyed by
  original Jira key in the body footer; script skips existing).
- **Checkpoints** after every batch (default 50); a crashed run resumes with
  `--resume <run-id>`.
- **Quarantine:** any record that fails transformation or load goes to
  `exports/runs/<ts>/failures.json` with the raw payload and the error.
  Nothing is silently skipped — the run report lists every quarantined item.
- **Rate limits:** the loader backs off on 429/403 and stops on repeated
  failures rather than hammering the API.
- **Rollback:** GitHub-side, rollback = delete the imported issues/repo and
  re-run. Imports go to the new org only — existing repos are never touched.

## Environments

| Environment | Purpose |
|---|---|
| Scratch org/repo | Dry-runs and pilot |
| GitHub org (new) | Production destination |
| pianomanuel.com (beta) | Local infrastructure; wired up at cutover |

## Run log

Created at first production run: `docs/run-log.md` — date, config tag, scope,
counts, duration, failures and resolutions, validator result, sign-off.

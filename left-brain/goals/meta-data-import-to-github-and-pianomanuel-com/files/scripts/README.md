# Import pipeline scripts

Stubs for the export → transform → load → validate pipeline. Built out after
GitHub access lands. Conventions for every script:

- Read-only against sources; never modify Jira or source repos.
- `--dry-run` supported everywhere a write could happen.
- All runs log to `exports/runs/<timestamp>/`.
- Config comes from `../config/*.yaml`, never hardcoded.

| Script | Purpose |
|---|---|
| `export_jira.py` | Jira REST API → `exports/jira/<project>.json` |
| `export_git.py` | `git clone --mirror` per repo → `exports/git/` |
| `transform.py` | raw exports + field mapping → `exports/normalized/` |
| `load_github.py` | normalized → GitHub org (idempotent, checkpointed, resumable) |
| `validate.py` | source vs. destination checks → pass/fail report |

Run order: `export_jira.py` + `export_git.py` → `transform.py` →
`load_github.py --dry-run` → `validate.py` → `load_github.py` → `validate.py`.

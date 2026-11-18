# Migration Plan

Source: Robert's project data ("Meta"): Jira issues, Git repositories, project metadata.
Destination: GitHub organization/account + local infrastructure at pianomanuel.com (beta).

## Requirement 1 — Assess what needs exporting

- [ ] List every Jira project in scope (known: **PMC** ("pianomanuel.com") on
      pianomanuel.atlassian.net, holding Epic **PMC-7** "ManuelOps program
      snapshots & tracking — September 2026" with 7 snapshot files and 6 child
      tasks; the old empty PIAN project was trashed Sep 16; KAN/SAM1/PCS were
      trashed Sep 12 — confirm whether anything else matters)
- [ ] For each project: issue count by type and status, custom fields, workflows,
      attachments, comments, links
- [ ] List every Git repository in scope (known: `pianomanuel/ManuelOps`; confirm more)
- [ ] For each repo: branches, tags, commit count, PRs, wiki, releases, LFS usage
- [ ] Inventory project metadata: Confluence spaces? Trello? Drive sheets?
      (ManuelOps Drive sheets are updated daily — decide what migrates)
- [ ] Record user accounts involved and how they map to GitHub usernames
- Track with issue template `1-data-assessment`.

## Requirement 2 — Map Jira fields to GitHub Issues format

- Source of truth: `config/field-mapping.yaml` (this repo, version-controlled).
- Human-readable table: `docs/field-mapping.md`.
- Decisions to lock before building the transformer:
  - Jira issue types → GitHub issue vs. discussion vs. PR
  - Statuses → labels (GitHub has no native status workflow)
  - Priorities, components, versions → labels or milestones
  - Custom fields → issue body front-matter or labels
  - Users → GitHub usernames (unmapped users become a "migrated-by" bot note)
  - Attachments → where they live (repo, release asset, external store)
  - Issue links → cross-references in the body

## Requirement 3 — Import scripts/tools (transform and load)

Pipeline in `scripts/` (stubs now, built out after GitHub access lands):

| Script | Input → Output |
|---|---|
| `export_jira.py` | Jira REST API → `exports/jira/*.json` (read-only) |
| `export_git.py` | `git clone --mirror` per repo → `exports/git/*.git` |
| `transform.py` | raw exports + `config/field-mapping.yaml` → `exports/normalized/*.json` |
| `load_github.py` | normalized data → GitHub org via REST API (idempotent, resumable) |
| `validate.py` | source vs. destination counts, link checks → report |

Principles: exports never modify sources; loads are idempotent (safe to re-run);
every run writes a timestamped log to `exports/runs/`.

## Requirement 4 — Version control for import configurations

- `config/field-mapping.yaml` is the single source of truth; changes go through
  review, never hand-edited on the server.
- Script behavior flags (dry-run, batch size, rate limits) live in
  `config/import.yaml` (to be added when scripts are built).
- Tag the config used for each production run (`config-v1`, `config-v2`, …).

## Requirement 5 — Document the complete migration process

- This repo is the documentation: `docs/` + `README.md` + `docs/runbook.md`.
- Each production run appends a dated entry to `docs/run-log.md`
  (created at first run): what ran, config tag, counts, failures, resolution.

## Requirement 6 — Track import progress and handle failures

- One GitHub Issue per data category, from `.github/ISSUE_TEMPLATE/`.
- `load_github.py` checkpoints after every batch; a failed run resumes from the
  last checkpoint instead of restarting.
- Failures are quarantined to `exports/runs/<ts>/failures.json` with the raw
  payload and error; nothing is silently skipped.
- Validation (`validate.py`) must pass before an issue is closed.

## Phases

1. **Assess** (this week) — finish the inventory; lock the mapping.
2. **Pilot** — migrate one small repo + a handful of Jira issues; validate fully.
3. **Production** — full migration in batches; validate after each.
4. **Cutover** — local pianomanuel.com (beta) wired up; sources archived read-only.

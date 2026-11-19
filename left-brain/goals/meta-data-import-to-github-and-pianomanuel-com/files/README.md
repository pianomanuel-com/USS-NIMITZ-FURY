# Meta → GitHub + pianomanuel.com Data Import

**Status:** Planning phase
**Owner:** Robert Manuel
**Admin:** Eve

## What this is

A managed migration of project data — Jira issues, Git repositories, and project
metadata — from their current sources into a GitHub organization/account setup,
with local infrastructure at **pianomanuel.com (beta)** as the long-term home.

## Confirmed scope (Robert, 2026-09-16)

"Meta" means Robert's own project data sources: his Atlassian Jira
(pianomanuel.atlassian.net — project **PMC**, "pianomanuel.com"; the old empty
PIAN project was trashed), his Git repositories (starting with
`pianomanuel/ManuelOps`), and associated project metadata. Eve has no access to
Meta-the-company's internal systems, and nothing here targets them.

## Repo layout

| Path | Purpose |
|---|---|
| `docs/migration-plan.md` | The 6 requirements, broken into phases |
| `docs/field-mapping.md` | Jira → GitHub Issues field mapping |
| `docs/runbook.md` | Import workflow, testing/validation, failure handling |
| `config/field-mapping.yaml` | Version-controlled mapping (source of truth for scripts) |
| `scripts/` | Export → transform → load → validate pipeline (stubs) |
| `.github/ISSUE_TEMPLATE/` | Tracking templates per data category |

## Workflow (short version)

1. **Assess** — inventory what exists in Jira, Git, and metadata stores (template `1-data-assessment`).
2. **Map** — confirm `config/field-mapping.yaml` against real fields.
3. **Export** — read-only dumps to `exports/` (never modify sources).
4. **Transform** — normalize to GitHub Issues/PR/commit format; dry-run first.
5. **Load** — import into the GitHub org; every run is logged.
6. **Validate** — counts, spot checks, and link integrity before sign-off.

Details: `docs/runbook.md`.

## Blockers

- GitHub access token (personal access token with `repo` scope) — Robert to submit
  via the secure connector page; then this scaffold gets pushed as a new repo and
  the pipeline scripts get built out.
- Confirmation of the full source inventory (which Jira projects, which repos).

## Progress

Tracked in GitHub Issues (once the repo exists) using the templates in
`.github/ISSUE_TEMPLATE/`. Import runs log to `exports/runs/`.

# Project Trio Provisioning Template

Reproducible setup for every new project: **GitHub repo + Jira project + Confluence space**, cross-linked. Based on the USS-NIMITZ-FURY pattern (Oct 9, 2026).

## Inputs (fill these in)

| Field | Example |
|---|---|
| Project name | USS-NIMITZ-FURY |
| Short key | UNF |
| GitHub repo name | uss-nimitz-fury (lowercase, hyphens) |
| Visibility | private |
| Description | USS-NIMITZ-FURY project |

## Step 1 — GitHub repo

```bash
# Via GitHub web (signed in as pianomanuel) or API:
# POST https://api.github.com/user/repos
# { "name": "<repo>", "private": true, "description": "<desc>", "auto_init": true }
```

- [ ] Repo created at `https://github.com/pianomanuel/<repo>`
- [ ] README on `main`
- [ ] Description set

## Step 2 — Jira project

Jira → Projects → Create project → Team-managed Scrum.

- [ ] Name: `<PROJECT NAME>`, Key: `<KEY>`
- [ ] URL: `https://pianomanuel.atlassian.net/browse/<KEY>`
- [ ] Delete or keep the 4 sample issues (UNF-1..4 pattern)

## Step 3 — Confluence space

- [ ] Space created (or existing space identified)
- [ ] Homepage has a **Project links** section:
  - GitHub: `https://github.com/pianomanuel/<repo>`
  - Jira: `https://pianomanuel.atlassian.net/browse/<KEY>`
  - Confluence: `<space overview URL>`
- [ ] Existing page content preserved (append, don't replace)

## Step 4 — Cross-link verification

- [ ] GitHub repo README links to Jira project (optional)
- [ ] Jira project has GitHub app connected (GitHub for Atlassian)
- [ ] Confluence Project links section published

## Done checklist

- [ ] All three URLs recorded below
- [ ] Logged in `~/memory/<date>.md`

### Record

- GitHub:
- Jira:
- Confluence:

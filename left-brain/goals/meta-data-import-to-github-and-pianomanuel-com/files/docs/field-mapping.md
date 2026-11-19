# Jira → GitHub Issues Field Mapping

Machine-readable source of truth: `config/field-mapping.yaml`.
This doc is the human-readable companion. Confirm each row against the real
Jira fields during assessment — Jira Cloud fields vary by project.

## Issue identity

| Jira | GitHub Issues | Notes |
|---|---|---|
| Issue key (e.g. PIAN-123) | Issue title prefix `[PIAN-123]` + body footer | Original key always preserved for traceability |
| Summary | Issue title | Truncated to 256 chars max |
| Issue type (Story, Task, Bug, Epic…) | Label `type:<kind>` | Epics → GitHub issues with sub-issues, or milestones (decision needed) |
| Status (To Do, In Progress, Done…) | Label `status:<name>` | Closed in Jira → closed issue on GitHub |
| Priority | Label `priority:<name>` | |
| Labels | Labels (same names, slugified) | |
| Components | Label `component:<name>` | |
| Fix versions / Affects versions | Milestone (fix) / label `affects:<v>` | Milestones must exist before load |

## People

| Jira | GitHub Issues | Notes |
|---|---|---|
| Reporter | Body line `**Reporter:** <name>` | Real attribution only if user map exists |
| Assignee | GitHub assignee | Falls back to unassigned + `needs-owner` label |
| Watchers | Subscribed users (if mapped) | Otherwise listed in body |
| Comment authors | Comment body prefix `**<name>** (migrated)` | Unmapped users attributed in text, never impersonated |

User map lives in `config/user-map.yaml` (to be created during assessment).

## Content

| Jira | GitHub Issues | Notes |
|---|---|---|
| Description (wiki markup) | Issue body (Markdown) | Convert Jira wiki → Markdown in `transform.py` |
| Comments | Issue comments, chronological | Original timestamps noted (GitHub stamps import time) |
| Attachments | Linked from body; files to decided store | See migration plan — decide: repo, release, or external |
| Issue links (blocks, relates to) | Body section `Linked issues` with `[PIAN-123]` refs | Resolved to GitHub issue numbers post-load |
| Sub-tasks | Sub-issues (GitHub) or checklist | Decision needed during assessment |
| Custom fields | Body front-matter block `Migrated fields` | Only fields confirmed in assessment |

## Git repositories

Repos migrate as repos: `git clone --mirror` → push to the new org preserves
full history, branches, and tags. GitHub-side metadata maps separately:

| Source | Destination |
|---|---|
| Default branch | Same default branch |
| Branch protection rules | Re-created manually (documented in runbook) |
| PRs + reviews | `gh` / API import; review comments preserved as comments |
| Wiki | Separate repo `<name>.wiki` or docs folder (decision needed) |
| Releases | Re-created with assets |
| Secrets/variables | Never migrated automatically — re-entered by Robert |

## Open decisions (lock before building the transformer)

1. Epics → sub-issues vs. milestones?
2. Sub-tasks → sub-issues vs. checklists?
3. Attachment storage location?
4. Wiki → wiki repo vs. docs folder?
5. Which Jira projects and repos are actually in scope?

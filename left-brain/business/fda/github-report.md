# GitHub Report — ManuelOps Trunk

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this report claims otherwise.**

- **As-of:** 2026-09-18 22:30 EDT / 2026-09-19 02:30 UTC

## Trunk designation

- **Trunk = GitHub repo `pianomanuel/ManuelOps`, main branch** — Robert's decision, 2026-09-18.
- Microsoft compatibility preserved (per TRUNK.md notes); Azure provisioning plans untouched.

## Access method

This environment cannot present the live state (gh CLI is installed but **not authenticated** here, and browser access is unavailable to this agent). To read the live repository:

1. Authenticate: `gh auth login` (interactive), or use the Secure Vault saved github.com login via the browser session.
2. Then: `gh repo view pianomanuel/ManuelOps`

No repo state below is claimed as live-verified.

## Last known state (do NOT present as live)

- **Repo visibility:** private.
- **Main branch `site/`:** `index.html`, `board.html`, `jira-open-3d.html` present.
- **Second repo created 2026-09-18:** `pianomanuel/social-two-way` (private) with initial commits — README, DATABASE.md, test suite, `social_master.sqlite3`. Latest local commit: "Master social database: 8 tables, 3,504 social-graph rows, integrity ok".

## Build integration

- The `daily-trunk-build` cron runs daily ~6:14 AM ET (first run Sat 2026-09-19), targeting this repo's main branch.
- **Known limit:** no local checkout of `pianomanuel/ManuelOps` exists in this environment, so push steps report **"push blocked: no local checkout"** until Robert directs creating one. This is expected and by-design behavior, not a failure.

## Known limits and honesty notes

- No live GitHub read was performed for this report; figures are last-known and must be re-verified via the access method above before being quoted as current.
- Nothing has been pushed to the repo by the daily build pipeline yet (first scheduled run is Sat 2026-09-19, and it will be blocked on the missing local checkout until Robert directs otherwise).

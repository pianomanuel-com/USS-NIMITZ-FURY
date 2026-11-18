# Release Notes — ProjectDetail Page (`#/project/:key`) for the Dashboard Artifact

**Date:** 2026-09-21
**Artifact:** `dashboard` (web artifact, slug `dashboard`)
**Status:** DRAFT — source complete and typechecked; awaiting platform build (build → audit → submit) and Robert's sign-off before release

## What it is

A new project detail page in Robert's dashboard artifact. Each project gets its own page at the route `#/project/:key` (for example, `#/project/PMC`). Hash routing is used because the dashboard client is a static SPA bundle with no server-side path fallback — a deep link to `/project/PMC` would return a 404. The page is entered by selecting a project from the dashboard and returns to the dashboard through explicit back-navigation.

## What is new

1. **ProjectDetail page route — `#/project/:key`**
   - One page per project, addressed by project key in the URL hash (e.g. `#/project/PMC`; `PMC` currently resolves, any other key renders an honest "no project found" state).
   - Unknown or missing project keys render an honest empty state rather than a broken page.

2. **Project header**
   - Shows the project name, project key, and project status (status pill from the dev-lifecycle system) in a single header block at the top of the page.
   - Owner/lead is intentionally omitted — the dashboard data source does not provide it, and nothing is invented to fill the gap.
   - The snapshot's `capturedAt` timestamp and timezone are shown in the header and footer so readings are never mistaken for live data.

3. **Four tabs: Overview / Issues / Activity / Team**
   - **Overview** — project summary details.
   - **Issues** — the project's issues.
   - **Activity** — recent activity on the project.
   - **Team** — the project's team members.
   - Each tab renders a graceful empty state when its data set is empty.

4. **Back-navigation to the dashboard**
   - A clearly labeled control on the ProjectDetail page returns the user to the dashboard's project list / bridge.

5. **Live data from the dashboard snapshot**
   - Project detail content is sourced from the artifact's `getdashboard` snapshot (the PMC/dev-lifecycle panel lives inside that snapshot — there is no standalone board endpoint).
   - `capturedAt` is displayed with every reading; the snapshot refreshes on the daily-refresh cadence, so the page is honest about freshness rather than presenting itself as live.
   - Where the source has nothing usable (team members are not listed in the snapshot; the database catalog was never seeded), the page shows the section honestly as unavailable or empty — no invented data, no silent placeholders pretending to be live (consistent with the standing dashboard rule: *do not invent live integrations or sample data*).
   - The three attention items the board itself surfaces are carried into the Issues tab verbatim: the dev-lifecycle run failure (missing dev-team operating model doc), backup staleness (~45 h since Sep 19 12:42 ET), and the blocked trunk-build push (no checkout at `~/workspace/manuelops`).

## Out of scope (not in this release)

- Editing projects, issues, or team membership from the page — read-only view only.
- Changes to the dashboard landing surface (bridge, slanted menu, dark theme) — untouched by this release.

## SQA / audit

- **PMC board audit: complete.** Report: `~/workspace/ts-spaces/dashboard/audits/2026-09-21T15-25-42Z-15/pmc-board-audit.md`. No API errors, no duplicates, no pagination breakage. Findings fed into the build: the page is wired only to `getdashboard` (the database catalog action returns empty — it was never seeded — and `searchknowledge` holds only TTS records, so neither backs any section); the Lira build readings disagreed across panels (tasks record cites build 1.9, Sep 20 9:56 PM ET; systems panel shows 1.22 PASS, Sep 21 09:56 ET) and the page shows the fresher verified reading with the discrepancy noted in plain text; `capturedAt` is displayed for freshness honesty. Remaining parent-side actions: seed/refresh the database catalog (via the normal approval flow) or leave that section honestly empty; sync the stale Lira task record to 1.22.
- New-page verification: `bun run typecheck` clean (client + server, zero errors); the data path was exercised against real `getdashboard` data (all 8 systems, 3 key tasks, `capturedAt: 2026-09-21T14:53:25.791Z`); no shared-component changes, no regressions to the existing dashboard.
- No outward sends, no credential use, and no dashboard data changes were made to produce these notes.

## Signature blocks

> **Feature release approval — ProjectDetail page (`/project/:key`)**
>
> I have reviewed the release notes above and I approve this release of the ProjectDetail page for the dashboard artifact.
>
> Name: Joseph Robert Manuel, IV
>
> Signature: ________________________________________
>
> Date: ________________________________________

*Signature lines intentionally left blank. A signature is never rendered, forged, or faked by the automation — only Robert's own hand signs.*

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

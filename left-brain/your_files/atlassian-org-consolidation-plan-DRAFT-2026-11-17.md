# Atlassian Organization Consolidation — DRAFT Plan (2026-11-17)

Status: DRAFT for Robert's review. Nothing has been executed. The transfer itself is his hands in Atlassian Administration (and, if needed, an Atlassian Support request). This plan is planning only.

## Decision (confirmed by Robert, Nov 17, 2026)

- Survivor (destination): **USS-NIMITZ-FURY** — his declared top level.
- Sources to merge in: **robert-manuel** and **uss-nimitz-fury**.
- End state: one organization, USS-NIMITZ-FURY, holding all sites, products, and users.

## What consolidation does (per Atlassian's documentation)

- All products, sites, and users move from each source org into the destination org. Site URLs and apps are NOT changed; apps are unlinked from the source and relinked to the destination as-is.
- The source organization ID is deactivated after consolidation. The process is NOT reversible — the destination cannot later be split back into the original organizations.
- Site and product changes are blocked during the consolidation window (no creating/removing sites, no new app activations).
- Source org admins become org admins in the destination (and site admins for all sites). If org admin groups hold product access, a license-limit breach is possible — check before moving.
- Transferred apps remain separate instances. If both orgs had the same app, there will be multiple instances afterward; nothing is merged at the app level.

## Route decision (pending the live setup check)

Which route applies depends on each org's user-management type and site count. A check is running to record, per org: centralized vs. original user management, number of sites, and any Guard Premium / Collection presence.

- Route A — Self-service "Transfer apps": applies when the orgs do NOT have centralized user management. Steps: Atlassian Administration → select the org you no longer want → Organization settings → Profile → Transfer apps → pick the destination → review → confirm. Requires org admin in BOTH orgs. Permanent, cannot be undone.
- Route B — Atlassian Support consolidation request: applies when orgs HAVE centralized user management. Support performs the merge (Phase 1 userbase merge, ~1–4 hours depending on userbase size; Phase 2 Teamwork Graph merge). Atlassian notes new consolidation workflows, including self-service options for eligible organizations, rolled out from October 19, 2026 through October–December 2026 — availability depends on org type and configuration. The old request process stopped accepting new requests September 18, 2026.
- Blockers that force the Support route or block merging: multiple sites in either org combined with centralized user management; any current or past Atlassian Guard Premium trial/subscription (configurations cannot be transferred); an Atlassian Collection on the org.

## Eve invite — handle explicitly

- Eve (pianomanuel+eve@gmail.com) was invited to the **robert-manuel** org and is still Invited, not Active.
- Do the Eve password step BEFORE consolidation if possible: an Active Eve user merges with the userbase. If consolidation happens first, re-issue the invite under USS-NIMITZ-FURY afterward and complete the password step there.
- Do NOT let the invite get lost in the move: verify Eve's status in the destination directory after each source org merges.

## Step-by-step (his hands, in order)

1. Confirm org admin in all three orgs (Robert is org admin; verify in each org's Administration → Directory/Settings).
2. Record the live setup per org (check running): user-management type, site count, Guard Premium / Collection presence. This picks Route A or B per source org.
3. Remove any org-admin role from anyone who should not become an admin of everything (only Robert holds admin today — verify, don't assume).
4. Back up first: export the Jira USS issue list and confirm the Confluence spaces inventory is on file locally before any transfer. (Backups rule: never overwrite an existing backup; new dated names.)
5. Merge ONE source org first (suggest robert-manuel, the smaller footprint), verify, then merge the second (uss-nimitz-fury). Do not run both at once.
6. For the chosen route, execute the transfer (Route A self-service clicks, or Route B Support request) and wait out the window without touching sites or products.
7. Verify after each merge: destination org shows the transferred sites with unchanged URLs; users and groups present; Jira projects and Confluence spaces intact; Eve's status correct in the destination directory.
8. Only after both merges verify: confirm the source orgs are deactivated/removed, and re-check the top-level org home loads.

## Sources (Atlassian documentation, read Nov 17, 2026)

- Organization consolidation guide: https://support.atlassian.com/atlassian-cloud/kb/atlassian-organization-consolidation-guide/
- Can I merge my Atlassian organizations?: https://support.atlassian.com/organization-administration/docs/should-i-merge-my-atlassian-organizations/
- Transfer all apps to another organization: https://support.atlassian.com/organization-administration/docs/transfer-products-to-another-organization/

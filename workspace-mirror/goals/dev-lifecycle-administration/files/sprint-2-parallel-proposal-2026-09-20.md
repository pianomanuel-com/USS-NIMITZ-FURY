# Sprint 2-parallel — Mira cards + photo metadata (proposal, 2026-09-20)

**Status: PROPOSED, NOT CREATED.** Needs Robert's approval of name and dates
before any Jira sprint is created. Creation requires a browser-task-capable
agent; check-only login rules apply (reuse SSO session, never submit forms).

## Why a second parallel sprint
Sprint 1 (Sep 20 – Oct 4, 2026, "Verify, decide, prepare") is fully loaded with
the 49 change-request tasks (PMC-78..PMC-126). Robert ordered the new Mira
cards and the photo tag/metadata work tracked separately, in parallel — not
piled onto Sprint 1.

## Proposed sprint
- **Name:** Sprint 2-parallel — Mira cards + photo metadata
- **Dates:** Sep 21 – Oct 4, 2026 (parallel to Sprint 1; same end date so both
  close together for Robert's review)
- **Goal:** Lock down the Mira/web-app card specs and ship the read-only photo
  tag inventory, all gated on the social-two-way breach fix.

## Proposed scope (all items gated — nothing starts until Robert confirms the breach fix)
1. MIRA-00 (gate): verify local social-two-way DB history purge — Highest
2. MIRA-01: new Mira card for Robert (admin), security-team override included — High
3. MIRA-02: new Mira cards for security team (needs Robert to name members) — High
4. MIRA-03: web-app lockdown cards for all team seats — Medium
5. MIRA-04: attach MIRA-01..03 to this sprint — Medium
6. Photo tag logical model + read-only tag log — DONE 2026-09-20
   (`~/workspace/goals/photo-library-dedupe-and-sync-fix/files/photo-tags-logical-model-2026-09-20.md`)

## Open questions for Robert
1. Approve the sprint name "Sprint 2-parallel — Mira cards + photo metadata"?
2. Approve dates Sep 21 – Oct 4, 2026 (parallel to Sprint 1)?
3. Who is the security team (names) for override abilities and card rollout?
4. Confirm when the local social-two-way breach fix is done so MIRA-00 can be verified.

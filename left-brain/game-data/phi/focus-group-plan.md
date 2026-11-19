# Focus Group — Doctor Portal Testing

**Roster: EMPTY.** Member names come only from Robert. The `focus_group_roster`
table holds 0 rows until then.

## Purpose
Test the private doctor portal demo shell (`doctor-portal-private-demo`)
before any real patient data exists: navigation, empty states, masked-data
views, and the honesty banners. The group validates that the portal never
implies real clinical capability.

## Rules (non-negotiable)
1. **Synthetic data only in sessions.** Testers see the 3 labeled SYNTHETIC
   rows or the honest empty state. No real PHI — none exists.
2. **Consent required.** Every member signs (or gives recorded verbal) consent
   to participate; `consent_type='focus_group'` recorded in `consents` before
   their first session.
3. **Private.** Nothing leaves the workspace. No screenshots shared, no health
   information discussed outside the session.

## Session outline (60 minutes)
1. **Welcome + rules** (10 min) — synthetic-only, consent check, privacy rules.
2. **Guided walkthrough** (20 min) — portal home → masked research view →
   real-data empty state → audit view.
3. **Task round** (15 min) — each tester finds: (a) the SYNTHETIC label,
   (b) the "No patient data on file" state, (c) the demo-shell honesty banner.
4. **Debrief** (15 min) — what confused you? What implied more than it should?
   Findings go to Ruth (Senior QA) for the V&V record.

## Roles
- **tester** — walks the portal, reports findings
- **clinician** — judges clinical honesty (would a doctor be misled?)
- **observer** — notes only, no interaction

## Roster table
`focus_group_roster`: `member_ref` (opaque token until Robert supplies names),
`role`, `consent_status` (pending → granted/declined), `data_class`.
Current rows: **0**.

## After sessions
Ruth signs off on findings; fixes go through the normal build cycle. The group
reconvenes only on Robert's direction.

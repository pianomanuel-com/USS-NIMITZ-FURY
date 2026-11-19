# Jira Report — Project PMC (pianomanuel.atlassian.net)

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this report claims otherwise.**

- **As-of:** 2026-09-18 22:30 EDT / 2026-09-19 02:30 UTC
- **Verification basis:** last live-verified via browser SSO session before 22:18 EDT; final browser-task confirmation for in-flight items is pending.

## Summary counts

| Measure | Value | As-of / basis |
|---|---|---|
| Open issues (PMC project) | **72** | Live-verified 2026-09-18 before 22:18 EDT; all To Do / Unassigned / Unresolved |
| New change-request Tasks in flight (CR-01..CR-50 minus CR-14) | **49** | Staged payload, browser creation task started ~22:25 EDT 2026-09-18; final confirmation pending |
| Expected open-issue count on completion | **121 (72 + 49)** | As-of-generation-time estimate; re-verify before reuse |
| Active sprint | **None** | Future sprints exist but are empty: PMC Sprint 1, Pre Release, Go Live |

## Burn-down status

- Burn-down epic **PMC-66** with tasks **PMC-67..PMC-76** sits at the top of the trunk queue (`~/workspace/queues/trunk-queue.md`), per Robert's priority order.
- All issues remain in the backlog; nothing has been moved into a sprint.

## Change-request creation status

- 50 CRs drafted and grounded in the real backlog (payload: `~/workspace/goals/dev-lifecycle-administration/files/change-requests-50-jira-payload.md`).
- **CR-14 was NOT created as a new issue** — it overlapped existing PMC-67 and was linked to it instead of duplicated.
- A separate browser task began creating the 49 remaining CRs (CR-01..CR-50 except CR-14) starting ~22:25 EDT 2026-09-18; expected keys PMC-78+. The final confirmation of that task is pending — the count above is expected, not confirmed.
- Queues created alongside: `~/workspace/queues/trunk-queue.md`, `~/workspace/queues/non-trunk-queue.md`, `~/workspace/queues/bug-kill-queue.md` (honest: 0 Bug-typed open issues exist; nothing invented).

## Sprint policy

- **Robert alone decides when a sprint starts. No sprint is active.**
- The `weekly-pmc-sprint` cron — which would have auto-created and auto-started Jira sprints every Monday — was **DISABLED** (2026-09-19, reason: auto-starting sprints without Robert's direction violates the policy).
- The weekly bug-kill triage cron (`weekly-bug-kill-triage`, Fridays 4:00 PM ET, first run Fri 2026-09-25) is scheduled but was never authorized to move or close issues; triage reporting only.

## Change history (Jira-scoped)

| UTC | Event |
|---|---|
| 2026-09-19T02:18Z | Epic PMC-77 "AI Exchange — Concentric Circles of Joy" created (2026-09-18 ~22:18 EDT). |
| 2026-09-19T02:19Z | Robert ordered the epic killed ("kill unnecessary epic"). |
| 2026-09-19T02:19:57Z | PMC-77 verified childless and permanently deleted. Net effect on open-issue counts: zero. |
| 2026-09-19T02:25Z | 50 CRs drafted; CR-14 linked to PMC-67 instead of created; 3 queues created; weekly-bug-kill-triage cron registered. |
| 2026-09-19T02:30Z | weekly-pmc-sprint auto-sprint cron disabled (sprint starts are Robert's call only). |
| 2026-09-18 ~22:25 EDT | Browser task began creating 49 CR Tasks (expected PMC-78+). Confirmation pending. |

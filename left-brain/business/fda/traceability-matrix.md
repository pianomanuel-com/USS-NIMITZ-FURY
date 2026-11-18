# Traceability Matrix — Hazards to Mitigations to Verification

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this matrix claims otherwise.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-29 14:56 EDT / 2026-09-29 18:56 UTC
- **Reading this matrix:** each hazard from `hazard-analysis.md` traces to its
  designed-in mitigation and to the verification activity that would confirm the
  mitigation. Verification status is honest: **almost everything here is PLANNED,
  not performed.** Nothing in this set has been released, and no verification
  results exist yet. A "PLANNED" activity must be executed and recorded before the
  related feature ships.

| Hazard | Mitigation (designed in) | Verification activity | Status |
|---|---|---|---|
| H-01 empty-list call button | Button inactive until ≥1 contact exists; empty state says "no contacts yet" | UI dry run: empty list → button inactive, message shown | PLANNED |
| H-02 stale contact number | Contacts protected; changes need Robert's approval; scheduled review prompt | Review-procedure walkthrough with Robert; contact-change log inspection | PLANNED |
| H-03 accidental tap | One-tap by design; confirm-step choice open | **Design decision needed from Robert first**; then UI dry run of chosen design | BLOCKED on Robert's call |
| H-04 misread as diagnosis | "Notes, not scores, not a diagnosis" on every surface; notes-only schema | Labeling review: every question surface checked for the statement; schema inspection confirms no scoring fields | PLANNED (schema inspection: DONE 2026-09-29 — `check_responses.response` is free text; no score columns exist) |
| H-05 notes exposure | No PHI by design; Robert's systems only; encrypted backups | Backup/encryption procedure check; access review | PLANNED |
| H-06 safety-question misuse | Question phrased as a prompt to notice, not an accusation | Labeling review of Q6 wording with Robert | PLANNED |
| H-07 Medicare confusion | "Not affiliated with the federal Medicare program" stated on the directory | Labeling review: statement present on the directory surface | PLANNED |
| H-08 stale provider number | Re-verify every number before live use; never invent numbers | Number re-verification pass against public directories before release; dated record kept | PLANNED |
| H-09 stale responder number in emergency | Re-verify before live use; 911/988 primary (carrier-routed) | Number re-verification pass before release; dated record kept; **residual Critical risk needs Robert's explicit acceptance** | PLANNED |
| H-10 UI fumble delays 911 | 911/988 biggest targets; familiar-call-first design | Timed UI dry run: break-glass → 911 dial target reachable without confusion | PLANNED |
| H-11 accidental break-glass activation | Break-glass frame + deliberate expand before dial targets | UI dry run: accidental-press handling observed | PLANNED |
| H-12 yellow-chat presented as working | Feature absent; must never be presented as functional | Design review: no yellow-path chat affordance ships until built | ELIMINATED by design (feature absent) |
| H-13 data loss | Encrypted backups; backup prior to major changes | Backup/restore drill | PLANNED |

## Verification log (results go here when performed)

_No verification results recorded yet. When an activity above is executed, its
date, method, result (pass/fail), and any follow-up are entered here — newest first._

## Traceability notes

- H-04's schema half is the only verification with a completed step, because it is
  a read of existing design (free-text response column, no scoring) rather than a
  test of behavior.
- H-03 cannot proceed to verification until Robert decides the confirm-step question.
- H-09 and H-10 cannot close until Robert explicitly accepts the Critical residual
  risks (per `risk-management-plan.md` acceptability rule).
- Software safety classes (S-01…S-04) trace to these same hazards; see
  `software-safety-classification.md`.

# Risk Management Plan — Care Products (Class II and below)

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this plan claims otherwise.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-29 14:56 EDT / 2026-09-29 18:56 UTC
- **Scope:** the four care-product data/UI items at Class II risk level and below —
  Care Circle one-tap call, Financial Check-In, Medicare Home Health directory,
  Emergency break-glass UI (911/988 + responder links + urgent note).
  The yellow-path chat ("I need to speak to someone now") is **future wiring, not built**,
  and is out of scope until it exists.
- **Structure note:** This plan follows an ISO 14971-style structure
  (plan → hazard identification → risk estimation → risk control → residual-risk
  evaluation → production/post-production monitoring) as a documentation exercise only.
  It is not a certified ISO 14971 risk management file.

## 1. Risk management process

1. **Plan** (this document): define roles, criteria, and activities.
2. **Hazard identification**: see `hazard-analysis.md`. Hazards are grounded only in
   features that actually exist in the four sources above. Nothing is invented.
3. **Risk estimation**: qualitative severity × probability (see acceptability criteria).
   No numeric incident data exists; estimates are engineering judgment, labeled as such.
4. **Risk control**: mitigations designed into the product (e.g., "re-verify before live
   use" rules, non-diagnostic labeling, empty-list gating). See `hazard-analysis.md`.
5. **Residual risk evaluation**: each hazard carries a residual-risk statement after
   controls. Anything not acceptable to Robert does not ship.
6. **Verification of controls**: see `traceability-matrix.md`. Most verification is
   **planned, not performed** — marked explicitly.
7. **Post-production monitoring**: any real-world issue (wrong number dialed, stale
   directory entry found, user confusion) is logged in the audit DB and triggers a
   hazard-analysis update before any fix ships.

## 2. Roles and responsibilities

| Role | Held by | Responsibility |
|---|---|---|
| Owner / final authority | Robert | Accepts or rejects every residual risk. Nothing ships without his call. Holds all keys; patient tables stay empty on his standing order. |
| Operator / risk manager | Eve | Maintains this plan, the hazard analysis, and the traceability matrix. Runs verification activities. Never alters contacts or responder numbers without Robert. |
| (No other roles staffed) | — | There are no employees, clinicians, or QA staff on this project. Any future staffing is Robert's decision and is recorded here when it happens. |

## 3. Risk acceptability criteria (qualitative)

Severity levels:

- **Negligible** — inconvenience only (e.g., a stale directory entry the user notices).
- **Minor** — temporary wrong action, easily corrected (e.g., misread check-in note caught by the family member who wrote it).
- **Major** — help delayed or wrong party contacted in a non-emergency context.
- **Critical** — emergency call misdirected, obstructed, or not placed when needed.

Probability levels: **Improbable / Remote / Occasional** (judgment-based; no field data exists).

Acceptability rule: **Critical-severity risks are acceptable only when reduced to
Improbable/Remote by verified controls AND explicitly accepted by Robert.**
Major-severity risks require a designed-in control and Robert's awareness.
No risk is "accepted" by silence — acceptance is his explicit call, recorded with a date.

## 4. Lifecycle activities

| Phase | Activity | Status as of this plan |
|---|---|---|
| Design | Hazard analysis per feature | Done — `hazard-analysis.md` |
| Design | Intended-use / non-indication statements | Done — `intended-use.md` |
| Design | Software safety classification rationale | Done — `software-safety-classification.md` |
| Design | Device classification rationale (I / II / non-device) | Done — `device-classification-rationale.md` (documentation only, not a regulatory determination) |
| Verification | Control verification (dry runs, number re-verification, labeling review) | **Planned, not performed** — see `traceability-matrix.md` |
| Release | Robert's release call per product | Not granted; nothing is live |
| Post-release | Issue logging → hazard review → fix | Procedure defined; no post-release data exists |

## 5. Non-negotiable standing rules (from Robert)

- Zero cloud spend without Robert.
- Patient tables stay empty; no real PHI is stored, anywhere, ever, without his key and explicit direction.
- Contacts are protected; every modification requires his explicit approval.
- Never invent responder, provider, or contact numbers. Re-verify every number before live use.
- The yellow-path chat is not built and must never be presented as functional.
- Public-facing text about Robert comes from Robert only.

## 6. Review

This plan is reviewed whenever a feature changes, a hazard is added, or Robert asks.
Reviews are recorded in `change-log.md` with UTC timestamps.

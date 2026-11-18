# Software Safety Classification — Care Products

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this classification claims otherwise.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-29 14:56 EDT / 2026-09-29 18:56 UTC
- **Method:** IEC 62304-style software safety classes, applied as a documentation
  exercise to the software items in the care-product set. Classes are assigned from
  the hazard analysis (`hazard-analysis.md`); where the analysis changes, the class
  is revisited. This is not a certified IEC 62304 classification.

Class definitions used (plain language):
- **Class A** — no injury or damage to health is possible from a software failure.
- **Class B** — non-serious injury is possible from a software failure.
- **Class C** — death or serious injury is possible from a software failure.

---

## Classification table

| # | Software item | What it does | Class | Rationale (tied to hazard analysis) |
|---|---|---|---|---|
| S-01 | Financial Check-In app logic (questions, session/response recording) | Records family notes; no scoring, no diagnosis | **A** | Failure modes (H-04 misread as diagnosis, H-05 exposure) are mitigated by design — notes-only schema, non-diagnostic labeling, no PHI stored. No injury or damage to health is possible from the software itself. |
| S-02 | Medicare Home Health directory rendering | Displays a static local provider list | **A** | Failure modes (H-07 Medicare confusion, H-08 stale number) produce misplaced trust or a failed call, not injury. Data-quality hazard handled by the re-verification rule, which sits outside the software. |
| S-03 | Care Circle one-tap dial | Dials a stored contact on tap | **B** | Failure modes (H-02 stale number, H-01 empty list, H-03 accidental tap) can delay help or contact the wrong party in a non-emergency care context — non-serious injury possible. Controls: protected contacts, empty-list gating; H-03 confirm-step choice is open and needs Robert's call. |
| S-04 | Emergency break-glass dial UI (911/988 + responder links + urgent note) | Presents large-target emergency dial actions | **C** | Failure modes H-09 (stale responder number in an emergency) and H-10 (UI fumble delaying a 911 call) carry Critical severity — death or serious injury is possible if the software misdirects or obstructs an emergency call. Controls: re-verification rule, 911/988 as primary carrier-routed paths, familiar-call-first design. Residual Critical risks require Robert's explicit acceptance (see hazard analysis). |
| S-05 | Yellow-path chat | — | **Not classified** | Not built. Must never be presented as functional. If ever built, classification is reassessed from a new hazard analysis before any design is finalized. |

## Notes

- The Class C assignment for S-04 is the honest reading of H-09/H-10 and is exactly
  why the standing rules exist: re-verify before live use, never invent numbers,
  Robert accepts Critical residual risks explicitly or the feature does not ship.
- S-01's Class A depends on the non-diagnostic labeling holding on every surface;
  if scoring or interpretive features were ever added, S-01 would be reclassified.
- No software item in this set performs monitoring, diagnosis, or therapy — which
  bounds the classifications above and is consistent with the device rationale in
  `device-classification-rationale.md`.

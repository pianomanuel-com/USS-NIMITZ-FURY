# Hazard Analysis — Care Products (Class II and below)

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this analysis claims otherwise.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-29 14:56 EDT / 2026-09-29 18:56 UTC
- **Method:** ISO 14971-style hazard identification, qualitative severity/probability.
  Every hazard below is grounded in a feature that actually exists in the four
  care-product sources. No vendors, incidents, numbers, or history are invented.
  Patient tables are empty; no PHI (real or synthetic) appears in this analysis.

Severity scale: Negligible / Minor / Major / Critical (see `risk-management-plan.md`).
Probability scale: Improbable / Remote / Occasional (judgment-based; no field data exists).

---

## A. Care Circle one-tap call
*Source: `~/workspace/game-data/care-circle/` — reach list for nurse, loved ones,
trusted financial advisor, bank. **The list is EMPTY as of this writing** (names and
numbers come only from Robert). The one-tap call button is a queued UI feature that
activates only once contacts exist.*

| # | Hazard | Foreseeable sequence | Harm | Sev / Prob (pre-control) | Mitigations designed in | Residual risk |
|---|---|---|---|---|---|---|
| H-01 | Call button offered with an empty reach list | User taps "call nurse"; no number exists; nothing happens or an error shows | Confusion; false sense of a safety net | Minor / Occasional | Button stays inactive until at least one contact exists; empty state says plainly "no contacts yet — add them first" | Minor / Improbable — accepted pending Robert's review |
| H-02 | One-tap dial reaches a stale/wrong number | Contact changed numbers; stored number not updated; user taps and reaches a stranger | Wrong party contacted; help delayed | Major / Remote | Contacts are protected — every modification needs Robert's explicit approval (standing rule); review prompt on a schedule Robert sets | Major / Remote — accepted pending Robert's review |
| H-03 | Accidental tap places an unintended call | One-tap design means no confirmation step | Unwanted call to nurse/loved one | Minor / Occasional | Design choice recorded: one-tap is the point (speed in a care moment); Robert decides whether a confirm step is added | Minor / Occasional — **open, needs Robert's call** |

## B. Financial Check-In
*Source: `~/workspace/game-data/financial-check/` — 8 seeded plain-language questions
(bills, accounts, cash, safety, confidence). Responses are notes, never scores, never
a diagnosis. No PHI is stored. Standing rule: family/caregiver check-in log, NOT a
medical or diagnostic instrument.*

| # | Hazard | Foreseeable sequence | Harm | Sev / Prob (pre-control) | Mitigations designed in | Residual risk |
|---|---|---|---|---|---|---|
| H-04 | Check-in responses misread as a medical/cognitive diagnosis | Family member treats "no" answers as evidence of impairment | Unwarranted medical conclusions about a person | Major / Remote | Every surface carrying the questions states plainly: "notes, not scores, not a diagnosis"; schema stores free-text notes only, no scoring fields exist | Major / Improbable — accepted pending Robert's review |
| H-05 | Check-in notes exposed to the wrong person | Notes about money handling are sensitive family information | Privacy harm | Minor / Remote | No PHI stored by design; access limited to Robert's own systems; encrypted backups only | Minor / Improbable — accepted pending Robert's review |
| H-06 | Safety question (Q6: "Has anyone new asked you for money…") acted on without care | A "yes" answer prompts confrontation with the named person | Family conflict based on an unverified note | Minor / Remote | Question is phrased as a prompt to notice, not an accusation; notes field encourages context | Minor / Remote — accepted pending Robert's review |

## C. Medicare Home Health directory
*Source: `~/workspace/game-data/medicare-home-health/` — directory of 6 providers
(3 home health agencies + 3 funeral homes, Moon Township, PA, found via public web
search 2026-09-18). NOT affiliated with the federal Medicare program. No live
integration with Medicare, insurers, banks, or providers.*

| # | Hazard | Foreseeable sequence | Harm | Sev / Prob (pre-control) | Mitigations designed in | Residual risk |
|---|---|---|---|---|---|---|
| H-07 | User mistakes the directory for the federal Medicare program | Name contains "Medicare"; user assumes official affiliation | Misplaced trust; wrong expectations of coverage | Minor / Occasional | Directory states plainly it is a local contact list, not affiliated with the federal Medicare program | Minor / Improbable — accepted pending Robert's review |
| H-08 | Stale provider phone number dialed | Provider changed numbers after the 2026-09-18 verification | Call fails or reaches the wrong business | Negligible / Occasional | Standing rule: re-verify every number before live use; never invent provider numbers | Negligible / Remote — accepted pending Robert's review |

## D. Emergency break-glass UI
*Source: `~/workspace/game-data/emergency-responders/` — local dispatch responders
(911/988 and Moon Township numbers, verified against public directories 2026-09-18;
**re-verify before live dispatch use**). UI: break-glass button, direct 911/988 links,
downloadable timestamped urgent note. The yellow-path chat ("I need to speak to
someone now") is **future wiring — not built**.*

| # | Hazard | Foreseeable sequence | Harm | Sev / Prob (pre-control) | Mitigations designed in | Residual risk |
|---|---|---|---|---|---|---|
| H-09 | Stale responder number dialed in an emergency | Number changed after the 2026-09-18 verification; user taps and reaches a dead/wrong line | Emergency help delayed | Critical / Remote | Standing rule: re-verify every responder number before live use; never invent numbers; 911/988 are the primary paths (carrier-routed, not stored) | Critical / Improbable — **requires Robert's explicit acceptance** |
| H-10 | User fumbles the break-glass UI instead of calling 911 directly | Novel UI in a panic moment costs seconds | Emergency help delayed | Critical / Remote | UI keeps 911/988 as the biggest, simplest targets; urgent note is secondary; design favors the familiar phone call | Critical / Improbable — **requires Robert's explicit acceptance** |
| H-11 | Accidental break-glass activation | Industrial-style button pressed unintentionally | Accidental 911 call | Major / Remote | Break-glass frame + deliberate expand action before any dial target is shown | Major / Improbable — accepted pending Robert's review |
| H-12 | Yellow-path chat presented as if it works | User taps "I need to speak to someone now" expecting a responder | Person in need gets no response | Critical / Occasional (if shipped as-is) | **The chat is not built and must never be presented as functional.** Until built, the yellow path offers calls/texts/note only | Eliminated by design (feature absent) — re-assess if the chat is ever built |

## E. Cross-cutting

| # | Hazard | Foreseeable sequence | Harm | Sev / Prob (pre-control) | Mitigations designed in | Residual risk |
|---|---|---|---|---|---|---|
| H-13 | Data loss of care records | Device/storage failure without a backup | Family notes and reach list lost | Minor / Remote | Encrypted backups per Robert's standing backup rule; backup prior to major changes | Minor / Improbable — accepted pending Robert's review |

## Residual-risk summary

- **H-03, H-09, H-10** need Robert's explicit call before anything ships
  (H-03: confirm-step design choice; H-09/H-10: Critical severity acceptance).
- All other residual risks are documented as accepted-pending-review; none are live,
  because nothing in this set has been released.
- Any new hazard, incident, or feature change reopens this analysis before release.

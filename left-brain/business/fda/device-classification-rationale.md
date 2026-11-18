# Device Classification Rationale — Care Products (Class II and below)

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this rationale claims otherwise. This is NOT a regulatory
> determination — a real classification decision requires qualified regulatory
> counsel and, where applicable, FDA review.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-29 14:56 EDT / 2026-09-29 18:56 UTC
- **Scope:** the four care-product items. Reasoning is plain-language and tied to
  what the products actually do (see `intended-use.md`).

## Working principle

FDA device classification turns on what a product **does**: does it diagnose,
treat, mitigate, or monitor disease or a medical condition? A product that only
stores notes, lists contacts, or dials the phone — with no disease claims and no
physiological function — does not present the profile of a regulated device, and
certainly not of a Class II device. The rationales below apply that principle to
each item. None of them diagnose, treat, or monitor anything.

## Rationale table

| # | Product | Assessment | Plain-language reasoning |
|---|---|---|---|
| D-01 | Financial Check-In | **Non-device** (general wellness / family notes) | A notes log for everyday money questions. No disease claims, no scoring, no diagnosis, no physiological measurement. Comparable in kind to a general-wellness journal. The non-diagnostic labeling is load-bearing: if interpretive or scoring features were added, this assessment would be redone. |
| D-02 | Medicare Home Health directory | **Non-device** (information directory) | A static list of local business contact information. Provides no medical advice, recommendation, or treatment function. Explicitly not affiliated with the federal Medicare program. |
| D-03 | Care Circle one-tap call | **Non-device** (communication aid) | A speed-dial for chosen contacts. Does not monitor, diagnose, or treat; does not detect emergencies or summon help on its own. A communication convenience, not a medical function. |
| D-04 | Emergency break-glass UI | **Non-device, borderline Class I if ever regulated** | A UI that helps the user dial existing public emergency numbers (911/988) and view verified local responder contacts. It does not monitor patients, does not triage, does not advise. The closest regulated analog would be a low-risk emergency-call accessory (Class I territory) — but as designed, with no medical function, the honest working read is non-device. The Critical-severity hazards (H-09, H-10) are about **misdirection of an emergency call**, which is why the software safety class is C even though the device read is non-device: the two classifications answer different questions. |
| D-05 | Yellow-path chat (future) | **Out of scope — not built** | If ever built as crisis communication, its classification would need fresh analysis (a live crisis-response function raises different questions than a dial pad). Not assessed further until it exists. |

## What would change these assessments

- Adding diagnosis, scoring, triage, monitoring, or treatment advice to any item.
- Adding physiological measurement (sensors, health-data interpretation).
- Making disease or efficacy claims in labeling or marketing.
- Building the yellow-path chat as a live response service.

Any of the above reopens this rationale **and** the hazard analysis before design proceeds.

## Standing caution

Robert's standing rule governs regardless of classification: documentation only,
never filed, never claimed as clearance or approval. Classification curiosity does
not authorize marketing any product with medical claims.

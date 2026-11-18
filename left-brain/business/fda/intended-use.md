# Intended Use — Care Products (Class II and below)

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in these statements claims otherwise.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-29 14:56 EDT / 2026-09-29 18:56 UTC
- **Scope:** intended-use / indications-for-use style statements for the four
  care-product items, plus explicit non-indications (what the products do NOT do).
  Written in the style of device labeling documentation; not a regulatory filing.

---

## 1. Care Circle one-tap call

**Intended use:** A personal reach list that lets the user call chosen people —
nurse, loved ones, trusted financial advisor, bank — with one tap from the patient
app. The reach list is empty until Robert provides names and numbers; the call
button activates only once contacts exist.

**Non-indications (what it does NOT do):**
- Does not monitor health, detect emergencies, or summon help on its own.
- Does not replace calling 911 in an emergency.
- Does not verify that a contact is available or will answer.

## 2. Financial Check-In

**Intended use:** A plain-language family/caregiver check-in log for everyday money
management (bills, accounts, cash, safety, confidence — 8 seeded questions).
Sessions and responses are recorded as notes for the family.

**Non-indications (what it does NOT do):**
- **Not a medical, diagnostic, or cognitive instrument.** Responses are notes,
  never scores, never a diagnosis. No scoring fields exist in the design.
- Does not assess capacity, competence, or fitness to manage finances.
- Does not store PHI.

## 3. Medicare Home Health directory

**Intended use:** A local contact directory of home health agencies and funeral
homes in the Moon Township, PA locality (6 providers as of 2026-09-18), for the
user's reference.

**Non-indications (what it does NOT do):**
- **Not affiliated with the federal Medicare program.** It is a local contact list.
- No live integration with Medicare, insurers, banks, or providers.
- Does not recommend, rate, or endorse any provider.
- Phone numbers must be re-verified before live use; the directory makes no claim
  that numbers are current.

## 4. Emergency break-glass UI

**Intended use:** A break-glass emergency control that gives the user immediate,
large-target access to dial 911 / 988 and to reach verified local dispatch
responders (Moon Township, PA), plus a downloadable timestamped urgent note.
The primary path is the familiar phone call.

**Non-indications (what it does NOT do):**
- Does not detect emergencies or place calls automatically.
- Does not provide medical advice or triage.
- The yellow-path chat ("I need to speak to someone now") is **not built** and is
  not part of this intended use. Until it exists, the yellow path offers
  calls, texts, and the urgent note only — never a live chat presented as functional.
- Responder numbers were verified 2026-09-18 and must be re-verified before live
  dispatch use.

---

## Labeling note

Each product's user-facing surface must carry its non-indications in plain language
(e.g., "notes, not a diagnosis" on the check-in; "not affiliated with federal
Medicare" on the directory; "call 911 first" framing on the break-glass UI).
Labeling text is drafted from Robert's own standing rules and is subject to his
review before anything ships.

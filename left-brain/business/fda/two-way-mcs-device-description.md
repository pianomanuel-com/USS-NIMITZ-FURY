# Two-Way MCS — Device/Function Description (DRAFT)

> **DRAFT — DOCUMENTATION ONLY. This is an internal working draft, not a design
> commitment and not a regulatory filing. Nothing here has been filed with the
> FDA. ManuelOps is NOT FDA cleared or approved, and nothing in this draft claims
> otherwise.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-30 01:20 EDT / 2026-09-30 05:20 UTC
- **Status:** DRAFT for Robert's review. The concept, the name, and every
  requirement below need his confirmation before any design proceeds.

## 1. Term flag

**"Two-way MCS" is Robert's term** (Sep 30, 2026, ~00:50 EDT). This draft
interprets it as a **hospital two-way messaging/communication system for the
patient beta**: messages flowing in both directions between the patient (app user)
and the care team / hospital staff. If Robert meant something else by "MCS," this
draft is wrong and must be rewritten from his definition.

## 2. Concept (as interpreted)

A messaging channel inside the patient-beta app that lets:

- the **patient** send a message to their care team (non-emergency check-ins,
  questions, status updates), and
- the **care team / hospital** send a message back to the patient (appointment
  reminders, care instructions, follow-up questions),

with both sides seeing delivery state. It is **not** the one-way break-glass
dial-out (which calls 911/988), and it is **not** the unbuilt yellow-path crisis
chat (which the hazard analysis keeps out of scope until built).

## 3. Draft intended use

A two-way messaging aid that helps a patient and their care team exchange
non-urgent care-related messages, with visible delivery state and a defined
escalation path when messages go unanswered.

## 4. Draft non-indications (what it does NOT do)

- Does not detect emergencies and does not summon help on its own.
- Does not replace calling 911 in an emergency; emergency use is out of scope.
- Does not provide medical advice, triage, or diagnosis.
- Does not guarantee that a message is read or acted upon — "sent" and
  "delivered" are transport states, not clinical acknowledgments.
- Does not store PHI beyond what Robert's data rules allow (to be specified).

## 5. Open design questions (need Robert's calls)

1. **Escalation:** what happens when a message goes unanswered, and after how
   long? (Fallback to a phone call? To 911? Nothing?) — highest-risk decision.
2. **Identity:** how are the patient and each care-team member verified on both
   ends? What prevents a message reaching the wrong person?
3. **Delivery guarantees:** latency bounds, offline/queued behavior, retry rules,
   and what the user sees while a message is unsent.
4. **Read receipts:** shown or not? (False assurance is a known hazard —
   see gap analysis §C.)
5. **Retention:** how long messages are kept, who can delete them, audit logging.
6. **Scope boundary:** exactly how this differs from the yellow-path crisis chat,
   and whether building this reopens the D-05 classification question (it does —
   per the standing rule in `device-classification-rationale.md`).

## 6. What must happen before design

- Robert confirms the term and the concept (§1–§2).
- Hazard analysis extended with the two-way messaging hazards (gap analysis §C.2).
- `device-classification-rationale.md` and `software-safety-classification.md`
  reassessed for the new function.
- Requirements written with unique IDs and traced to hazards and verification
  (see `software-requirements-outline.md`).

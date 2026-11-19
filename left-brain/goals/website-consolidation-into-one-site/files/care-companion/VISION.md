# Care Companion Vision

Demo and documentation only. Not a medical device. Gives no medical advice.

## The vision, in the captain's words

Help people who are suffering with age degenerative mental loss and
disability to access their doctors.

The captain's standing mission: "My mission is to help others." The Care
Companion is that mission pointed at one of the hardest problems he knows
firsthand — when memory and clarity fade, reaching your doctor gets harder
exactly when it matters most.

## The AI companion character concept

An animated story character the patient talks to — a friendly face on the
screen, not a form to fill out. One stop for daily needs:

- **How-are-you check-ins** — a gentle daily conversation: how are you
  feeling, what kind of day is it. No scores, no tests, just being asked.
- **Medication reminders** — a nudge at the right time, and a simple
  confirmation when today's medications are taken. Never dosage advice,
  never medical guidance — just the reminder.
- **Preparing questions for the doctor** — before a visit, the companion
  helps the patient collect their questions into a plain printable list,
  so nothing important gets lost between home and the exam room.
- **Calling for help** — one clear path to emergency guidance: call 911,
  or reach a trusted contact the family sets up. The demo never fakes a
  call and never pretends help is on the way.

The character speaks in warm, person-centered language. It never mocks,
never talks down, and never makes clinical pronouncements. It is a
companion, not a clinician.

## Zoom integration plan (honest version)

Telehealth visits are the point — the companion should be able to sit
with the patient right up to and through a video visit with their real
doctor. What that actually requires:

1. **The owner's Zoom account.** Scheduling and hosting visits needs a
   real Zoom account with meeting privileges. The demo does not include
   one and does not pretend to.
2. **A Zoom Marketplace / OAuth app.** For the companion to schedule
   visits or join them on the patient's behalf, a registered Zoom app
   with the owner's authorization is required — created in the Zoom
   Marketplace under the owner's account, with only the scopes it needs
   (meeting:read, meeting:write for scheduling).
3. **Scheduling + join flow.** The real flow: the companion offers
   "Start a Zoom visit" → checks for an upcoming scheduled visit →
   opens the genuine Zoom join link in the patient's browser or Zoom
   client. The companion never hosts, records, or intercepts the visit.
4. **What the demo can and cannot do today.** Today the demo shows an
   honest placeholder: "Zoom isn't connected yet." It does not fake a
   video session, a waiting room, or a doctor on the line. Wiring the
   real thing is future work, owned by the captain, after his Zoom
   account and app are set up.

## Regulatory honesty note

This demo gives no medical advice and is not a medical device. It does
not triage, diagnose, treat, or monitor any condition.

Anything that ever crosses that line — symptom triage, diagnostic
suggestions, treatment reminders with clinical content — would need a
real regulatory path, the kind the captain knows from his SQA career in
Class II medical devices: intended use, risk analysis, verification and
validation, and proper clearance before it touches a patient. Until
then, the Care Companion stays firmly on the companion side of that
line: conversation, reminders, visit preparation, and a clear path to
real help.

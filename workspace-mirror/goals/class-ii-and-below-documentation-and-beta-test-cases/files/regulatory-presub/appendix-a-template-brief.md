# Appendix A — Template Brief: Cleveland Clinic & UPMC Patient Apps
*Read-only web research, completed Sep 30, 2026. No accounts created, nothing downloaded, no forms submitted. Items marked [unverified] need confirmation before going into any regulatory/design package. Design-template brief only — no regulatory determination made here.*

## 1. Cleveland Clinic app (MyClevelandClinic / MyChart)

Cleveland Clinic runs on Epic MyChart, branded as the **MyClevelandClinic** app (same MyChart login). Key patient-facing features, with pre-appointment flow in detail:

- **PreCheck-In (the flagship pre-visit flow):** available up to **7 days before** the appointment, from home. Steps: verify/update demographics, medications, allergies, health issues; verify insurance + upload insurance card image; pay copay or pre-pay procedure/test estimates (eWallet preauthorization); e-sign consent/privacy forms; complete pre-visit health questionnaires. Email reminders go to all established patients; patients without MyChart get a secure temporary-access link. Required for video visits, optional for in-person.
- **Mobile Check-In ("I'm Here"):** after PreCheck-In, a location-services pop-up on arrival lets patients tap "I'm Here" and skip the front-desk line (15 min before appointment; per-appointment for multi-appointment days).
- **Pre-visit questionnaires** including a Document/Image/Photo ID questionnaire to share images with the provider before the visit.
- **Video visit prep:** step-by-step guides (PDF) + **YouTube "how-to" videos** for scheduled video visits on computer and mobile; Zoom install check, camera/mic/speaker test; **"Invite a Guest"** feature to bring a family member, caregiver, or interpreter into the virtual visit.
- **Scheduling:** book/change/cancel appointments online, 24/7; on-demand Express Care virtual visits for non-emergency concerns.
- **Reminders:** PreCheck-In email reminders; appointment/health reminders (vaccinations, screenings).
- **Test results, visit summaries, physician notes, hospital admission details;** secure messaging with the care team; prescription refills; bill pay + payment plans.
- **MyChart Bedside** (inpatient/ED): real-time hospital-stay info, treatment tracking, virtual paperwork, **educational videos**, care-team member profiles, meal ordering, friends/family access invites.
- **Family/proxy access** for children and elderly relatives; Apple Health Records integration; wearable sync [unverified — from third-party summary, not the official FAQ].

**Anxiety-reduction design:** the FAQ explicitly frames PreCheck-In as "complete the pre-appointment process ahead of time, from the comfort of home" and recommends finishing at least a day before "to make sure you are prepared" — the preparation *is* the calming mechanism. The how-to videos and step-by-step guides serve the same purpose for video visits.

Sources: https://My.Clevelandclinic.org/help/mychart-faq

## 2. UPMC app (MyUPMC)

Official how-to documentation: https://dam.upmc.com/patients-visitors/patient-portals/myupmc/how-to

- **Scheduling:** bottom-nav Appointments tab; find new providers by condition/specialty/location/name; select reason for visit; **choose in-person vs. video visit** when eligible; pick location, date/time; an **accommodations/preferred-language box** at booking so access needs are captured up front.
- **Video visits:** appointment appears under "Next Appointment"; **"Start Video Visit" button appears 30 min before**; audio/video settings check; enter preferred name; join. A PDF brochure walks through the flow.
- **Questionnaires** via Health Summary → Questionnaires; a dedicated **Disability Status & Accommodation Needs questionnaire** whose answers are saved to the account for all future visits — a standout accessibility feature.
- **Test results** with **results-release preferences** (patient chooses when/how results arrive); medication renewal with pharmacy selection; secure messaging (noted 3–5 business-day response time; cannot message a provider before a first appointment); bill pay; proxy/family access; After Visit Summaries under Past Appointments.
- **Reminders:** UPMC contacts patients via phone calls, portal messages, text, or email "a day or two before the visit," each with cancel/reschedule options; messaging explicitly distinguishes telehealth vs. in-person ("extreme clarity" on where/how to show up).
- **Portal transition note:** as of March 31, 2026, UPMC is consolidating regional portals into one single UPMC Patient Portal accessed via the MyChart app.

## 3. Logos (text descriptions for a designer; no files reproduced)

**Cleveland Clinic** — Official brand page: https://my.clevelandclinic.org/onbrand/guidelines/design/using-our-logo
- Mark: a **four-square emblem** — four small squares forming one large square; **top two blue, bottom two green**, with a white geometric overlay figure in the center (the center must stay white/empty per brand rules). The four squares represent the Foundation's four pillars (Clinic, Hospital, Research, Education) and/or its four founders [unverified — third-party logo encyclopedia].
- Wordmark: proprietary "Cleveland Clinic" wordmark in a clean grotesque sans; horizontal lockup, symbol left, name right.
- Colors: official — **Cleveland Clinic Blue, Green, and Black** (Pantone values on the OnBrand page).
- Brand feel: institutional, clinical, heritage — blue/green trust palette, geometric and spare.

**UPMC** — description from a UPMC brand palette document and press coverage (no verified official brand-page URL found).
- Mark: a **classical möbius** — "a single thread that continuously flows into three intersecting arcs," symbolizing the interconnectivity of patient care, clinical innovation/research, and education.
- Colors: **purple-dominant**. Primary purple **PMS 262 (Hex #4D104A)** — "should easily be recognized as the dominant color in any layout"; secondary purples and grays per brand document.
- Brand feel: warm-meets-high-tech — deep purple is distinctive among health systems (most use blue/green), reads premium and human at once.

## 4. Patient video education

- **Cleveland Clinic:** **Yes.** YouTube "how-to" videos for scheduled video visits (computer + mobile) linked directly from the MyChart FAQ alongside step-by-step PDF guides; **MyChart Bedside** offers in-app **educational videos** during hospital/ED stays.
- **UPMC:** **Yes — explicitly anxiety-targeted.** Every pre-surgery booklet points patients to a **"Surgery Education Video"** covering what to expect before, during, and after surgery, anesthesia types, and prep/recovery steps. The booklet copy reads: *"We know that preparing for any surgery can be stressful. Knowing what to expect before, during, and after surgery can help ease some of your fears."* UPMC also maintains a Patient Education video library and a "Before Your Appointment, Test, or Procedure" resource hub.
- **Bonus template model — Pip Care (UPMC-studied):** UPMC researchers published (JMIR) a study of **Pip Care**, a perioperative app + human health-coach platform: it breaks the surgical journey into **bite-size tasks**, pairs each patient with a certified health coach via video + async messaging, and cut readmission risk roughly in half vs. non-users [verify the study before citing clinically]. This is the closest real-world analog to "video lessons + anxiety relief + life-situation management before the appointment."

## 5. Template takeaways — copy-worthy ideas for a pre-appointment companion

1. **7-day PreCheck-In checklist** (Cleveland Clinic): paperwork, insurance card photo, meds/allergies review, e-signatures, and pre-payment done from home — the single highest-anxiety-reduction feature in either app.
2. **"I'm Here" arrival tap** with location services (Cleveland Clinic): lets patients bypass the front desk; pairs naturally with wayfinding/parking info.
3. **Pre-visit questionnaires + image upload** (both): structured intake plus a photo/document questionnaire so patients arrive already "heard."
4. **Anxiety-named video lessons** (UPMC): short "what to expect before/during/after" videos framed explicitly around easing fear — not generic education, but *reassurance content* timed to the appointment.
5. **Bite-size journey tasks + human coach check-ins** (Pip Care model): break prep into small doable steps with reminders (prepare the house, stop smoking, arrange a ride) and a named human to message.
6. **Accommodation-first booking** (UPMC): capture disability, language, and access needs at scheduling time and persist them across visits — critical for a companion serving disabled/mentally-disabled patients.
7. **"Invite a Guest" to visits** (Cleveland Clinic): one-tap inclusion of a family member, caregiver, or interpreter in virtual visits — maps directly to a care-circle feature.
8. **Explicit visit-type clarity in every reminder** (UPMC): every reminder states plainly whether the visit is in-person (with location) or virtual (with join path) — cheap, and it kills the most common no-show confusion.

**Caveats:** all feature claims above come from official help/FAQ pages (strong); logo color hex values from third-party palette sites (weak — use Pantone references from the official brand pages instead); Pip Care efficacy from a single news summary of a JMIR study (verify before citing clinically).

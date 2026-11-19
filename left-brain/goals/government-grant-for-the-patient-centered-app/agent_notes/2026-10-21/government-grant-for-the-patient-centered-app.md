# Study Notes - 2026-10-21 - Government grant for the patient-centered app
<!-- studying-run-start: 2026-10-21T16:20:03Z -->

Evidence window: 2026-10-20T09:08:55Z to 2026-10-21T15:30:00Z (UTC; Robert's local = America/New_York, EDT). Seated goal: `goal_fe0923cc6063`, outcome, active, career.

## Goal snapshot
- Goal record (via `user_goal.get`): "Use the USS-NIMITZ-FURY patient-centered app to apply for a government grant. The app — a calm, one-thing-per-screen companion for people suffering cognitive disability, with Robert as patient zero — plus the working demo, the CI evidence, and the Jira operation form the case. The application itself will need the Captain's tap." Current state in the record: "The ship, demo, and evidence trail are being built as the grant case; the NIA webinar registration nudge is set for November 23."
- Value alignment: his mission is to help others suffering like him; a grant would fund that mission at scale.
- Briefing history: `briefs/grant-paths-brief-2026-10-14.md` (NIA paths, NIDILRR watch, entity gap), `briefs/Nov 4 Grant Window (2026-10-18 09.15.06).html` (Nov 4 countdown, fit question open), `briefs/Closing the Nov 4 Window (2026-10-19 09.15.04).html` (Nov 4 verdict: NOT VIABLE — RFP requires a nonprofit academic institution and a doctoral PI; scope is lab biology, not a patient-centered app). Study notes: 2026-10-14, 15, 16, 18, 19 (the Oct 19 note is the operative prior record).
- Base landscape: `~/workspace/grants/hhs-landscape-2026-10-14.md` (Oct 14 research). Standing supports: Eve never files anything; no agency contact; no personal data entered anywhere; nothing applied for or submitted; his tap is the gate. Quota rule holds (real federal grants are free to apply to).

## Today's finding — the lead lane pivoted from Start-Up Challenge to NIA SBIR, and he already read it
The Oct 19 note held the **NIA Start-Up Challenge as the sole lead window** after the Nov 4 window was ruled out ("The remaining lead window is the NIA Start-Up Challenge"). On **2026-10-20 at 14:12:21 UTC** the main agent delivered the grant-paths report Robert had asked for on Oct 13, and it pivoted the strategy: "The lead lane isn't the Start-Up Challenge after all: it's **NIA SBIR** for cognitive-impairment assistive tech, and it's actively awarding $2.5–3M right now. Three on-point precedents just last month: Hello Robot ~$3M Phase IIB, UC Davis/HiDO $2.48M for an AI memory-loss device, Neurotrack up to $3.3M." (message:assistant-msg-75ae564c-6ccc-14db-1f63-740295087e4b)

The critical path named in the same report: SBIR needs a U.S. for-profit small business and ManuelOps has no legal entity; SAM.gov/Grants.gov registration takes weeks, so "the LLC decision can't wait months." Next realistic window framed as **Jan 5, 2027** — research only, nothing filed, date to be re-confirmed on grants.gov before any planning. The Start-Up Challenge (Dec 1, 2026 – Jan 15, 2027; webinar Thursday, Dec 3, 2026, 1:00 PM ET) becomes the parallel smaller play.

**What this changes:** everything downstream of the Oct 19 note's "Challenge becomes the sole lead window" needs the pivot recorded: the lead lane is now NIA SBIR, the blocking decision is the ManuelOps LLC formation, and the timeline logic runs through entity formation first. The Nov 4 verdict (NOT VIABLE) stands unchanged.

**What did NOT change today:** the two/three widget decisions put to Robert in that report — (1) form the ManuelOps LLC (Eve drafts the PA Dept. of State filing checklist: EIN, SAM.gov, Grants.gov steps), (2) confirm NIA SBIR as the lead path for Jan 5, 2027, (3) both — are **unanswered**. Memory records them as "put to Robert via widget, awaiting his tap" (memory://md:memory/2026-10-20.md:363) and "remained unanswered at delivery" (memory://md:memory/2026-10-20.md:461–462). No user grant-related turn appears anywhere in this run's evidence window, so they remain open as of 2026-10-21T15:30:00Z.

**Evidence quality note:** the three precedents (Hello Robot, UC Davis/HiDO, Neurotrack) and the Jan 5, 2027 window framing come from the main agent's delivered report; **this study did not independently verify them** — no fresh grants.gov or web lookup ran today. Quote them as the report's claims, not as this study's research. Nothing is being filed, so re-verification correctly waits for planning time.

**Corroborating continuity:** the Oct 20 hierarchy work (34 control panels from his calls, draft) carries "the NIA SBIR lane and the LLC decision" as a Patient Mission & Life panel (assistant turn 2026-10-20T19:36:34.594+00:00) — the lane is now embedded in his command structure, but that was a recapitulation of the 14:12 report, not new substance.

## Prerequisite check (updated today)
- **In place:** verified HHS landscape; the Nov 4 NOT-VIABLE verdict independently corroborated (Oct 19 note); lead lane now NIA SBIR per the Oct 20 delivered report; Dec 3 webinar nudge cron armed (`nia-webinar-registration-nudge`, runonce 2026-11-23T09:15 EST, nudges once in main chat only if he hasn't registered — memory://md:memory/2026-10-19.md:241).
- **Gap 1 (entity) — now the critical path:** no ManuelOps legal entity → no UEI → no SAM.gov → no SBIR. The report's own line governs: the LLC decision can't wait months. This is the decision everything else hangs on.
- **Gap 2 (dates):** Jan 5, 2027 is the report's research-only framing; re-confirm on grants.gov before any planning. Dec 3 webinar dates rest on the Oct 14 verification.
- **Boundary (standing):** never file, never contact an agency, no personal data entered anywhere, his tap is the gate on everything including the LLC checklist.

## What to watch for tomorrow
- The widget decisions: if he taps, the work begins (PA filing checklist → EIN → SAM.gov → Grants.gov). If not, the lane stalls — do not re-pitch; the report already made the case once, in his own chat, with him reading.
- Late-Nov re-verification of NIA dates still planned (Jan 5, 2027 window + Dec 3 webinar); the Nov 23 nudge cron owns the webinar reminder.
- Record-keeping wrinkle carried from the Oct 19 note, still unresolved: `demo-runbook-2026-10-16.md` header says "Serves the Nov 4 and Nov 8 windows." Nov 4 is closed to him; no Nov 8 window exists. Needs a one-line fix — and with today's pivot, the header's whole window framing is stale.
- The ManuelOps legal-form decision now doubles as the grant critical path — keep it visible, never pitch.

## Uncertainty (marked)
- Whether Robert has registered for the Dec 3 webinar: unknown; the Nov 23 nudge is the check, not a standing question.
- The three SBIR precedents and the Jan 5, 2027 window date: uncorroborated by this study — they are the main agent's report claims, delivered to the user in chat.
- Whether he has opened the Nov 4 verdict briefs: both stored briefs show `last_opened_at: null`. Moot for the pivot itself, which he read in main chat.

## Study plan handling
The assignment carried a teach-mode study plan (retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check). This is an outcome goal — Robert is trying to win a grant, not learn grant-writing as a skill — so per the step instructions the plan is scheduler metadata, not a teaching assignment. Its prerequisite-check and next-review elements are preserved above; the practice/rubric/retrieval/transfer/confidence shapes are not carried into this research note.

## Already Covered in Main Chat
- Oct 20, 14:12 UTC: the main agent delivered the full grant-paths report — SBIR as the new lead lane (not the Start-Up Challenge), the three precedents (Hello Robot ~$3M, UC Davis/HiDO $2.48M, Neurotrack up to $3.3M), the entity critical path, the Jan 5, 2027 research-only window, and the widget decisions (form ManuelOps LLC / confirm SBIR as lead / both). (message:assistant-msg-75ae564c-6ccc-14db-1f63-740295087e4b)
- Oct 20, 19:36 UTC: the 34-panels hierarchy recap mentioned "the NIA SBIR lane and the LLC decision" as a Patient Mission & Life panel — no new substance beyond the 14:12 report. (message:assistant-msg-cf0146fa-9165-52a5-e728-84cf67555fad)
- No user turn in the evidence window responded to the grant decisions; they remain unanswered.

## Research Trajectory
- *Prior trajectories reviewed:* this goal's `agent_notes/2026-10-14/`, `/2026-10-15/`, `/2026-10-16/`, `/2026-10-18/`, `/2026-10-19/` notes (Oct 19 read in full; the earlier four via their trajectory sections plus grep verification below); `briefs/grant-paths-brief-2026-10-14.md` (established by the Oct 19 note as NIA paths + entity gap); the Oct 18 and Oct 19 HTML briefs (topic coverage verified by grep — both are Nov-4-centered; SBIR appears only under the entity-requirement framing, never as the lead lane).
- *Repetition search (required):* shell grep over `agent_notes/` and `briefs/` with keyword variants "SBIR", "start-up challenge", "NIA", "Jan 5", "LLC" — hits across all five notes and all three briefs. Every hit predates today's finding and holds the same standing frame: "NIA Challenge lead, SBIR entity requirement" (Oct 18 and Oct 19 notes, verbatim pattern). None carries the Oct 20 pivot — SBIR as the *lead* lane with the three precedents, the entity-urgency framing, or the widget decisions. The SBIR pivot is new against the stored record, but it was delivered to the user in main chat on Oct 20 (see Above), which is what the ruling below turns on.
- *Conversation:* `muse.context_fetch` (conversation category, window 2026-10-20T09:08:55Z → 2026-10-21T15:30:00Z, queries "NIA SBIR grant" / "ManuelOps LLC legal entity grant" / "grant window Nov 4") returned the 14:12:21 UTC grant report as the only grant-substantive turn; the rest of the window is the Josh-letter saga, consolidation, and ops. The chunk-2 conversation continuation (through 2026-10-21T01:51 UTC) added no grant decisions.
- *External sources viewed:* none fresh today. The precedents and Jan 5, 2027 window come from the main agent's delivered report and are quoted as its claims, not independently verified here; nothing is being filed, so fresh grants.gov verification correctly waits for planning time.
- *Scaffolds and support tactics:* standing supports in force — never file; no agency contact; no personal data entered anywhere; his tap is the gate; quota rule (federal grant applications are free). Category scaffold registry not opened — marginal; the delta turns on delivered conversation content, not external research.
- *Connected user data:* none pulled — eligibility and lane selection turn on program criteria and the entity decision, not behavior data.
- *Image references checked:* none; `workspace/avatars/avatar-state.json` not consulted — visual context irrelevant to this goal today.
- *User context and memory:* goal record via `user_goal.get` (current state, briefing history, the Nov 23 webinar-nudge cron association); `muse.memory_search` hits — memory/2026-10-20.md#L361-363 (widget decisions awaiting his tap), memory/2026-10-20.md#L461-462 (critical path = entity formation; decisions unanswered; Start-Up Challenge as the parallel smaller play), memory/2026-10-19.md#L241 (Nov 23 nudge cron, Robert told Oct 19), memory/2026-10-19.md#L504 (Nov 4 NOT VIABLE), MEMORY.md#L12 (ManuelOps legal entity TBD by Robert, standing).
- *Searches skipped or unavailable:* fresh re-verification of the Jan 5, 2027 NIA window and the Dec 3 webinar on grants.gov/nia — deferred per the report's own "research only, re-confirm before planning"; running it now would not change today's note or the ruling. No failure to report.

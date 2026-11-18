# Study Notes - 2026-10-28 - Government grant for the patient-centered app
<!-- studying-run-start: 2026-10-28T09:23:41Z -->

Evidence window: 2026-10-26T09:09:00Z to 2026-10-28T09:08:52Z (UTC; Robert's local time is America/New_York, EDT, UTC-4, so the window runs 2026-10-26 05:09 EDT to 2026-10-28 05:09 EDT). Seated goal: `goal_fe0923cc6063`, outcome, active, career.

## Goal snapshot

- Goal record (via `user_goal.get`): "Use the USS-NIMITZ-FURY patient-centered app to apply for a government grant. The app — a calm, one-thing-per-screen companion for people suffering cognitive disability, with Robert as patient zero — plus the working demo, the CI evidence, and the Jira operation form the case. The application itself will need the Captain's tap." Current state unchanged: "The ship, demo, and evidence trail are being built as the grant case; the NIA webinar registration nudge is set for November 23." No goal-record updates in this window; briefing history unchanged (three HTML briefs: Nov 4 Grant Window, Closing the Nov 4 Window, IP Filing Packages 2026-10-22); the November 23 webinar-nudge cron association stands.
- Standing frame from the October 26 note (the operative prior record): lead lane = **NIA SBIR** for cognitive-impairment assistive tech per the October 20 delivered report (precedents Hello Robot ~$3M Phase IIB, UC Davis/HiDO $2.48M, Neurotrack up to $3.3M; next realistic window framed as January 5, 2027, research-only). Parallel smaller play: NIA Start-Up Challenge (December 1, 2026 – January 15, 2027; webinar December 3, 2026, 1 PM ET). Blocking decision: ManuelOps legal entity (no entity → no UEI → no SAM.gov → no SBIR). The widget decisions (form the LLC / confirm SBIR as lead / both) were put to him October 20 and remain unanswered — do-not-re-pitch rule in force. IP filing packages complete October 21 (patent provisional + trademark + copyright-Gloria-first); nothing filed, paid, signed, or submitted.

## Today's finding — no new grant substance; the window only repeats the standing frame a fifth time

Nothing in this window changes the lane, the timeline, the blockers, or the next move:

1. **No grant decision from Robert.** His user turns in the window are about other work: the Cambridge 1991 / Yugoslavia tour photos, the Deck M memory box, the photo resume, and — in the early hours of 2026-10-28 (2026-10-27 23:59 EDT) — "De dupe and sync all stories and macros" and "Jira new user story." None of them answers the entity widget, confirms SBIR as lead, or touches a grant program, deadline, or filing. His brief "4" in that same exchange was clarified by the main agent as the stories-and-macros home pick, not a grant item.
2. **The 601 stories/macros dedupe is evidence-trail-adjacent, not a grant development.** At 2026-10-28 03:59 UTC (2026-10-27 23:59 EDT) the main agent reported the check verified by script: conversation stories 400–1000 (601) and macros MACRO-400–1000 (601), zero duplicates, 601 of 601 aligned, synced copies filed locally in `stories-board/synced-2026-10-27/`, with one story draft staged for Jira but **not filed** — the Jira sign-in has been expired since October 23 and no login form is submitted. That keeps the Jira-operation pillar of the grant case tidy, but it files nothing, decides nothing about the grant, and does not move the entity or IP blockers. It should not be upgraded into grant progress in a later note.
3. **Routine evidence-trail signal, 2026-10-27 06:05 EDT (10:05 UTC):** Lira daily build 1.48 passed, all 46 trunk databases healthy, 0 failures. That keeps the CI-evidence pillar green, but a daily green build is routine operations, not a grant development — the same kind of signal already counted as standing evidence in the October 25 and October 26 notes. The build number 1.48 is new only as a counter.
4. **Two window items already told to him in main chat, neither a grant change.** GitHub Actions storage hit 100% (0.5 GB of 0.5 GB included, reported 2026-10-26 17:16 EDT / 21:16 UTC, resetting November 1), with a draft PR's CI failing that morning — a temporary CI constraint touching the evidence trail, not a grant eligibility or deadline fact, and already surfaced to him. The nightly mirror and release-book failures on the disk-quota limit (2026-10-28 02:14 EDT and the 2026-10-28 03:29 EDT watchdog failure) are the same quota story already reported to him, not grant news; the trusted archive remains October 22.
5. **A date-collision guardrail, not a change:** December 3, 2026 carries two unrelated items — the NIA Start-Up Challenge webinar (1 PM ET, covered by the November 23 nudge) and, reported 2026-10-27 17:17 EDT (21:17 UTC), Atlassian usage-based billing starting December 3 with extra usage default-on. Do not conflate them; the Atlassian item touches his free-tier rule, not the grant lane.
6. **Everything else in the window belongs to other goals:** the Cinemark compromise recovery, the Microsoft passwordless move (2026-10-26 23:29 EDT) and Discord password-reset request (2026-10-27 12:27 EDT) awaiting his mine-or-not verdicts, the PA mail-ballot deadline, the OnSong renewal date (2026-10-28), the contacts-count jumps (iPad 3,816; iPhone 4,357, both device-reported, not live-verified), and the piano and Rodgon nudges. None touches grant eligibility, lane, or timing.
7. **Still armed, still unanswered:** the November 23 webinar-nudge cron; the entity widget; the SBIR-confirm decision. The January 5, 2027 window framing remains research-only and unre-verified — late-November re-verification is still the plan, not today's work.

In short: today's study re-confirms the October 26 note, which itself re-confirmed the October 25 note. The grant track is stalled in the same two places — the entity decision and the Gloria score-PDF export — both of which are his taps, both of which he already knows.

## Prerequisite check (unchanged from October 26)

- **In place:** verified HHS landscape; Nov 4 NOT-VIABLE verdict; lead lane NIA SBIR per the October 20 delivered report; Start-Up Challenge parallel (December 3 webinar nudge cron armed for November 23); IP packages complete; Lira CI evidence trail still green (build 1.48, October 27).
- **Gap 1 (entity) — critical path, unchanged:** no ManuelOps legal entity → no UEI → no SAM.gov → no SBIR. Widget unanswered; do not re-pitch.
- **Gap 2 (dates):** January 5, 2027 is research-only framing; re-confirm on grants.gov before any planning (late-November verification planned).
- **Gap 3 (Gloria deposit):** blocks the copyright filing; only he can export the PDF from Dorico; proposed USCO fee increase mid-to-late November 2026 gives it a soft deadline.
- **Boundary (standing):** never file, never contact an agency, no personal data entered anywhere; his tap/signature/fee/legal call gates everything including the LLC checklist.

## What to watch for tomorrow

- The widget decisions: if he taps, entity work begins (PA filing checklist → EIN → SAM.gov → Grants.gov); if not, the lane stalls — do not re-pitch.
- The Gloria score-PDF export on his Mac — the single item nobody else can do; the evening check-in has now named it five days running, so no more nudges.
- Late-November: re-verify NIA dates (January 5 window + December 3 webinar); the November 23 nudge owns the webinar reminder.
- Any public demo, posting, or launch talk should still route through the provisional-before-disclosure sequencing from the October 22 note: provisional first, then public-facing grant materials.
- Do not merge the December 3 Atlassian billing item into the December 3 NIA webinar item.

## Uncertainty (marked)

- Whether he has read the completed IP packages: completion was not reported in main chat (only "being prepared" was, October 21); memory records them complete. The summary's TO CONFIRMs remain open.
- The three SBIR precedents and the January 5, 2027 window: still the main agent's October 20 report claims, not independently re-verified by this study; re-verification waits for planning time.
- Whether the Lira 1.48 pass was read by him as grant evidence: it was delivered as a standalone build notice, not framed as grant progress, and this note does not upgrade it into one.
- Whether the 601 dedupe/sync changes the Jira-operation pillar's readiness: the work is verified locally and staged, but nothing is filed while the Jira sign-in is expired, so readiness is unchanged until filing actually happens.

## Study plan handling

The assignment carried a teach-mode study plan (retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check). This is an outcome goal — Robert is trying to win a grant, not learn grant-writing as a skill — so per the step instructions the plan is scheduler metadata, not a teaching assignment. Its prerequisite-check and next-review elements are preserved above; the practice/rubric/retrieval/transfer/confidence shapes are not carried into this research note. Next review per the assignment: 2026-10-29T09:23:41Z.

## Already Covered in Main Chat

- 2026-10-27 06:05 EDT (10:05 UTC): the main agent reported Lira daily build 1.48 passed, all 46 trunk databases healthy, 0 failures — routine evidence-trail signal, not a grant development.
- 2026-10-26 17:16 EDT (21:16 UTC): the main agent told him GitHub Actions storage is at 100% until the November 1 reset, with a draft PR's CI failing — a CI constraint already surfaced, not a grant fact.
- 2026-10-27 23:59 EDT (2026-10-28 03:59 UTC): the main agent reported the 601 stories/macros dedupe and sync verified with zero duplicates, one Jira story draft staged but not filed while the sign-in is expired — told to him, and not a grant decision.
- 2026-10-27 17:17 EDT (21:17 UTC): the main agent flagged Atlassian usage-based billing starting December 3, 2026 — a free-tier item, distinct from the December 3 NIA webinar.
- No grant decisions were answered in the window: the entity widget and the SBIR-confirm decisions remain unanswered, and no new grant deadline or program fact was introduced.

## Research Trajectory

- *Prior trajectories reviewed:* the October 26 note read in full (operative record); the October 25 note via the October 26 note's review; the October 24, 23, and 22 notes via their trajectory sections plus the grep below.
- *Repetition search (required):* shell grep over `agent_notes/` and `briefs/` (goal-scoped, filenames included) with keyword variants "grant", "SBIR", "NIA", "IP filing", "entity", "webinar", "Nov 4", "Start-Up Challenge", "Lira 1.48", "Gloria". Grant/SBIR/NIA/entity/webinar/Nov 4/Start-Up Challenge: hits across all prior notes and all three briefs, all pre-dating today and holding the same standing frame. IP filing/Gloria: hits only in the October 22–26 notes and the "IP Filing Packages (2026-10-22 09.44.54).html" brief (the Letter already delivered). "Lira 1.48": zero hits in prior notes/briefs — it is a new build number, but a routine daily pass of the same kind already counted as standing evidence, not a new grant fact. Verdict: nothing in today's window is new against the stored record — the IP track is already briefed, the SBIR lane and entity gap are already briefed and noted, and the window's grant-adjacent lines (Lira pass, GitHub storage, 601 dedupe) were already said in main chat.
- *Conversation:* `muse.context_fetch` (conversation category, window 2026-10-26T09:09:00Z to 2026-10-28T09:27:57Z) — grant-relevant turns are the Lira 1.48 pass, the GitHub storage notice, the 601 dedupe/sync report, and the Atlassian billing flag; no grant turn from Robert in the window.
- *External sources viewed:* none fresh today — no grant facts are being changed, so fresh grants.gov/USPTO/USCO verification correctly waits for planning/filing time.
- *Scaffolds and support tactics:* standing supports in force — never file; no agency contact; no personal data entered anywhere; his tap/signature/fee/legal call gates everything; quota rule (federal grant applications are free).
- *Connected user data:* none pulled — eligibility and lane selection turn on program criteria, entity status, and his legal calls, not behavior data.
- *Image references checked:* none; avatar state irrelevant to this goal today.
- *User context and memory:* goal record via `user_goal.get` (unchanged; November 23 webinar-nudge cron association intact); prior notes carry the memory citations (memory/2026-10-21.md#L233 for IP packages complete and the Gloria-deposit gap; memory/2026-10-20.md#L363 and #L462 for the SBIR pivot and unanswered widget).
- *Searches skipped or unavailable:* fresh re-verification of the January 5, 2027 NIA window and the December 3 webinar — deferred per the report's own "research only, re-confirm before planning"; nothing in today's window changes any grant fact. No failure to report.

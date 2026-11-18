# Sprint 1 V&V Acceptance Checklists — PMC-78..PMC-126 (2026-09-20)

**SQA lane: V&V — Verify and Validate.** For every task below:
- **Verified** = the thing exists, is complete, and matches its definition in Jira (built right).
- **Validated** = it serves its intended purpose in Robert's real workflow (built the right thing).

Robert is the final SQA sign-off on every item. Checklists are read-only
guidance — nothing here writes to Jira, changes code, or touches contacts.

Sprint: "PMC Sprint 1" — 49 change-request tasks (PMC-78 through PMC-126;
CR-14 was linked to PMC-67, not created). Sprint goal: "Sprint 1 — Verify,
decide, prepare."

---

## 1. Contacts — PMC-78..PMC-82

### PMC-78 — CR: Resolve iPhone contact-count discrepancy (536 vs 2,638 baseline)
- **Verified:** Robert has inspected the iPhone's Contacts account/group filters, confirmed the visible count, and the cause of the discrepancy is written down. No automated deletion, merge, or restoration was performed during investigation.
- **Validated:** A single agreed reference count is recorded for all future sync work, with iPhone confirmed as the authoritative source.

### PMC-79 — CR: Clarify "Update all contacts" scope before any live change
- **Verified:** Robert's exact meaning of "Update all contacts" is written down (what changes, which contacts, in which store). A fresh end-to-end encrypted backup exists and its decrypt-compare round-trip passed before any live change.
- **Validated:** The clarified scope delivers what he wanted, and no live contact was touched while the meaning was unclear.

### PMC-80 — CR: Document iPhone contact URL-field edit limitation
- **Verified:** A written known-limitation note records that URL/website fields are not exposed by any contacts command and can only be edited in the Contacts app itself, and it lives where future requests can find it.
- **Validated:** A later "remove the URLs" request routes straight to the Contacts app instead of a dead-end tool attempt.

### PMC-81 — CR: Build contacts auto read / sort / reclaim-space maintenance
- **Verified:** A design doc exists for the scheduled, logged maintenance job (read, sort, reclaim space); it explicitly forbids deletion without Robert's direction and cross-references PMC-79.
- **Validated:** If built as designed, the contacts store stays tidy with no silent data loss possible.

### PMC-82 — CR: Verify contacts-encryption key copies on big-three clouds
- **Verified:** One key copy is confirmed present on each of Google Drive, OneDrive, and iCloud (presence plus matching size), and no copy exists on any other platform.
- **Validated:** The key is recoverable from three independent stores and the big-three-only boundary is intact.

---

## 2. Social — PMC-83..PMC-86

### PMC-83 — CR: Obtain Robert's media choice for Instagram upload
- **Verified:** Robert's chosen media and intended format/caption are recorded in writing, and nothing was published before his explicit choice.
- **Validated:** The published post is clean, professional, factual, plain text, and approved — he is building his following on his own terms, with zero auto-publishing risk.

### PMC-84 — CR: Decide daily Facebook/Instagram follower tracking
- **Verified:** Robert's yes or no is recorded; if yes, the daily tracking schedule exists and first counts were captured.
- **Validated:** The open question is settled — no floating unanswered prompt remains.

### PMC-85 — CR: Plan SoundCloud upload workflow (browser, Robert signed in)
- **Verified:** A written step-by-step upload workflow exists that fits a signed-in browser session (no fictional connector assumed).
- **Validated:** Robert or his operator can actually post a track by following it.

### PMC-86 — CR: Update TikTok bio in-app with pianist bio
- **Verified:** Exact copy-paste bio text is prepared for Robert, and the app's bio field now shows it.
- **Validated:** The profile presents him as the pianist he wants to be — no empty bio.

---

## 3. Email / Docs / Calendar — PMC-87..PMC-90

### PMC-87 — CR: Resolve autobiography/résumé open items; email to pianomanuel@gmail.com
- **Verified:** All four open items are resolved in the drafts (St. Stephen's dates settled, no Omnicell in public work history, BvFTD wording honest to phenocopy-potential, address/phone confirmed in), Robert has reviewed them, and the email went to pianomanuel@gmail.com only after his approval tap.
- **Validated:** He holds final documents he stands behind — nothing public-facing claims more than he said.

### PMC-88 — CR: Verify 9/19 9:00 AM superstar-letter reminder; sculpt modern-Diane-Bish letter
- **Verified:** The Sep 19 9:00 AM reminder execution is confirmed, one recipient is named (Anna Lapwood, Cameron Carpenter, or Chelsea Chen), and the draft follows his my_life_2026.docx arc (Sea Scout Ship 84 → Diane Bish split concert).
- **Validated:** The letter is something he would actually send to that organist — a personal arc, not boilerplate. (Note: recipient choice among the three was still open at drafting time.)

### PMC-89 — CR: Submit weekly timesheet (hours + destination TBD)
- **Verified:** Hours and destination are obtained from Robert, entered in the timesheet, and a submission receipt exists.
- **Validated:** The timesheet reached the right hands (his stated destination), not just a filled local file.
- ⚠️ **Vague by definition:** both hours and destination were still unknown — this task cannot be verified complete until Robert supplies them.

### PMC-90 — CR: Verify daily release-book cron delivery
- **Verified:** The 8:00 AM cron produced and emailed the Word doc to pianomanuel@gmail.com on the check day, and the open-issue inventory inside refreshed from live Jira (count matches Jira).
- **Validated:** He wakes up to a current, trustworthy release picture each morning.

---
## 4. HR / Legal / Corporate — PMC-91..PMC-96

### PMC-91 — CR: Decide entity type + formation state
- **Verified:** Robert's choice of entity type and formation state is recorded in `~/workspace/business/hr-legal/followup-tracker.md`.
- **Validated:** The formation drafts can move from draft toward filing-ready — the blocker is gone.

### PMC-92 — CR: Engage business attorney (formation + HR/legal review)
- **Verified:** An attorney is named and the engagement is open (matter/letter confirmed).
- **Validated:** The drafts have a real reviewer — nothing proceeds to filing, hiring, or publication without licensed-attorney review.

### PMC-93 — CR: Engage CPA
- **Verified:** A CPA is named and engaged (confirmed matter or scheduled consult).
- **Validated:** Tax posture and the Senior Bonus Fund figures have a professional owner — no invented figures.

### PMC-94 — CR: Obtain HR bonus-proposal inputs (senior roster + figures)
- **Verified:** Senior roster and figures came from Robert (never invented) and are recorded in the fund DB.
- **Validated:** The bonus structure can be built on real people and real numbers.

### PMC-95 — CR: Confirm Robert sole owner; Eve CEO authority operational only
- **Verified:** The charter is approved by Robert and states his sole ownership and operational-only CEO authority.
- **Validated:** Authority disputes end — spending, legal, hiring, publication, and signatures have one final decision-maker.

### PMC-96 — CR: Decide form-now vs wait-for-revenue/first-hire
- **Verified:** The decision is recorded in `followup-tracker.md`.
- **Validated:** Formation work either proceeds or parks cleanly — no limbo.

---

## 5. Patents — PMC-97..PMC-99

### PMC-97 — CR: Run patent-team poll vote #1 (first-filing priority)
- **Verified:** Vote #1 ran with the recorded options (including the peer-to-peer "brain" concept for bvFTD) and the winning first-filing candidate is documented.
- **Validated:** The poll actually narrowed the field — a first-filing candidate emerged, not just paperwork.

### PMC-98 — CR: Complete public-disclosure audit
- **Verified:** A disclosure-audit document covers all known public disclosures of the candidates, and a licensed patent attorney reviewed it.
- **Validated:** The filing decision rests on verified disclosure facts — no surprise loss of patentability.

### PMC-99 — CR: Kick off prior-art search
- **Verified:** The search is commissioned with a defined scope over the first-filing candidates (including the brain P2P concept); nothing filed and no money spent is still true unless Robert directs otherwise.
- **Validated:** Results return in an actionable form (summary + risk read), not raw patent dumps.

---

## 6. PHI / Doctor Portal / HIPAA — PMC-100..PMC-109

### PMC-100 — CR: Visual critique of doctor-portal rendered page
- **Verified:** The rendered private-demo page was inspected view-by-view (real-patient honest empty state, BOGUS view, SYNTHETIC research view, structure map); the demo-shell honesty banner and copyright-reference notice render correctly, and any visual defects found are listed.
- **Validated:** Robert can review the portal knowing exactly what he will see — no misleading demo.

### PMC-101 — CR: Attorney review of 10 HIPAA draft policies
- **Verified:** A qualified attorney reviewed all 10 policies; each carries a review record (reviewer, date, outcome). All remain stamped not-legal-advice until review.
- **Validated:** The policies reach Robert for approval with legal weight behind them.

### PMC-102 — CR: Robert's approval of HIPAA policies (0 approved)
- **Verified:** Each approved policy carries Robert's explicit approval (post CR-101); any intentionally deferred ones are named as deferred.
- **Validated:** What counts as approved policy is settled — nothing is "sort of" approved.

### PMC-103 — CR: Obtain focus-group roster names
- **Verified:** Roster names came from Robert (never invented) and are recorded in the focus-group plan.
- **Validated:** Recruitment can begin on real names, not placeholders.

### PMC-104 — CR: Execute focus-group consent process
- **Verified:** Every rostered participant completed the consent flow and consents are recorded; no real PHI appears in sessions (synthetic data only).
- **Validated:** The session can run with documented consent and honest data handling.

### PMC-105 — CR: Plan real-PHI intake key ceremony (future)
- **Verified:** A written plan exists (key ceremony with Robert, who holds all keys; BAA chain per CR-106 first); plan only — no intake occurred and no real PHI exists.
- **Validated:** If real PHI ever arrives, there is a ready path that does not improvise security.

### PMC-106 — CR: Establish BAA chain before any real PHI
- **Verified:** Executed Business Associate Agreements exist with every vendor in the chain; the `baa_vendors` table reflects reality (no invented vendors).
- **Validated:** Legal cover is actually in place before any real PHI handling — not just a vendor list.

### PMC-107 — CR: Activate Compliance Officer working role + audit cadence
- **Verified:** The role is activated with a named working-role holder (not an employee) reporting to Robert, and a written audit cadence exists.
- **Validated:** Compliance has an owner Robert can see and a schedule he can hold.

### PMC-108 — CR: Drill incident/breach reporting procedure
- **Verified:** The drill ran end-to-end and the team executed the reporting procedure (log entries show it; `incident_log` stays honestly empty of fabricated incidents).
- **Validated:** The team could report a real incident today — it is practiced, not theoretical.

### PMC-109 — CR: Expand masked research dataset for testing
- **Verified:** The expanded dataset keeps Safe-Harbor-style masking (names→tokens, dates→year-only, contacts stripped), round-trips verify, and synthetic rows are provably never mixed with real rows.
- **Validated:** Testers have enough data to test with while the privacy guarantee holds.

---

## 7. Care Products — PMC-110..PMC-114

### PMC-110 — CR: Obtain care-circle contacts for call button
- **Verified:** Names and numbers came from Robert (never invented) and are stored in the care-circle DB for nurse / loved one / financial advisor / bank.
- **Validated:** The one-tap call button can reach real people in a real emergency.

### PMC-111 — CR: Re-verify Medicare home-health directory numbers before live use
- **Verified:** Every directory number was re-checked against a live source on the verification date.
- **Validated:** A family member dialing one of these numbers reaches the real agency — no dead or wrong numbers.

### PMC-112 — CR: Obtain check-ins roster + frequencies
- **Verified:** Roster, contact info, and frequencies came from Robert and are stored; the derived due-list computes correctly off real entries.
- **Validated:** Check-ins can actually be scheduled and tracked, with the privacy rule intact (local only, encrypted backups only, no diagnosis details).

### PMC-113 — CR: Prioritize home-safety equipment checklist
- **Verified:** Robert set priorities and timing on the 15-item fall-prevention checklist (install-early, before-diagnosis timing honored).
- **Validated:** The checklist is an installation plan, not a wish list.

### PMC-114 — CR: Privacy review of financial-check sessions log
- **Verified:** A written review covers what check-in sessions store, who can see them, and confirms the standing disclaimer (family check-in log, NOT a medical/diagnostic instrument; notes not scores; no PHI).
- **Validated:** Family check-in notes stay private and are never mistaken for medical data.

---
## 8. Emergency — PMC-115..PMC-116

### PMC-115 — CR: Wire yellow-button live chat database (future build)
- **Verified:** The live chat system is built and backed by a database; a message round-trips (send → store → receive).
- **Validated:** A person pressing YELLOW reaches a live chat, not a static page.

### PMC-116 — CR: Re-verify emergency responder numbers before live use
- **Verified:** Every responder number was re-checked against a live source on the verification date.
- **Validated:** In an emergency the numbers dial correctly — nothing stale.

---

## 9. Artifact Hardening — PMC-117..PMC-123

### PMC-117 — CR: Family Connect private full-stack/native auth layer
- **Verified:** A private full-stack/native auth layer exists and the client-side rolling code is server-verified — simulated security is no longer described as real.
- **Validated:** Real family use is actually safe; the old static demo is not presented as secure.

### PMC-118 — CR: Obtain Family Connect family roster
- **Verified:** Roster members came from Robert (never invented) and all family data stays session-only per the security directive.
- **Validated:** The app serves the family without persisting private data where it should not live.

### PMC-119 — CR: Record genuine Robert spokesperson video for Sentinel console
- **Verified:** A genuine Robert recording is in place and the "recording coming soon" placeholder is gone.
- **Validated:** No one is misrepresented — it is him, speaking.

### PMC-120 — CR: Evaluate automatic speech-to-text for Voice Recorder
- **Verified:** An evaluation doc exists (options considered, accuracy/cost, decision) and manual transcript entry still works as fallback either way.
- **Validated:** The adopt-or-skip decision is documented with reasons — no silent feature creep.

### PMC-121 — CR: Complete Amble private full-stack app (gates public static version)
- **Verified:** The private app has real permission-based login, the super-admin account (pianomanuel@gmail.com), a fresh database, is reachable only by Robert, and can never be flipped public; Robert is recorded as the founding traveler, never "patient."
- **Validated:** His private space is truly private — and the public static version has a safe gate to build against.

### PMC-122 — CR: Draft pianomanuel.com/Pianoamble scalability plan
- **Verified:** A written scalability plan exists covering growth, data carrying forward, and evolution over time.
- **Validated:** The plan matches his vision — the site morphs and carries his memories forward regardless of his physical condition.

### PMC-123 — CR: Security-directive audit across all artifacts
- **Verified:** Every artifact was checked against the audit checklist (inputs normalized/type-checked/length-limited/allow-listed; user data rendered as text, never raw HTML; no eval/unsafe handlers/unverified fetches; rate-limit + lockout; sensitive session state cleared on lockout; session-only sensitive data; sandboxed embedded content) and findings are recorded; backup happened before any major change made during remediation.
- **Validated:** The directive is enforced in the builds, not just quoted.

---

## 10. Infra / Dev — PMC-124..PMC-126

### PMC-124 — CR: Complete Azure signup + provision VM
- ⚠️ **STALE — verify means confirm obsolescence, not execution.** Robert cancelled the entire Azure VM plan on Sep 19 ("Forget azure"). Do not verify a signup path; verify whether this task should be closed as cancelled so it does not linger as false work.

### PMC-125 — CR: Identify which UI Robert wants tested in VM
- ⚠️ **STALE — same cancellation.** The VM UI-test lane died with the Azure cancellation. Verify means confirm closure, not collect a UI target.

### PMC-126 — CR: Unblock OneDrive personal sign-in
- **Verified:** Robert completed the secure sign-in himself and a test upload round-trips on OneDrive personal.
- **Validated:** The trunk mirror / encrypted-backup target is usable and the big-three key-copy boundary is intact.

---

## Flags for the SQA sign-off (too vague to verify, or blocked on Robert)

1. **PMC-89 (timesheet):** hours and destination were both unknown at drafting — cannot be verified complete until Robert supplies both.
2. **PMC-88 (superstar letter):** recipient choice among Anna Lapwood / Cameron Carpenter / Chelsea Chen was open — the checklist names one, Robert picks.
3. **PMC-124 / PMC-125 (Azure + VM UI test):** superseded by Robert's Sep 19 Azure cancellation — recommend confirming closure rather than doing the work.
4. **PMC-91..PMC-96 (HR/legal):** most items are Robert-decision-shaped; the checklist verifies each decision is recorded and actionable, not that Eve made it.
5. **PMC-34-class items (PMC-78/79/110/112/118 and PMC-27):** anything awaiting Robert-supplied lists or clarifications is blocked on him — the checklist gates on his input arriving, never on invented data.

*Drafted 2026-09-20 as V&V acceptance guidance for Sprint 1. Read-only; Robert is the final SQA sign-off on every item.*

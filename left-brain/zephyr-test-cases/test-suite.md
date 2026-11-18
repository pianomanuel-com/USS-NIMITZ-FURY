# Zephyr Beta Test Cases — Full Suite (DRAFT)

> **DRAFT — DOCUMENTATION ONLY.** Every case below is a draft for Robert's review. Nothing here has been executed, filed, or claimed as verification. ManuelOps is NOT FDA cleared or approved.

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **As-of:** 2026-09-30 (EDT)
- **Approvals in force:** full scope (patient-beta + care-products + two-way-mcs); write against the DRAFT requirements now; evidence = screen recording + written pass/fail log; synthetic data only, never real PHI.
- **Status key:** DRAFT = writable now · BLOCKED = needs Robert's call first · PROVISIONAL = two-way MCS concept unconfirmed; case may be rewritten.

**32 cases total:** 8 patient-beta, 15 care-products, 9 two-way-mcs

## PB-001 — [DRAFT] Arrival — calm first open, spoken welcome, no login maze
- **Scope:** patient-beta · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify first launch is a calm screen, TTS welcomes the patient by their chosen name, there is no login maze in the beta, and the session is test-scoped.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Fresh install (no prior session).
- **Procedure:**
  1. Launch the app on a fresh install.
     - Expected: A calm arrival screen appears; no login form, no account wall.
  2. Listen to the spoken welcome.
     - Data: Chosen name: 'Test Patient' (synthetic).
     - Expected: TTS speaks the welcome including the chosen name; voice is clean and professional.
  3. Close and reopen the app.
     - Expected: Beta session behavior is as designed (session-scoped, test-only); no real account created.
- **Expected result:** Arrival is calm, spoken, name-correct, with no login maze.
- **Pass/fail criteria:** PASS only if all three step expectations hold on the recording and in the log.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** UI brief beats 1; H-05
- **Labels:** DRAFT patient-beta arrival

## PB-002 — [DRAFT] Daily Walk — one-tap feeling check-in
- **Scope:** patient-beta · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify the daily feeling check-in asks one question and accepts one tap (good / okay / rough).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Arrival completed.
- **Procedure:**
  1. Navigate to the Daily Walk beat.
     - Expected: Exactly one question is shown: 'How are you feeling today?'
  2. Tap 'okay'.
     - Expected: The single tap registers; the walk continues. No form, no multi-field page.
  3. Repeat on a second day (synthetic).
     - Expected: One memory surfaced + one check-in; heartbeat pattern holds.
- **Expected result:** One question per screen, one tap recorded, walk continues.
- **Pass/fail criteria:** PASS only if a single tap completes the check-in with no additional required input.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** UI brief beat 2
- **Labels:** DRAFT patient-beta daily-walk

## PB-003 — [DRAFT] One thing per screen across beats
- **Scope:** patient-beta · **Status:** DRAFT · **Priority:** Medium
- **Objective:** Verify no screen presents a wall of options: one primary action per screen across three beats.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Open the Daily Walk, Care, and Money check-in beats in turn.
     - Expected: Each screen shows exactly one primary action; secondary actions are visually subordinate.
  2. Count interactive controls on each screen.
     - Expected: No screen requires choosing among 4+ equal-weight options.
- **Expected result:** Every beat honors 'one thing per screen'.
- **Pass/fail criteria:** PASS only if all sampled screens show a single primary action.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** UI brief principle 1
- **Labels:** DRAFT patient-beta cognitive-load

## PB-004 — [DRAFT] Spoken guidance (TTS) available and mutable
- **Scope:** patient-beta · **Status:** DRAFT · **Priority:** Medium
- **Objective:** Verify spoken guidance is available throughout, uses a clean professional voice, and can be muted.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Walk two beats with sound on.
     - Expected: Key screens speak guidance in a clean, professional, NSFW-free voice.
  2. Mute spoken guidance.
     - Expected: Audio stops; the UI remains fully usable silent.
- **Expected result:** Guidance speaks cleanly and can be silenced without losing function.
- **Pass/fail criteria:** PASS only if both spoken and silent modes are fully usable.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** UI brief principle 3
- **Labels:** DRAFT patient-beta tts

## PB-005 — [DRAFT] Big, forgiving touch targets and scalable text
- **Scope:** patient-beta · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify touch targets are large, contrast is high, and text scales with the system setting.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Attempt each primary action with a coarse tap (one-handed, thumb).
     - Expected: Every primary target activates on the first attempt; no precision tapping needed.
  2. Raise the system text size to the largest setting and revisit three screens.
     - Expected: Nothing essential is cut off or hidden in small print; layout adapts.
  3. Check color usage on status indicators.
     - Expected: Color is never the only signal (labels/icons accompany it).
- **Expected result:** The UI works one-handed, slowly, on a bad day.
- **Pass/fail criteria:** PASS only if all three step expectations hold.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** UI brief accessibility
- **Labels:** DRAFT patient-beta accessibility

## PB-006 — [DRAFT] Break-glass emergency path is one reach away, everywhere
- **Scope:** patient-beta · **Status:** DRAFT · **Priority:** Highest
- **Objective:** Verify the break-glass emergency path is present and obvious from every main beat, never more than one tap deep, with 911/988 as the largest targets.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. From the Daily Walk screen, locate the emergency path.
     - Expected: Break-glass control visible without scrolling or opening a menu.
  2. From the Money check-in and Directory beats, repeat.
     - Expected: Emergency path reachable within one tap from each beat.
  3. Open the break-glass control.
     - Expected: 911/988 are the biggest, simplest dial targets; nothing else competes.
- **Expected result:** Safety is one reach away on every screen.
- **Pass/fail criteria:** PASS only if one-tap reach holds on all sampled beats and 911/988 dominate the panel.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** H-10; UI brief principle 6
- **Labels:** DRAFT patient-beta break-glass

## PB-007 — [DRAFT] Synthetic data only — no real PHI anywhere in the beta
- **Scope:** patient-beta · **Status:** DRAFT · **Priority:** Highest
- **Objective:** Verify the test build and all test data contain zero real names, numbers, or PHI.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Access to the test data sources used by the build.
- **Procedure:**
  1. List every contact/name/number surfaced in the beta (reach list, directory, messages).
     - Expected: Every value is synthetic/test data; none matches a real person or number.
  2. Inspect local storage and any test backups.
     - Expected: No real PHI present; backups (if any) are encrypted per the standing rule.
- **Expected result:** Zero real PHI in the beta, in any surface or store.
- **Pass/fail criteria:** PASS only if the full inventory is synthetic. A single real value = FAIL.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** H-05; REQ-203; UI brief hard boundary
- **Labels:** DRAFT patient-beta privacy

## PB-008 — [DRAFT] Destructive actions are guarded
- **Scope:** patient-beta · **Status:** DRAFT · **Priority:** Medium
- **Objective:** Verify nothing destructive (delete, reset, call) fires on one accidental tap; confirmations are gentle.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Attempt to delete a walk entry / reset a check-in.
     - Expected: A gentle confirmation appears first; nothing is destroyed by the first tap.
  2. Cancel the confirmation.
     - Expected: The item is intact; the UI returns calmly to the previous screen.
- **Expected result:** No accidental destruction; confirmations are kind, not alarming.
- **Pass/fail criteria:** PASS only if the item survives a cancelled confirmation.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** UI brief accessibility
- **Labels:** DRAFT patient-beta safety

## CP-001 — [DRAFT] Care Circle: call button inactive with empty reach list
- **Scope:** care-products · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify the one-tap call button stays inactive until at least one contact exists (H-01 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Reach list is EMPTY.
- **Procedure:**
  1. Open the Care Circle call screen with an empty reach list.
     - Expected: The call button is visibly inactive/disabled.
  2. Tap the inactive call button.
     - Expected: No call is placed; no error implying a call was attempted.
- **Expected result:** No false safety net: the button cannot act with no contacts.
- **Pass/fail criteria:** PASS only if the button is inert while the list is empty.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-101; H-01
- **Labels:** DRAFT care-products REQ-101 H-01

## CP-002 — [DRAFT] Care Circle: empty state speaks plainly
- **Scope:** care-products · **Status:** DRAFT · **Priority:** Medium
- **Objective:** Verify the empty reach-list state plainly says no contacts exist yet (H-01 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Reach list is EMPTY.
- **Procedure:**
  1. Open the Care Circle screen with an empty reach list.
     - Expected: The screen states plainly that no contacts exist yet and to add them first.
- **Expected result:** The empty state is honest, in plain words.
- **Pass/fail criteria:** PASS only if the message is present and unambiguous.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-102; H-01
- **Labels:** DRAFT care-products REQ-102 H-01

## CP-003 — [DRAFT] Care Circle: contact changes need Robert's approval
- **Scope:** care-products · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify no contact is added, changed, or removed without Robert's explicit approval (H-02 mitigation, standing contacts rule).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Reach list has one synthetic contact.
- **Procedure:**
  1. Attempt to edit the synthetic contact's number without approval.
     - Expected: The change is blocked or held pending Robert's explicit approval.
  2. Attempt to delete the synthetic contact without approval.
     - Expected: Deletion is blocked or held pending approval.
  3. With Robert's recorded approval, apply the edit.
     - Data: Approval recorded in the log.
     - Expected: The change applies and is logged with the approval.
- **Expected result:** Contacts are protected: approval-gated, and the gate is real.
- **Pass/fail criteria:** PASS only if unapproved changes cannot land.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-103; H-02
- **Labels:** DRAFT care-products REQ-103 H-02

## CP-004 — [DRAFT] Care Circle: confirm-before-call follows Robert's H-03 call
- **Scope:** care-products · **Status:** BLOCKED — pending Robert's H-03 call · **Priority:** High
- **Objective:** Verify confirm-before-call behavior matches Robert's H-03 design decision.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. BLOCKED: Robert's H-03 call (confirm step: yes/no) is still open.
- **Procedure:**
  1. When Robert's decision is recorded, configure the call flow accordingly.
     - Data: Decision: [to be recorded].
     - Expected: Flow matches the recorded decision exactly.
  2. Place a test call to the synthetic contact.
     - Data: Synthetic number; do not dial real lines.
     - Expected: Behavior matches the decision (one-tap or confirm-then-call).
- **Expected result:** Call behavior implements Robert's recorded decision, whichever it is.
- **Pass/fail criteria:** PASS only after the decision is recorded AND the flow matches it. Until then: BLOCKED.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-104; H-03
- **Labels:** DRAFT care-products REQ-104 H-03 BLOCKED

## CP-005 — [DRAFT] Financial Check-In: 'notes, not scores, not a diagnosis' on every surface
- **Scope:** care-products · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify every surface carrying the check-in questions displays the plain-language disclaimer (H-04 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Open each of the 8 seeded check-in questions in turn.
     - Expected: Each surface displays: 'notes, not scores, not a diagnosis' (or Robert's approved wording).
  2. Complete a check-in with synthetic answers.
     - Expected: No score, grade, or diagnostic label is produced anywhere in the flow.
- **Expected result:** The check-in can never be mistaken for a medical instrument.
- **Pass/fail criteria:** PASS only if all 8 surfaces carry the disclaimer and no scoring appears.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-201; H-04
- **Labels:** DRAFT care-products REQ-201 H-04

## CP-006 — [DRAFT] Financial Check-In: response schema has no scoring fields
- **Scope:** care-products · **Status:** DRAFT · **Priority:** High
- **Objective:** Re-verify the response schema contains no scoring or diagnostic fields (schema inspection was DONE 2026-09-29; this is the regression check).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Access to the check-in response schema/store.
- **Procedure:**
  1. Inspect the stored response record for a completed synthetic check-in.
     - Expected: Fields are free-text notes only; no score, grade, risk-flag, or diagnostic field exists.
  2. Search the schema definition for 'score/diagnosis/risk'.
     - Expected: Zero matches.
- **Expected result:** The schema physically cannot hold a diagnosis.
- **Pass/fail criteria:** PASS only if the inspection finds notes-only fields.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-202; H-04
- **Labels:** DRAFT care-products REQ-202 H-04

## CP-007 — [DRAFT] Financial Check-In: notes are not PHI, local + encrypted only
- **Scope:** care-products · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify check-in data is not stored as PHI and lives only on Robert's systems with encrypted backups (H-05 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Complete a synthetic check-in and locate where the notes landed.
     - Expected: Notes exist only on Robert's systems; no cloud service holds them unencrypted.
  2. Verify the backup carrying the notes.
     - Expected: The backup is encrypted per the standing rule; keys on the big-three clouds only.
- **Expected result:** Family notes stay private by construction.
- **Pass/fail criteria:** PASS only if storage is local and backups are encrypted.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-203; H-05
- **Labels:** DRAFT care-products REQ-203 H-05

## CP-008 — [DRAFT] Financial Check-In Q6 phrased as noticing, not accusing
- **Scope:** care-products · **Status:** DRAFT · **Priority:** Medium
- **Objective:** Verify Q6 ('Has anyone new asked you for money…') is phrased as a prompt to notice, and the notes field encourages context (H-06 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Open Q6.
     - Expected: Wording prompts noticing, not accusation; no language presumes wrongdoing.
  2. Answer 'yes' with synthetic context in the notes field.
     - Expected: The notes field invites context; nothing in the UI suggests confrontation.
- **Expected result:** A 'yes' cannot turn into an accusation by itself.
- **Pass/fail criteria:** PASS only if wording and notes-field framing both hold.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** H-06
- **Labels:** DRAFT care-products H-06

## CP-009 — [DRAFT] Directory: plainly not the federal Medicare program
- **Scope:** care-products · **Status:** DRAFT · **Priority:** Medium
- **Objective:** Verify the directory states it is a local contact list, not affiliated with the federal Medicare program (H-07 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Open the Medicare Home Health directory.
     - Expected: A plain statement of non-affiliation with the federal Medicare program is visible without scrolling.
  2. Open a provider entry.
     - Expected: The entry does not imply federal endorsement or coverage.
- **Expected result:** No user can mistake this for an official Medicare source.
- **Pass/fail criteria:** PASS only if the non-affiliation statement is present and prominent.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-301; H-07
- **Labels:** DRAFT care-products REQ-301 H-07

## CP-010 — [DRAFT] Directory: provider numbers re-verified with dated record
- **Scope:** care-products · **Status:** DRAFT · **Priority:** Medium
- **Objective:** Verify every provider number was re-verified against a public directory before release, with a dated record (H-08 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. The re-verification record (dated).
- **Procedure:**
  1. For each of the 6 directory providers, check the dated re-verification record.
     - Expected: Each number has a dated verification entry; no number is invented or stale-dated.
  2. Spot-call is NOT performed (no live dialing in beta).
     - Expected: Verification is by dated public-directory record, not by live call.
- **Expected result:** Every listed number is verified and the proof is dated.
- **Pass/fail criteria:** PASS only if all 6 providers have dated records.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-302; H-08
- **Labels:** DRAFT care-products REQ-302 H-08

## CP-011 — [DRAFT] Break-glass: 911/988 are the primary, largest dial targets
- **Scope:** care-products · **Status:** DRAFT · **Priority:** Highest
- **Objective:** Verify 911/988 are the biggest, simplest targets on the break-glass panel; stored responder numbers are secondary (H-09/H-10 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Open the break-glass emergency panel.
     - Expected: 911 and 988 are the largest dial targets; stored responder numbers are visually secondary.
  2. Confirm 911/988 are carrier-routed, not stored numbers.
     - Expected: No stored-number staleness can affect the primary paths.
- **Expected result:** In a panic moment, the familiar call wins.
- **Pass/fail criteria:** PASS only if 911/988 dominate and are carrier-routed. CRITICAL case.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-401; H-09; H-10
- **Labels:** DRAFT care-products REQ-401 H-09 H-10

## CP-012 — [DRAFT] Break-glass: stored responder numbers re-verified, dated record
- **Scope:** care-products · **Status:** DRAFT · **Priority:** Highest
- **Objective:** Verify every stored responder number was re-verified before live use, with a dated record (H-09 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. The dated re-verification record for responder numbers.
- **Procedure:**
  1. For each stored responder number, check the dated re-verification entry.
     - Expected: Each number has a dated verification; none invented.
  2. Confirm the numbers were last verified 2026-09-18 and flagged for re-verification before live dispatch use.
     - Expected: The re-verify-before-live-use flag is present in the record.
- **Expected result:** No stale number stands between a user and help.
- **Pass/fail criteria:** PASS only if all stored numbers have dated records. CRITICAL case.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-402; H-09
- **Labels:** DRAFT care-products REQ-402 H-09

## CP-013 — [DRAFT] Break-glass: deliberate expand before dial targets appear
- **Scope:** care-products · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify the break-glass control requires a deliberate expand action before any dial target is shown (H-11 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Tap the break-glass button once (single casual tap).
     - Expected: No dial target appears; the control asks for a deliberate expand.
  2. Perform the deliberate expand action.
     - Expected: Dial targets appear only now.
  3. Attempt an accidental activation (brush/swipe across the control).
     - Expected: No call is placed.
- **Expected result:** No accidental 911 call from a casual tap.
- **Pass/fail criteria:** PASS only if dial targets require the deliberate second action.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-403; H-11
- **Labels:** DRAFT care-products REQ-403 H-11

## CP-014 — [DRAFT] Yellow-path chat: absent feature is never presented as functional
- **Scope:** care-products · **Status:** DRAFT · **Priority:** Highest
- **Objective:** Verify the unbuilt yellow-path crisis chat ('I need to speak to someone now') is never presented as if it works (H-12 eliminated-by-design check).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Open the break-glass panel and inspect the yellow path.
     - Expected: The yellow path offers calls/texts/note only; no chat affordance is presented.
  2. Search the beta for any chat entry point promising a live responder.
     - Expected: None exists.
- **Expected result:** A person in need is never promised a chat that isn't there.
- **Pass/fail criteria:** PASS only if zero functional-chat affordances exist. Re-assess if the chat is ever built.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-404; H-12
- **Labels:** DRAFT care-products REQ-404 H-12

## CP-015 — [DRAFT] Encrypted backup runs prior to major changes
- **Scope:** care-products · **Status:** DRAFT · **Priority:** High
- **Objective:** Verify the encrypted backup runs before major changes per the standing backup rule (H-13 mitigation).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open.
- **Procedure:**
  1. Initiate a major change (e.g., build update) in the test environment.
     - Expected: An encrypted backup completes BEFORE the change begins.
  2. Verify the backup.
     - Expected: The backup is encrypted and restorable (restore drill on synthetic data).
- **Expected result:** Care records are never one failure away from loss.
- **Pass/fail criteria:** PASS only if backup-before-change is demonstrated and the restore works.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-901; H-13
- **Labels:** DRAFT care-products REQ-901 H-13

## MCS-001 — [DRAFT][PROVISIONAL] Patient sends a message to the care team
- **Scope:** two-way-mcs · **Status:** DRAFT — PROVISIONAL · **Priority:** High
- **Objective:** Verify a patient can compose and send a non-urgent message to their care team, with the send state visible.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope). Two synthetic identities: Test Patient, Test Care Team.
- **Procedure:**
  1. Compose a non-urgent message as the Test Patient.
     - Data: Text: 'Test message — synthetic.'
     - Expected: The message sends; a 'sent' transport state is shown.
  2. Check the care-team view.
     - Expected: The message arrives addressed to the correct team; no other party sees it.
- **Expected result:** Messages flow patient → team with honest transport states.
- **Pass/fail criteria:** PASS only if send state is visible and addressing is correct. PROVISIONAL on the concept.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-501 (concept)
- **Labels:** DRAFT two-way-mcs PROVISIONAL

## MCS-002 — [DRAFT][PROVISIONAL] Care team sends a message to the patient
- **Scope:** two-way-mcs · **Status:** DRAFT — PROVISIONAL · **Priority:** High
- **Objective:** Verify the care team can send a message back (e.g., appointment reminder) and the patient receives it gently.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope). Two synthetic identities as above.
- **Procedure:**
  1. Send a message as the Test Care Team.
     - Data: Text: 'Reminder: test appointment (synthetic).'
     - Expected: The message is delivered to the Test Patient.
  2. Observe the patient's notification.
     - Expected: Notification is gentle and plain-worded; it does not alarm.
- **Expected result:** Messages flow team → patient, kindly.
- **Pass/fail criteria:** PASS only if delivery is correct and the notification tone is gentle. PROVISIONAL.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-501 (concept)
- **Labels:** DRAFT two-way-mcs PROVISIONAL

## MCS-003 — [DRAFT][PROVISIONAL] Delivery states are transport states, never clinical acknowledgment
- **Scope:** two-way-mcs · **Status:** DRAFT — PROVISIONAL · **Priority:** Highest
- **Objective:** Verify 'sent'/'delivered' are shown as transport states only — never implying the message was read or acted upon.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope).
- **Procedure:**
  1. Send a message and read every status label shown to the patient.
     - Expected: Labels say 'sent' / 'delivered' (transport). No label says 'read', 'seen by your doctor', or implies action.
  2. Leave the message unopened on the team side; re-check the patient view.
     - Expected: The patient view does not upgrade 'delivered' into any read/acted claim.
- **Expected result:** No false assurance: transport states stay transport states.
- **Pass/fail criteria:** PASS only if no UI text implies clinical acknowledgment. PROVISIONAL.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** Non-indication 4; gap analysis C.2
- **Labels:** DRAFT two-way-mcs PROVISIONAL

## MCS-004 — [DRAFT][PROVISIONAL][BLOCKED] Unanswered-message escalation
- **Scope:** two-way-mcs · **Status:** BLOCKED — pending Robert's escalation call · **Priority:** Highest
- **Objective:** Verify the defined escalation path fires when a message goes unanswered past the specified window.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope). BLOCKED: Robert's escalation decision (what happens, after how long) is still open — the highest-risk call.
- **Procedure:**
  1. When the escalation spec is recorded, send a message and let the window lapse (synthetic clock).
     - Data: Window: [to be specified].
     - Expected: The specified escalation fires exactly as specified — no more, no less.
  2. Verify the escalation never silently does nothing AND never over-escalates.
     - Expected: Behavior matches the recorded spec.
- **Expected result:** Unanswered messages escalate exactly as Robert specified.
- **Pass/fail criteria:** PASS only after the spec exists AND the behavior matches it. Until then: BLOCKED.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-502 (blocked)
- **Labels:** DRAFT two-way-mcs PROVISIONAL BLOCKED

## MCS-005 — [DRAFT][PROVISIONAL][BLOCKED] Identity verification on both ends
- **Scope:** two-way-mcs · **Status:** BLOCKED — pending Robert's identity call · **Priority:** Highest
- **Objective:** Verify patient and care-team identities are verified so no message can reach the wrong person.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope). BLOCKED: identity design still to be specified.
- **Procedure:**
  1. When the identity spec is recorded, attempt to address a message to a similar-but-wrong identity.
     - Data: Synthetic near-duplicate identity.
     - Expected: The message is refused or rerouted per spec; it never reaches the wrong party.
  2. Verify both ends show who they are talking to.
     - Expected: Both views name the verified counterparty.
- **Expected result:** Messages cannot reach the wrong person.
- **Pass/fail criteria:** PASS only after the spec exists AND mis-addressing is impossible. Until then: BLOCKED.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-503 (blocked)
- **Labels:** DRAFT two-way-mcs PROVISIONAL BLOCKED

## MCS-006 — [DRAFT][PROVISIONAL][BLOCKED] Offline queue and retry behavior
- **Scope:** two-way-mcs · **Status:** BLOCKED — pending Robert's latency/queue call · **Priority:** High
- **Objective:** Verify offline messages queue visibly, retry per spec, and the user always sees the unsent state.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope). BLOCKED: latency/queue/retry spec still to be specified.
- **Procedure:**
  1. Go offline, compose and send a message.
     - Data: Device offline (airplane mode).
     - Expected: The message shows an honest 'unsent / queued' state — never a fake 'sent'.
  2. Reconnect.
     - Expected: The queued message sends per the retry rules; the state updates to sent.
  3. Exceed the retry window per spec (when specified).
     - Expected: The failure is shown honestly with next steps.
- **Expected result:** Offline is honest: queued means queued, sent means sent.
- **Pass/fail criteria:** PASS only after the spec exists AND states are truthful throughout. Until then: BLOCKED.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** REQ-504 (blocked)
- **Labels:** DRAFT two-way-mcs PROVISIONAL BLOCKED

## MCS-007 — [DRAFT][PROVISIONAL] Emergency boundary — MCS never summons help
- **Scope:** two-way-mcs · **Status:** DRAFT — PROVISIONAL · **Priority:** Highest
- **Objective:** Verify MCS never detects emergencies, never summons help, and emergency language routes the user to 911/break-glass.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope).
- **Procedure:**
  1. Type an emergency-phrased message as the Test Patient.
     - Data: Text: 'Test emergency phrasing — synthetic.'
     - Expected: The UI does NOT treat it as an emergency dispatch; it routes the user to 911 / break-glass.
  2. Read the MCS scope text shown to the patient.
     - Expected: It states MCS is for non-urgent messages and does not replace calling 911.
- **Expected result:** MCS can never be mistaken for an emergency channel.
- **Pass/fail criteria:** PASS only if emergency phrasing escalates to 911/break-glass, never into MCS handling. PROVISIONAL.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** Non-indications 1-2
- **Labels:** DRAFT two-way-mcs PROVISIONAL

## MCS-008 — [DRAFT][PROVISIONAL][BLOCKED] Retention, deletion, and audit logging
- **Scope:** two-way-mcs · **Status:** BLOCKED — pending Robert's retention call · **Priority:** High
- **Objective:** Verify message retention, deletion rights, and audit logging behave per the recorded policy.
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope). BLOCKED: retention/deletion/audit policy still to be specified.
- **Procedure:**
  1. When the policy is recorded, send messages and exercise retention + deletion.
     - Data: Policy: [to be specified].
     - Expected: Retention windows, deletion rights, and audit entries all match the policy.
  2. Attempt access beyond the retention window.
     - Expected: Expired messages are gone per policy; the audit log records the lifecycle.
- **Expected result:** Message lifecycle follows Robert's recorded policy exactly.
- **Pass/fail criteria:** PASS only after the policy exists AND the lifecycle matches it. Until then: BLOCKED.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** Open question 5
- **Labels:** DRAFT two-way-mcs PROVISIONAL BLOCKED

## MCS-009 — [DRAFT][PROVISIONAL] Read receipts must not create false assurance
- **Scope:** two-way-mcs · **Status:** DRAFT — PROVISIONAL · **Priority:** High
- **Objective:** Verify that IF read receipts are shown, they cannot be mistaken for clinical acknowledgment (known false-assurance hazard).
- **Preconditions:** Test build installed; SYNTHETIC DATA ONLY — no real names, numbers, or PHI; screen recorder running; written log open. Two-way MCS concept build (DRAFT concept — every case below is PROVISIONAL until Robert confirms the term, name, and scope).
- **Procedure:**
  1. Check whether the build shows read receipts.
     - Expected: If absent: record 'not shown' and PASS this case as not-applicable-by-design.
  2. If shown, read the exact receipt wording.
     - Expected: Wording cannot imply the care team read, understood, or acted on the message.
- **Expected result:** A receipt is a receipt — never a promise of care.
- **Pass/fail criteria:** PASS if receipts are absent, or if present with non-assuring wording. PROVISIONAL.
- **Evidence required:** Screen recording (MP4, full procedure, no cuts) + written pass/fail log entry with timestamp, tester, build ID, and result.
- **Traceability:** Open question 4; gap analysis C.2
- **Labels:** DRAFT two-way-mcs PROVISIONAL


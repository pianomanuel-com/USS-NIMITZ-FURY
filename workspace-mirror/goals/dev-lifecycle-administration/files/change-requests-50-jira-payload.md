# 50 Change Requests — Jira creation payload (PMC)

**Status: DRAFTED, NOT YET CREATED.** Creation requires a browser-task-capable
agent (generic subagents cannot drive the live browser). Runbook at the end.

**Robert's directive (2026-09-18): PRIORITIZE THE BURN DOWN CHART.** PMC-66
(Epic: Burn Down) and PMC-67..PMC-76 sit at the top of the trunk queue, ahead
of all 50 CRs. Overlap rule applied: **CR-14 overlaps PMC-67 — it is LINKED
to PMC-67 and will NOT be created as a standalone issue** (49 new issues +
1 link). No other CR overlaps burn-down work.

- Project: **PMC** (pianomanuel.atlassian.net)
- Issue type: **Task** for all 50
- Summary format: starts with `CR:`
- Assignee: leave **Unassigned**; Priority per entry below
- Hard rules: do NOT edit, move, close, or delete any existing issue; do NOT
  touch PMC-1..PMC-76 or any other existing key; reuse the existing Google SSO
  session; never submit a login form; if the session expired, stop and report.

All 50 are grounded in Robert's real backlog (Sep 18–19, 2026): the ~20
outstanding work items, the 72 open PMC issues, the dev-team operating model,
the standing security directive, the 10 HIPAA-compliance draft policies, the
PHI/doctor-portal package, Family Connect, the HR/legal drafts, the patent
poll, contacts work, and artifact hardening needs. No filler, no invented scope.

---

## CONTACTS

### CR-01 — `CR: Resolve iPhone contact-count discrepancy (536 vs 2,638 baseline)`
- **Priority:** High
- **Description:** Live iPhone count (~536) disagrees with the settled
  post-Facebook-import baseline (~2,638 contacts / 676 emails / 198 phones,
  change window 4:54–6:42 PM EDT Sep 18). Robert must inspect Contacts
  account/group filters and the visible count on the iPhone. iPhone is
  authoritative; ignore iPad counts. No automated deletion, merge, or
  restoration until resolved.

### CR-02 — `CR: Clarify "Update all contacts" scope before any live change`
- **Priority:** Highest
- **Description:** Robert said "Update all contacts" — meaning still unclear.
  Do NOT touch live contacts until he clarifies. Before any live change,
  create and round-trip verify another end-to-end encrypted backup (Robert
  holds the keys). No automatic restoration, merge, or deletion.

### CR-03 — `CR: Document iPhone contact URL-field edit limitation`
- **Priority:** Low
- **Description:** Contact URL/website fields are not exposed by any contacts
  command (create/update/search/delete schemas have no URL parameter; neither
  live search nor the cached device-data store returns URL fields). They can
  only be edited in the Contacts app itself. Record this as a known
  limitation so future requests route correctly.

### CR-04 — `CR: Build contacts auto read / sort / reclaim-space maintenance`
- **Priority:** Medium
- **Description:** Future work from the emergency-safety system: automatic
  database maintenance that reads, sorts, and reclaims space in the contacts
  store. Design as a scheduled, logged job; never delete without Robert's
  explicit direction (see CR-02).

### CR-05 — `CR: Verify contacts-encryption key copies on big-three clouds`
- **Priority:** Medium
- **Description:** Robert's storage boundary: contacts-encryption key copies
  may exist ONLY on Google Drive, OneDrive, and iCloud — no other platforms.
  Verify one copy on each; report any missing or extra copies.

## SOCIAL

### CR-06 — `CR: Obtain Robert's media choice for Instagram upload`
- **Priority:** Medium
- **Description:** Instagram (@pianomanuel) can publish posts/reels/stories
  only after Robert explicitly chooses the public write AND supplies workspace
  media. Ask him what media he wants uploaded. Never auto-retry a possibly
  successful publish. Public content must be clean, professional, factual,
  plain text, approved.

### CR-07 — `CR: Decide daily Facebook/Instagram follower tracking`
- **Priority:** Low
- **Description:** "Yes, track it daily" was displayed but not selected; no
  daily social-count schedule exists. Ask Robert whether he wants daily
  tracking of Facebook + Instagram counts; create the schedule only on his yes.

### CR-08 — `CR: Plan SoundCloud upload workflow (browser, Robert signed in)`
- **Priority:** Low
- **Description:** SoundCloud (soundcloud.com/pianomanuel, 24 tracks) has no
  CLI/skill — uploads happen only via browser with Robert signed in. Robert
  wants to use it for posting/building a following. Draft the upload workflow
  for his signed-in session.

### CR-09 — `CR: Update TikTok bio in-app with pianist bio`
- **Priority:** Low
- **Description:** TikTok @pianomanuel88 has an empty bio and no connector, so
  no automated bio edit is possible. Robert should paste the pianist bio into
  the app himself; prepare the exact bio text for him to copy.

## EMAIL / DOCS / CALENDAR

### CR-10 — `CR: Resolve autobiography/résumé open items; email to pianomanuel@gmail.com`
- **Priority:** High
- **Description:** Drafts awaiting his review at
  ~/workspace/your_files/autobiography-draft.md (v3) and resume-draft.md (v2).
  Open items: (1) St. Stephen's date conflict 1991–2010 vs 1994–2010;
  (2) Omnicell must not appear in public work history; (3) BvFTD wording —
  docx says "living with a BvFTD diagnosis" but he described phenocopy FTD as
  potential only; (4) confirm address + phone stay in. Email only after his
  approval; outbound send needs his approval-card tap.

### CR-11 — `CR: Verify 9/19 9:00 AM superstar-letter reminder; sculpt modern-Diane-Bish letter`
- **Priority:** Medium
- **Description:** Cron superstar-letter-reminder fired Sat Sep 19, 2026 9:00
  AM EDT — verify it executed. Then sculpt the letter to a modern-day Diane
  Bish superstar (Anna Lapwood, Cameron Carpenter, Chelsea Chen) from his
  my_life_2026.docx arc (Sea Scout Ship 84 → Diane Bish split concert).

### CR-12 — `CR: Submit weekly timesheet (hours + destination TBD)`
- **Priority:** Medium
- **Description:** ~/workspace/your_files/weekly-timesheet-2026-09-14.xlsx
  remains unsubmitted; hours and destination unknown. Obtain both from Robert,
  then submit.

### CR-13 — `CR: Verify daily release-book cron delivery`
- **Priority:** Medium
- **Description:** Cron daily-release-book (8:00 AM America/New_York) builds
  the cumulative release-documentation Word doc and emails pianomanuel@gmail.com
  (Edition 1 sent 2026-09-18 16:32 EDT). Verify ongoing daily delivery and
  that the Jira open-issue inventory refreshes.

### CR-14 — `CR: Decide Monday–Friday 9:30 AM release automation (PMC-67)` — **LINKED, DO NOT CREATE**
- **Priority:** Low
- **Description:** **OVERLAP — linked to existing PMC-67** ("Dynamic website
  updates — release build M–F at 9:30 AM ET", child of the Burn Down epic
  PMC-66) per Robert's no-duplication rule. No standalone issue is created
  for CR-14; the decision lives on PMC-67. (Original note: no Monday–Friday
  9:30 AM release automation/calendar event has been verified; it exists only
  as PMC-67. Robert decides whether to build it.)

## HR / LEGAL / CORPORATE

### CR-15 — `CR: Decide entity type + formation state`
- **Priority:** High
- **Description:** ManuelOps is an operating name; no legal entity exists.
  Drafts at ~/workspace/business/hr-legal/ (hr-standards-us.md,
  corporate-formation-checklist.md, regulatory-compliance-checklist.md,
  followup-tracker.md) are attorney-review-required. Robert must choose entity
  type and formation state before any filing.

### CR-16 — `CR: Engage business attorney (formation + HR/legal review)`
- **Priority:** High
- **Description:** All HR/legal drafts need licensed-attorney review before
  any filing, hiring, or publication. Obtain Robert's pick of attorney and
  open the engagement.

### CR-17 — `CR: Engage CPA`
- **Priority:** Medium
- **Description:** No CPA engaged. Needed for entity formation, tax posture,
  and the Senior Bonus Fund figures (amounts currently NULL by rule — never
  invent financial figures).

### CR-18 — `CR: Obtain HR bonus-proposal inputs (senior roster + figures)`
- **Priority:** Medium
- **Description:** Robert asked for a bonus structure where senior-level staff
  get bonuses. No employee roster or HR proposal on file. Ask Robert for both;
  Senior Bonus Fund seeded with amounts NULL in ~/workspace/game-data/fund/.

### CR-19 — `CR: Confirm Robert sole owner; Eve CEO authority operational only`
- **Priority:** Medium
- **Description:** Business charter is draft awaiting his approval. Confirm:
  Robert sole owner; Eve's CEO authority is operational only. Owner holds final
  say on spending, legal, hiring, publication, signatures.

### CR-20 — `CR: Decide form-now vs wait-for-revenue/first-hire`
- **Priority:** Medium
- **Description:** Open decision from the corporate formation checklist: form
  the entity now, or wait for revenue/first hire. Robert's call; record it in
  ~/workspace/business/hr-legal/followup-tracker.md.

## PATENTS

### CR-21 — `CR: Run patent-team poll vote #1 (first-filing priority)`
- **Priority:** Medium
- **Description:** Poll at
  ~/workspace/business/patents/registration-patents-team-poll.md (12 topics).
  Run topic #1: first-filing priority — options include his peer-to-peer
  "brain" database concept for bvFTD. Draft only, not legal advice.

### CR-22 — `CR: Complete public-disclosure audit`
- **Priority:** High
- **Description:** Poll topic #4. A public-disclosure audit is required before
  any filing decision; disclosures can destroy patentability. Licensed patent
  attorney must review.

### CR-23 — `CR: Kick off prior-art search`
- **Priority:** Medium
- **Description:** Poll topic #7. Needed to assess patentability of the
  first-filing candidates (including the "brain" P2P concept). Nothing filed,
  no money spent to date.

## PHI / DOCTOR PORTAL / HIPAA

### CR-24 — `CR: Visual critique of doctor-portal rendered page`
- **Priority:** High
- **Description:** Artifact `doctor-portal-private-demo` built (private,
  unshared) but the rendered page was never visually inspected — banners,
  labels, and the four views (real-patient honest empty state, BOGUS view,
  SYNTHETIC research view, structure map) need a look before Robert's review.
  Confirm the copyright-reference notice and demo-shell honesty banner render.

### CR-25 — `CR: Attorney review of 10 HIPAA draft policies`
- **Priority:** High
- **Description:** ~/workspace/game-data/hipaa-compliance/ holds 10 policies,
  all v0.1-DRAFT, 0 approved, 0 attorney-reviewed. Each is stamped
  not-legal-advice. Engage a qualified attorney to review before any approval.

### CR-26 — `CR: Robert's approval of HIPAA policies (0 approved)`
- **Priority:** High
- **Description:** All 10 draft policies await Robert's approval (post
  attorney review, CR-25). Nothing is approved policy until he says so.

### CR-27 — `CR: Obtain focus-group roster names`
- **Priority:** Medium
- **Description:** Focus-group plan at
  ~/workspace/game-data/phi/focus-group-plan.md is complete (60-min session
  outline, consent requirement, synthetic-data-only rule) but the roster table
  is at 0 rows. Names come only from Robert.

### CR-28 — `CR: Execute focus-group consent process`
- **Priority:** Medium
- **Description:** Consent is required before any focus-group session; no real
  PHI in sessions — synthetic data only. Run the consent flow once the roster
  (CR-27) exists.

### CR-29 — `CR: Plan real-PHI intake key ceremony (future)`
- **Priority:** Low
- **Description:** No real PHI exists today (mask/encrypt run found 0 real
  rows — honest). If real data ever arrives, intake needs a key ceremony with
  Robert (he holds all keys) and the BAA chain (CR-30) first. Plan only; no
  action until he directs.

### CR-30 — `CR: Establish BAA chain before any real PHI`
- **Priority:** High
- **Description:** baa_vendors table is honestly empty — no vendors invented.
  Before any real PHI touches the system, execute Business Associate
  Agreements with every vendor in the chain. Demo shell is not a clinical
  system; HIPAA review + BAA chain required before real use.

### CR-31 — `CR: Activate Compliance Officer working role + audit cadence`
- **Priority:** Medium
- **Description:** Role spec at
  ~/workspace/goals/dev-lifecycle-administration/files/compliance-officer-role.md:
  working role (not an employee), reports to Robert, owns compliance records,
  audits, training, incident response. Activate the role and set the audit
  cadence.

### CR-32 — `CR: Drill incident/breach reporting procedure`
- **Priority:** Medium
- **Description:** Per Robert's HIPAA stance (Sep 18): testing on synthetic
  data is acceptable as long as the team acts responsibly — reports incidents,
  never infringes. incident_log is honestly empty (nothing invented). Drill
  the reporting procedure so the team can execute it for real.

### CR-33 — `CR: Expand masked research dataset for testing`
- **Priority:** Low
- **Description:** mask_and_encrypt.py produced 3 masked research rows
  (Safe-Harbor-style: names→tokens, dates→year-only, contacts stripped;
  AES-256-GCM round-trip verified). Expand the synthetic research dataset as
  testing needs grow. Never mix synthetic and real records.

## CARE PRODUCTS

### CR-34 — `CR: Obtain care-circle contacts for call button`
- **Priority:** High
- **Description:** ~/workspace/game-data/care-circle/ (one-tap reach list:
  nurse / loved one / financial advisor / bank) is EMPTY — names and numbers
  come only from Robert, never invented. Call-button UI is queued for the
  patient app and activates once contacts exist.

### CR-35 — `CR: Re-verify Medicare home-health directory numbers before live use`
- **Priority:** Medium
- **Description:** ~/workspace/game-data/medicare-home-health/ is a local
  directory (not affiliated with federal Medicare): 3 home-health agencies +
  3 funeral homes near Moon Twp/Coraopolis, found via public search
  2026-09-18. Re-verify every number before live use; never invent responder
  numbers.

### CR-36 — `CR: Obtain check-ins roster + frequencies`
- **Priority:** Medium
- **Description:** ~/workspace/game-data/check-ins/ (roster + check-in log;
  due list derived from frequency vs latest entry) is EMPTY. Roster, contact
  info, and check-in frequencies come only from Robert. Privacy rule: local
  only, encrypted backups only, never published; no diagnosis details stored.

### CR-37 — `CR: Prioritize home-safety equipment checklist`
- **Priority:** Medium
- **Description:** ~/workspace/game-data/home-safety/ holds a 15-item
  fall-prevention equipment checklist by area (bathroom/bedroom/stairs/kitchen/
  general) with needed→acquired→installed status. Robert's timing guidance:
  install early, before diagnosis. Prioritize with him.

### CR-38 — `CR: Privacy review of financial-check sessions log`
- **Priority:** Low
- **Description:** ~/workspace/game-data/financial-check/ holds 8
  plain-language money-management check-in questions with sessions/responses
  tables. Standing disclaimer: family check-in log, NOT a medical/diagnostic
  instrument; notes not scores; no PHI. Review privacy handling of stored
  sessions.

## EMERGENCY

### CR-39 — `CR: Wire yellow-button live chat database (future build)`
- **Priority:** Medium
- **Description:** Break-glass page (artifact `emergency-break-glass-button`):
  GREEN cancel / YELLOW talk-now / RED 911 paths exist, but the live
  database-backed chat for the yellow path is marked future wiring (static
  artifact). Build the chat system backed by a new database when scheduled.

### CR-40 — `CR: Re-verify emergency responder numbers before live use`
- **Priority:** Medium
- **Description:** ~/workspace/game-data/emergency-responders/ holds verified
  local numbers (Moon Twp PD non-emergency 412-262-5000, citizen requests
  412-262-1700, PA State Police 412-787-2000, 911, 988, Poison Control
  1-800-222-1222) + Allegheny County 911 form, verified 2026-09-18. Never
  invent responder numbers; re-verify before live use.

## ARTIFACT HARDENING

### CR-41 — `CR: Family Connect private full-stack/native auth layer`
- **Priority:** High
- **Description:** Artifact `family-connect` is a static demo: its client-side
  rolling-code flow is NOT server-verified production authentication. Real
  security requires a private full-stack/native authentication layer. Build it
  before any real family use; never describe simulated security as real.

### CR-42 — `CR: Obtain Family Connect family roster`
- **Priority:** Medium
- **Description:** Family roster remains empty until Robert supplies people.
  Obtain the roster; keep all data session-only per the security directive.

### CR-43 — `CR: Record genuine Robert spokesperson video for Sentinel console`
- **Priority:** Medium
- **Description:** Artifact `sentinel-security-console` carries the
  placeholder "Spokesperson: Joseph Robert Manuel, IV — recording coming
  soon." Unrelated TikTok hiking footage was removed Sep 19. Await a genuine
  Robert recording; never represent anyone else as him.

### CR-44 — `CR: Evaluate automatic speech-to-text for Voice Recorder`
- **Priority:** Low
- **Description:** Artifact `voice-recorder` ships with manual transcript entry;
  no automatic speech-to-text. Evaluate adding STT; keep the manual path as
  fallback.

### CR-45 — `CR: Complete Amble private full-stack app (gates public static version)`
- **Priority:** Medium
- **Description:** Per Robert's direction: build a FRESH public static version
  only AFTER the private full-stack app (slug: private-web-app) finishes.
  Private app: real permission-based login, super administrator account
  (pianomanuel@gmail.com), fresh database, private to Robert only — it can
  never be flipped public. Robert is the founding traveler, never "patient."

### CR-46 — `CR: Draft pianomanuel.com/Pianoamble scalability plan`
- **Priority:** Medium
- **Description:** Robert's vision (Sep 18): "this scale able pianoamble.com
  will morph if the ai keeps up this good work" — the site must be scalable
  and able to evolve over time, carrying his memories forward regardless of
  physical condition. Draft the scalability plan.

### CR-47 — `CR: Security-directive audit across all artifacts`
- **Priority:** High
- **Description:** Apply Robert's standing security directive (Sep 18) to
  every build: "Close all vulnerabilities. Guard for intruders. Only accept
  normalized and packaged in secure containers." Audit checklist: normalized/
  type-checked/length-limited/allow-listed inputs; user data rendered as text,
  never raw HTML; no eval/unsafe handlers/unverified fetches; rate-limit +
  lockout on repeated failures; sensitive session state cleared on lockout;
  session-only sensitive data; sandboxed embedded content; backup before major
  changes; never publish private data.

## INFRA / DEV

### CR-48 — `CR: Complete Azure signup + provision VM`
- **Priority:** High
- **Description:** Blocked: Azure subscription signup pending; no VM exists; no
  cloud resources provisioned; no money spent. VM auto-config suite rev-1.04
  is built and dry-run tested (triple-gated: AZ_SUBSCRIPTION +
  AZURE_ALLOW_PROVISION=1 + --confirm). Unblocks CR-49 and real ClamAV
  scanning (signatures blocked by sandbox egress proxy here).

### CR-49 — `CR: Identify which UI Robert wants tested in VM`
- **Priority:** Medium
- **Description:** Robert asked to "test the ui in the vm" — no VM is
  provisioned yet (see CR-48). Ask him which UI he wants tested once a VM
  exists. VM UI testing remains blocked until then.

### CR-50 — `CR: Unblock OneDrive personal sign-in`
- **Priority:** Low
- **Description:** OneDrive personal sign-in remains blocked; no upload has
  occurred. Needed for the trunk (OneDrive 2+ TB is the designated mirror/
  encrypted-backup target) and for the big-three key-copy boundary. Robert
  completes the secure sign-in himself.

---

## Creation runbook (for the browser-task-capable agent)

1. Open https://pianomanuel.atlassian.net with the existing Google SSO session.
   Check-only: never submit a login form. If the session expired, STOP and
   report — do not attempt password entry or reset.
2. In project **PMC**, create 49 issues of type **Task**, one per CR above,
   in order CR-01..CR-50 **skipping CR-14** (CR-14 is LINKED to existing
   PMC-67 — do not create it). Summary = the backticked title verbatim
   (starts with `CR:`). Description = the Description text. Priority = as
   listed. Assignee: leave Unassigned. Do not set sprint, fix version, or
   parent links.
3. Do NOT create sub-tasks, do NOT link to existing issues, do NOT edit/move/
   close/delete anything that already exists (PMC-1..PMC-76 and all others
   stay exactly as they are).
4. Verify: JQL `project = PMC AND summary ~ "CR:"` returns exactly 49 new
   issues, all To Do / Unassigned. Report the 49 keys (PMC-78+ expected) with
   one line each, plus confirmation that CR-14 was linked to PMC-67 instead
   of duplicated.
5. No spending, no publication, nothing irreversible beyond the 50 creations.

---
## CREATION VERIFIED — 2026-09-19 ~02:38 UTC (Sep 18, 10:27–10:37 PM EDT)
All 49 intended Task issues created in project PMC at pianomanuel.atlassian.net via Google SSO session. Verified via JQL `project = PMC AND summary ~ "CR:"` returning exactly 49 issues, all type Task, To Do, Unassigned, priorities correct. No existing issue edited/moved/closed/linked/deleted. CR-14 skipped (duplicate of PMC-67).
Keys: PMC-78 (contacts discrepancy 536 vs 2,638), PMC-79 (clarify "Update all contacts"), PMC-80 (URL-field limitation), PMC-81 (contacts auto read/sort/reclaim-space maintenance), PMC-82 (key copies big-three), PMC-83 (Instagram media), PMC-84 (follower tracking), PMC-85 (SoundCloud workflow), PMC-86 (TikTok bio), PMC-87 (autobiography/résumé email), PMC-88 (superstar-letter), PMC-89 (timesheet), PMC-90 (release-book cron), PMC-91 (entity type/state), PMC-92 (attorney), PMC-93 (CPA), PMC-94 (bonus inputs), PMC-95 (owner/CEO), PMC-96 (form-now vs wait), PMC-97 (patent poll vote 1), PMC-98 (disclosure audit), PMC-99 (prior art), PMC-100 (portal critique), PMC-101 (HIPAA attorney review), PMC-102 (HIPAA approvals), PMC-103 (focus-group roster), PMC-104 (consent process), PMC-105 (PHI key ceremony), PMC-106 (BAA chain), PMC-107 (Compliance Officer), PMC-108 (incident drill), PMC-109 (masked dataset), PMC-110 (care-circle contacts), PMC-111 (Medicare directory re-verify), PMC-112 (check-ins roster), PMC-113 (home-safety checklist), PMC-114 (financial-check privacy), PMC-115 (yellow-button chat DB), PMC-116 (responder numbers), PMC-117 (Family Connect auth), PMC-118 (Family Connect roster), PMC-119 (Sentinel video), PMC-120 (speech-to-text), PMC-121 (Amble full-stack), PMC-122 (scalability plan), PMC-123 (security audit), PMC-124 (Azure/VM), PMC-125 (VM UI target), PMC-126 (OneDrive sign-in).

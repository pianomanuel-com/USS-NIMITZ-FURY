# ManuelOps daily AI sync — 2026-09-18 (evening run, Eve)

New since the 07:14 run (incl. its 3:55 PM addendum).

## Contacts
- Facebook import finished: +668 friends in 5 batches, zero failures. iPhone now **~2,638 contacts** (was 1,970). 1,283 already matched by name and were skipped; 7 exact-dupe names removed pre-import. New records are name-only. Quality caveat: some entries are pages/joke names (Pittsburgh English, Pittsburgh Pat, The Pickled Pimp, …) — a cleanup pass may be wanted.
- Fresh end-to-end encrypted backups completed from the settled 2,638-contact set (2,638 contacts / 676 emails / 198 phones): `contacts-post-fbimport-2026-09-18.sql.enc` + `.sqlite3.enc`; integrity + decrypt round-trip verified; Maggie Devlin-Manuel spot-checked present; plaintexts shredded; prior .enc backups preserved.
- Robert uploaded 7 VCF/CSV/HTML files for analysis (read-only, NOT applied): they predate the Sep 15–17 cleanup and contain corruption the baseline doesn't (doubled "Aaron Wharton" card, "Christopher Snyder Snyder" / "Lindsay Elyse Sembrat Sembrat" doubled surnames, backslash-exploded phones). Recommendation given: reject uploads as restore source; delete vs archive decision pending. Candidate-merged VCF (3,406 records) built but NOT applied.
- Outlook/Google replacement groundwork done (read-only diffs in `~/workspace/contacts-replace-2026-09-18/`): iPhone 2,638; connected Outlook 0 (not the account Robert means — he clarified he does NOT work at Omnicell); Google 8. No replacement executed; correct Exchange/Microsoft account still unidentified. Target architecture: Apple single source, Gmail for mail, Exchange via Outlook.
- 10 held ambiguous groups (17 records) still await Robert's delete/keep decision.

## ManuelOps dev / SQA
- Final beta: **GO**, zero failures. social-two-way 15 PASS / 0 FAIL / 5 GAPs; scripts-knowledge 11/11; 40 Monopoly card DBs + control DB + 5 per-platform social DBs integrity ok; rev-1.04 VM dry run clean, no cloud spend. Report: `~/workspace/release-docs/final-beta-test-2026-09-18.md`.
- **Monopoly beta CLOSED** by Robert (1.01): not shipped, no public push/testers, repo private, `PUBLIC_DNS=off`.
- Weekly PMC sprint cron updated: Monday 9:30 AM rollover now runs a pre-build device security audit first (2 known paired devices verified, no rogues; PMC-15 tracks it).
- VM rev 1.04 normalized verified; rev 1.03/1.04 deploy still blocked on Azure subscription signup.
- Eve took over Grok's duties: new cron `manuelops-build-check` MWF 8:00 PM (pianomanuel.com deployment + Drive mirror + SQA exceptions). First run tonight 8:00 PM.
- Grok beta-context publish to `ai/MANUELOPS_AI_CONTEXT.md` failed twice via browser editor (typing landed mid-file); file left pristine at 12:40 PM commit. Robert was given the note to paste manually; unanimity confirmation from Grok not obtained. Meta inclusion requested but no Meta channel exists.

## pianomanuel.com / web apps
- Private fullstack app `private-web-app` build succeeded; pianomanuel@gmail.com sole super admin; he sets his password on first sign-in (login unverified).
- Fresh public static app `public-web-app` built and shared publicly; link delivered. Robert then started a **Tree Dimension World** redesign (Level 1 Earth/classic origin, Level 2 Synchronicities, 3+ progressively specific; green houses, red hotels, starfield, first-person controls, live search over Work Streams deck). Edit accepted, completion unverified.
- Pending private-app edits: legal disclaimer entry screen with required-agreement checkbox; Apple biometrics-only / Google sign-in redesign; unattended randomized security probing with log-to-bug database. None verified complete.
- Work Streams deck: `work-streams.sqlite3`, 16 cards (WS-01–WS-16), integrity ok; design note written.
- Security audit of static app + site + iOS scaffold: 0 Critical, 0 High, 1 Medium, 5 Low. iOS scaffold not shippable until login accepts only validated auth tokens.
- DNS/business/trademark/grant request (exchange/DNS centralization, "599 times grant", bvFTD enterprise) was NOT executed — scope unidentified (registrar/entity/grant program unknown); interpretations unconfirmed by Robert.

## Jira / Atlassian
- PMC-14 (social two-way integration) and PMC-15 (weekly pre-build device security check, Mon 2026-09-21) created. PMC-16 epic "Hotel / Floors / New Levels" also exists (visible on dashboard activity stream).
- Open-issue inventory staged at `~/workspace/release-docs/jira_open_issues.json`; 13 open PMC issues at survey time, all To Do/Unassigned (surveyed live, then PMC-15/16 added).
- Jira↔GitHub integration panel still unverified.

## Subscriptions
- Confluence Premium trial ends Oct 13, 2026 — payment decision still pending.
- Robert stated he has a 30-day trial; product (Microsoft 365 vs Azure vs other) unidentified. No Microsoft session in the managed browser; Microsoft/live.com login still missing.

## Devices / iCloud / photos
- reMarkable 2 claimed and verified: serial RM110-044-38670, registered 2026-09-13, battery 96%, 1/5 devices.
- iPhone now authoritative for contacts (2,638 sync fresh); iPad offline, stale 1,914.
- CRITICAL: iCloud Photos was disabled with ~13 days before Apple deletes the iCloud copy (188,960 photos / 19,569 videos). Robert re-enabled "Sync this iPhone" at ~17:22; phone reports Restoring…, originals downloading. Advised Optimize iPhone Storage (~189K photos as originals will exceed ~253 GB free). iCloud Photos declared the main control; other stores mirror into it.
- Photo control DBs + tag engine built (empty catalog — 0 photo rows imported). iCloud recovery page shows 24 Contacts/Calendars archives; no Photos section visible there.
- Chrome bookmark import blocked: needs Robert to turn on Chrome Sync in the VM browser.

## Gmail
- All 258 filters deleted via browser UI (zero remain) — AI sync emails now land in Inbox, not Trash.
- Unsubscribe sweep: 223 senders processed, 127 accepted, 51 unsupported, 7 rejected, 18 retried (8 more accepted). Then "delete stubborn": 462 messages trashed from the 68 failed-unsubscribe senders (recoverable, 30 days).
- Combined resume emailed to Robert (subject "Your combined resume").
- Security event: Robert pasted a large Safari credential export into chat; nothing stored or used; rotation/import pending his clarification.

## Preferences set today
- AI sync now **3x daily** (morning ~7:14, midday ~1:14, evening ~7:14 EDT).
- TTS = NSFW allowed; hard boundary: no minors. Public-facing bios/posts: clean, professional, plain text, no NSFW, no emoji.
- Instagram bio updated to: "Joseph Robert Manuel, IV, pianist performing as Piano Manuel. Classical and film music. soundcloud.com/pianomanuel | linkedin.com/in/pianomanuel".
- Facebook designated primary social network; follow/friend-request target cap lifted to "All" — but no connector supports follows/friend requests; 12 IG + 13 Threads follow-back targets queued.
- Build-review calendar series created: MWF 9:00–9:30 AM "Build review — owner view" starting 2026-09-21.

## Blockers / questions needing Robert
1. Azure subscription signup (card verification) — VM deploy.
2. SQA subsection pick (V&V / QTP / ALM).
3. Which Microsoft account holds his trial; sign into Microsoft in the managed browser.
4. Family list for follow_targets (Maggie label unconfirmed).
5. Which Exchange account is his (Outlook connector points at an empty account).
6. Delete vs archive the 7 uploaded contact files; delete/keep on 10 held contact groups; junk FB page-name cleanup.
7. "Link autobiography" — to what?
8. "grokmockcal" calendar — which one?
9. Chrome Sync in VM browser for bookmark import.
10. Safari credential-export paste — rotate or import?
11. Paste the beta-status block into the GitHub shared file (browser append unreliable) or approve another method.

## Next planned steps
- Tonight 8:00 PM: first `manuelops-build-check` run (pianomanuel.com + Drive mirror + SQA).
- Mon 2026-09-21 9:00 AM build review, 9:30 AM pre-build device audit + weekly PMC sprint rollover, 10:00 AM standup briefing.
- Complete Tree Dimension + private-app disclaimer/auth/security edits and verify.
- Restore/verify iCloud Photos sync state; switch iPhone to Optimize Storage.
- Publish beta-status block to the GitHub AI context file (via Robert's manual paste or another working method) so Grok gets confirmation.

---
Delivery: GitHub CLI unauthenticated and browser appends failed twice; brief saved here instead — repo update to ai/MANUELOPS_AI_CONTEXT.md is pending GitHub access.

# Gap Analysis — 2026-09-29

**Ordered by:** the Captain, ~10:17 PM EDT ("add all that I am missing")
**Audited against:** the requirements DB (16 requirements, read-only), the My Life mission,
the patient-beta direction, `~/workspace/strategy/platform-strategy-2026-09-29.md`,
and the Priority-1 order of 2026-09-29.

**Status: STAGED FOR CAPTAIN'S REVIEW.** Nothing below has been written into the live
requirements database. Each gap is a ready-to-file user story with Given/When/Then
scenarios. The Captain taps which ones to file.

**Legend:** [EVE] = Eve can build it. [TAP] = needs the Captain's own tap/action.

---

## GAP-01 — Jira MCP plugin wiring [TAP]
**As a** Captain **I want** Jira connected through an official MCP plugin **so that**
Jira work flows through granted connector permissions instead of browser workarounds.

### Scenario 1: Token supplied
- **Given** the Captain has created an Atlassian API token at id.atlassian.com
- **When** Eve configures the MCP server with that token
- **Then** Jira issues are readable and writable through the connector's granted scopes

### Scenario 2: No token yet
- **Given** no API token has been supplied
- **When** Eve is asked to do Jira work
- **Then** she continues through the existing signed-in browser session and does not improvise credentials

### Scenario 3: Scope check
- **Given** the MCP connection is live
- **When** a requested action falls outside the granted scopes
- **Then** Eve stops that step and reports it instead of exceeding authorization

---

## GAP-02 — UPMC portal connection [TAP]
**As a** patient **I want** my UPMC portal connected read-only **so that** my own health
data can walk with me in the beta.

### Scenario 1: Captain's sign-in
- **Given** the Captain completes the MyChart OAuth consent himself
- **When** the connection is verified read-only
- **Then** UPMC data becomes available to the patient UI with no write path

### Scenario 2: Consent declined
- **Given** the Captain does not complete the sign-in
- **When** the beta needs health data
- **Then** it falls back to Apple HealthKit data already synced, and UPMC stays unconnected

---

## GAP-03 — GitHub OAuth re-authorization [TAP]
**As a** Captain **I want** GitHub reconnected **so that** the Jira/GitHub/Confluence
tandem runs on live data again.

### Scenario 1: Re-authorize
- **Given** the Captain re-authorizes GitHub OAuth himself
- **When** the connector health check runs
- **Then** GitHub shows connected and repo reads resume

### Scenario 2: Still disconnected
- **Given** GitHub remains not_connected
- **When** the tandem sync runs
- **Then** it reports GitHub as skipped-by-owner rather than failing silently

---

## GAP-04 — OneDrive access verification [EVE+TAP]
**As a** Captain **I want** OneDrive access actually verified **so that** the "Done" state
in Jira (PMC-126) matches reality.

### Scenario 1: Access confirmed
- **Given** the Captain completes OneDrive sign-in
- **When** Eve runs a read-only inventory
- **Then** OneDrive shows verified with a dated inventory file, or the Jira issue is corrected

### Scenario 2: Access still blocked
- **Given** OneDrive cannot be reached from here
- **When** the verification runs
- **Then** the gap stays open and visible instead of marked Done

---

## GAP-05 — TRANSFER drive permission grant [TAP]
**As a** Captain **I want** the TRANSFER volume writable **so that** unattended builds
can use their handoff drop zone.

### Scenario 1: Permission granted
- **Given** the Captain grants Files and Folders (or Full Disk Access) to the Muse Mac app
- **When** Eve retries the folder creation
- **Then** `/Volumes/TRANSFER/_REPORTS/build-drop` (or equivalent) is created and routing is complete

### Scenario 2: Permission withheld
- **Given** macOS still withholds access
- **When** a build needs the drop zone
- **Then** it stages to 1TB Fast instead and notes TRANSFER as pending

---

## GAP-06 — iCloud Phase 2 databases and mirror [EVE]
**As a** Captain **I want** iCloud Notes, Reminders, Photos, iMessage, and Drive captured
as local databases with a mirror **so that** Phase 1's contacts work is completed.

### Scenario 1: Phase 2 build
- **Given** the Captain taps approval
- **When** Eve builds the five databases read-only
- **Then** each passes integrity check and a dated mirror is stored

### Scenario 2: Family calendar guard
- **Given** Phase 2 touches calendar-adjacent data
- **When** any write is proposed
- **Then** the iCloud Family Calendar is never modified — read-only, always

---

## GAP-07 — Contact-count daily watch automation [EVE]
**As a** Captain **I want** the accepted daily contact-count watch actually automated
**so that** drift is caught without anyone remembering to look.

### Scenario 1: Counts unchanged
- **Given** the watch runs and totals match the 2,638 / 676 / 198 baseline
- **When** the check completes
- **Then** it stays silent and logs the reading

### Scenario 2: Counts changed
- **Given** the totals differ from baseline
- **When** the check completes
- **Then** the Captain gets one plain report naming what changed — nothing is altered

### Scenario 3: Read-only guarantee
- **Given** the watch runs
- **When** it finishes
- **Then** zero contacts were created, merged, deleted, or restored

---

## GAP-08 — Tad Gorske follow-up check [EVE]
**As a** Captain **I want** the accepted Tad Gorske follow-up check run **so that**
no loose ends remain from the September 17 cognitive test.

### Scenario 1: Check runs
- **Given** the Captain's earlier acceptance stands
- **When** Eve runs the follow-up
- **Then** a short report lists what was checked and anything still open

### Scenario 2: Nothing open
- **Given** the check finds no loose ends
- **When** it completes
- **Then** the item is closed with a dated note, not left dangling

---

## GAP-09 — Balanced projected timelines document [EVE]
**As a** Captain **I want** one timelines document with balanced projections **so that**
the "fix duplicates and balance projected timelines" order has a visible artifact.

### Scenario 1: Timelines published
- **Given** all active epics and their targets are known
- **When** Eve builds the timelines sheet
- **Then** no two Highest-priority efforts stack on the same date without the Captain's tap

### Scenario 2: Duplicate detection
- **Given** two efforts target the same outcome
- **When** the timelines review runs
- **Then** the duplicate is flagged for the Captain's merge/keep decision — never auto-merged

---

## GAP-10 — Original logo files [TAP]
**As a** Captain **I want** my original logos in the workspace **so that** the investor
package and decks use the real brand marks.

### Scenario 1: Logos supplied
- **Given** the Captain points Eve at the original logo files (or drops them in)
- **When** they arrive
- **Then** Eve swaps them into the investor package title slide and records their source

### Scenario 2: Logos not found
- **Given** no originals are supplied
- **When** investor materials are built
- **Then** clean typographic wordmarks are used and no fake logo art is presented as his

## GAP-11 — Confluence Premium decision reminder [EVE]
**As a** Captain **I want** a reminder before October 13, 2026 **so that** the Confluence
Premium keep/cancel decision is made on live billing facts, not by surprise.

### Scenario 1: Reminder fires
- **Given** the date is a few days before October 13, 2026
- **When** the reminder runs
- **Then** the Captain gets the live billing state and a keep/cancel prompt

### Scenario 2: Decision made
- **Given** the Captain decides
- **When** the decision is recorded
- **Then** the reminder is retired with a dated note

---

## GAP-12 — Zephyr keep/cancel decision reminder [EVE]
**As a** Captain **I want** a reminder around October 29, 2026 **so that** the Zephyr
trial keep/cancel decision lands on time.

### Scenario 1: Reminder fires
- **Given** the date is a few days before October 29, 2026
- **When** the reminder runs
- **Then** the Captain gets the trial state and a keep/cancel prompt

### Scenario 2: Quota guard
- **Given** any Zephyr usage is proposed before then
- **When** it is evaluated
- **Then** it stays under the free/trial tier per the Captain's quota rule

---

## GAP-13 — Heinz Chapel ticket watch [EVE]
**As a** Captain **I want** the ticket watch automated per the standing rule **so that**
no on-sale is missed and nothing is ever bought automatically.

### Scenario 1: Watch runs
- **Given** the date is within the watch window (a few days before Oct 5, 2026 at noon, through Dec 6, 2026)
- **When** the daily check runs (at most once daily)
- **Then** availability changes are reported plainly

### Scenario 2: Purchase guard
- **Given** tickets are available
- **When** the check completes
- **Then** nothing is purchased — the Captain buys with his own tap

### Scenario 3: Window ends
- **Given** December 6, 2026 has passed
- **When** the schedule is evaluated
- **Then** the watch retires itself with a dated note

---

## GAP-14 — Anna Lapwood Cleveland trip plan [EVE]
**As a** Captain **I want** the accepted February 9, 2027 Cleveland trip plan written down
**so that** the recital plan is a document, not just an acceptance.

### Scenario 1: Plan drafted
- **Given** the recital details (Feb 9, 2027, 7:30 PM, Mandel Concert Hall)
- **When** Eve drafts the plan
- **Then** it covers ticket, hotel, and parking as options — none booked, nothing sent

### Scenario 2: No authorization creep
- **Given** the plan exists
- **When** it is reviewed
- **Then** no ticket, hotel, parking, calendar event, letter, or publication happens without a fresh tap

---

## GAP-15 — Security backup bundle run [TAP]
**As a** Captain **I want** the security backup bundle created on my Mac **so that**
the office backup exists with a passphrase Eve never sees.

### Scenario 1: Captain runs it
- **Given** the Captain runs `bash make-backup-mac.sh --encrypt` locally with a new passphrase
- **When** it completes
- **Then** the encrypted bundle exists and Eve holds no copy of the passphrase

### Scenario 2: Not run yet
- **Given** the bundle has not been run
- **When** the gap is reviewed
- **Then** it stays open — Eve does not generate the passphrase herself

---

## GAP-16 — init-sequence-db.sh run [TAP]
**As a** Captain **I want** the sequence database initialized **so that** the sequence
workflows have their store.

### Scenario 1: Captain runs it
- **Given** the Captain runs `init-sequence-db.sh`
- **When** it completes
- **Then** the sequence DB exists and passes integrity check

---

## GAP-17 — fix-fe0f-4426.py run and mail.sql hash verify [EVE+TAP]
**As a** Captain **I want** the mail fix script run and the final hash verified **so that**
the mail pipeline is clean and provable.

### Scenario 1: Script runs
- **Given** the Captain taps approval to run `fix-fe0f-4426.py`
- **When** it completes
- **Then** the final `mail.sql` hash is recorded and verified

### Scenario 2: Hash mismatch
- **Given** the recorded hash does not match
- **When** verification runs
- **Then** the mismatch is reported and nothing is marked complete

---

## GAP-18 — Browser bookmarks manual export [TAP]
**As a** Captain **I want** my browser bookmarks exported **so that** the bookmark
import has real source material.

### Scenario 1: Exports supplied
- **Given** the Captain exports bookmarks HTML from each browser (Safari, Chrome, Edge)
- **When** the files are uploaded to the workspace
- **Then** Eve imports them into the bookmarks store

### Scenario 2: No exports yet
- **Given** no exports exist
- **When** the import is attempted
- **Then** Eve does not scrape the walled-off browser stores — she waits for the exports

---

## GAP-09b — reMarkable tablet Wi-Fi sync [TAP]
**As a** Captain **I want** the reMarkable tablet's Wi-Fi sync completed **so that**
the wipe's last inch is closed.

### Scenario 1: Sync done
- **Given** the Captain runs the Wi-Fi sync on the tablet
- **When** it completes
- **Then** the wipe is fully closed with a dated note

---

## GAP-20 — Rodgon art-set photo upload [TAP]
**As a** Captain **I want** the Rodgon Smart Folder photos uploaded from my iPad
**so that** art-set deduplication can proceed.

### Scenario 1: Photos uploaded
- **Given** the Captain uploads the photos from the iPad
- **When** they land in the workspace
- **Then** Eve runs deduplication against the uploaded set

### Scenario 2: Not uploaded
- **Given** the photos are not uploaded
- **When** deduplication is considered
- **Then** it waits — no partial dedup against an incomplete set

---

## Summary counts
- **20 gaps** filed as ready-to-file user stories.
- **[EVE] buildable now:** GAP-06, GAP-07, GAP-08, GAP-09, GAP-11, GAP-12, GAP-13, GAP-14 (8)
- **[TAP] needs the Captain:** GAP-01, GAP-02, GAP-03, GAP-05, GAP-10, GAP-15, GAP-16, GAP-18, GAP-09b, GAP-20 (10)
- **[EVE+TAP] mixed:** GAP-04, GAP-17 (2)

**Not listed as gaps** (already in progress by sibling agents — not duplicated here):
P1 encrypted package, help-at-a-click page, sync checks, dynamic calendar proposal,
Jira sprint/epics/stories/test cases, Confluence page, demo video walkthrough,
investor package, private books build, dynamic protected resume.

**Awaiting the Captain's tap** (exist, not missing): doctor sponsor letter send,
Maggie SDLC package send, zero-byte `*.db` deletion, photos DB orphan repair.

---

## Battle-stations closure log — 2026-09-30 (Eve, read-only verification where applicable)

All 8 Eve-buildable gaps were closed by dedicated crews and verified before filing.
Filed into `~/workspace/game-data/requirements/requirements.sqlite3` (now 24 requirements, 48 scenarios, integrity ok, mode 600).

| Gap | Closed by | Evidence |
|---|---|---|
| GAP-06 iCloud Phase 2 databases + mirror | mirror crew | `~/workspace/game-data/icloud-phase2/` — 5 DBs (176 notes / 480 reminders / 45 photos metadata / 1,828 iMessage msgs / 2,339 Drive entries), all 600, integrity ok; Family Calendar untouched |
| GAP-07 contact-count daily watch | watch crew | cron `contact-count-watch`, daily ~7:14 AM EDT, owner `goal:my-life`; baseline 2,638 / 676 / 198 |
| GAP-08 Tad Gorske follow-up | docs crew | `~/workspace/your_files/tad-gorske-followup/Tad-Gorske-Followup-2026-09-29.md` — Gmail Sep 17–29 searched, nothing pending via email; MyUPMC portal branch needs his own sign-in (open) |
| GAP-09 balanced projected timelines | docs crew | `~/workspace/your_files/balanced-timelines/Balanced-Projected-Timelines-2026-09-29.md` — no same-day stacking of Highest efforts |
| GAP-11 Confluence Premium decision reminder | watch crew | cron `confluence-premium-decision`, runonce Sat 2026-10-10 ~9:14 AM EDT, owner `goal:my-life` |
| GAP-12 Zephyr keep/cancel reminder | watch crew | cron `zephyr-trial-decision`, runonce Mon 2026-10-26 ~9:14 AM EDT, owner `goal:my-life` |
| GAP-13 Heinz Chapel ticket watch | watch crew | cron `heinz-chapel-ticket-watch`, daily ~11:14 AM EDT from Oct 2, self-retiring after Dec 6, 2026; never purchases |
| GAP-14 Anna Lapwood Cleveland trip plan | docs crew | `~/workspace/your_files/anna-lapwood-trip/Anna-Lapwood-Cleveland-Trip-Plan.md` — Feb 9, 2027, 7:30 PM, Mandel Concert Hall; nothing booked or sent |

Remaining staged (10 tap-required, 2 mixed) are unchanged and untouched.

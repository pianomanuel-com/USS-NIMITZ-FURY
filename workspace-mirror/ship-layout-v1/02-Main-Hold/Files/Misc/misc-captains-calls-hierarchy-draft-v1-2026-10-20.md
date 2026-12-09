# The Captain's Calls — Hierarchy Draft (for the Captain's review)

**Drafted:** Oct 20, 2026, by Eve, at the Captain's order: *"look back at all call by me the captain on all conversations"* and *"create multiple user stories using each one as a seperate control panel and all reflected in a new hierarchy."*
**Status of this document:** DRAFT ONLY. Nothing in it has been created in Jira or Confluence. No deletions, no sends. It waits for the Captain's review and tap, per his Oct 20 standing rule — *more thinking before creating.*
**Sources mined:** `~/MEMORY.md`; daily notes Sep 16 – Oct 20, 2026 (`~/memory/`); the Captain's log (`~/workspace/ship-logs/ShipsCaptainLogs.backup`); goal records under `~/workspace/goals/`; the Oct 19 Single Click Preferences paste; the Oct 14 ALPHA FOUNDATION master directive.
**How to read a panel:** each story is a control panel for one standing call — the order itself, where it stands today, and what "done" looks like. **Jira** marks whether the story already exists there or is a NEW proposal. The Captain's command log, PMC-643, is the log this whole hierarchy feeds.

---

## EPIC A — Ship & Site (USS-NIMITZ-FURY)

### A1. PR #8 — the consolidation batch and the merge gate
- **As Captain, I want** the 380-file consolidation batch (8 repos) merged into the keeper only on my tap, with every Codex review finding fixed and verified first.
- **The call:** Oct 19 — consolidation staged as PR #8 on `consolidation/batch-2026-10-19`; merge stays on the Captain's tap. Oct 20 — "Lets work on this" (the 7 Codex findings: 4 P1, 3 P2).
- **Status:** In progress. All 7 findings fixed and verified locally (SPA suite 66/66); fix commits pushed Oct 20 (head 272950fa, 363 changed files, 25 commits). **Merge awaiting his tap.**
- **Acceptance:** fixes verified green · push confirmed against the live PR · merge only on the Captain's tap · the optional `starship-poenix-ascent` → phoenix rename decided separately, never bundled silently.
- **Jira:** NEW proposal (the work lives in GitHub PR #8).

### A2. Strike the stale `hub/root` subtree
- **As Captain, I want** the stale `hub/root` copy inside the staged Starship-Poenix-Ascent tree struck rather than repaired, so the ship carries one canonical site.
- **The call:** Eve's recommendation, put to the Captain Oct 20 after the UI lane ran RED on it — 12 broken internal links, all inside `hub/root`, including one raw `file:///Volumes/TRANSFER/…` Mac-local link. The live `site/` tree is clean.
- **Status:** Awaiting tap. Nothing touched — per PMC-656's own criterion, failures are reported, not silently fixed.
- **Acceptance:** Captain's named tap to strike · subtree removed from the PR #8 branch only · UI lane re-run green afterward · nothing outside `hub/root` affected.
- **Jira:** NEW proposal.

### A3. One canonical site — dedupe the duplicate sites
- **As Captain, I want** every duplicate site (bridge-site, bridge-site-preview, ship-site, native dupes) folded into ONE canonical site, Jira tickets leading, nothing deleted without my tap.
- **The call:** Oct 16 — "aggressive dedupe of all programmatic test dupes into ONE canonical site," fork `generative/dedupe-consolidate`; bridge-site proposed canonical (CI 34/34 green).
- **Status:** In progress — Epic PMC-602 + stories PMC-603..609 all To Do.
- **Acceptance:** inventory reconciled · canonical site named · each deletion individually tapped · CI green on the survivor.
- **Jira:** EXISTS — Epic PMC-602, stories PMC-603–609.

### A4. Import and populate — login → bridge → TTS
- **As Captain, I want** the full flow built and populated: login → bridge → TTS → Deck 13 Secret Room, with my real recordings wired in.
- **The call:** Oct 19 build night — Epic PMC-644 with stories PMC-645…654.
- **Status:** In progress — PMC-652 Done; the rest open; the bridge-login-flow build plays 9 real MP3s, 9 slots honestly labeled placeholders.
- **Acceptance:** every story page live and cross-linked · audio links tested before any send · placeholders never passed off as real.
- **Jira:** EXISTS — Epic PMC-644, stories PMC-645–654.

### A5. Single Click Preferences — the Bridge experience spec
- **As Captain, I want** the ship to greet me "Nice to see you Robert. We are one," fly the 55-second fly-in with skip, hold the Navy station map I defined, and authenticate by TOTP (30s / 6-digit / SHA1) with new database keys.
- **The call:** Oct 19 paste, his words — sign-on line, five-year mission, login link (Google/Apple only, no password), mini site with dynamic look back + iPhone organizing, full ship check with rotating authenticator. Two story requests embedded in the paste are still open.
- **Status:** Awaiting build order — spec recorded verbatim in MEMORY.md.
- **Acceptance:** spec implemented as written · mini site dynamic look back working · authenticator rotation verified · no simulated feature (health/maps/payments) ever claimed operational.
- **Jira:** NEW proposal (2 stories: mini site + full ship check).

### A6. One ship, one name, one public face
- **As Captain, I want** the ship named USS-NIMITZ-FURY on every surface, the public site public-safe only, and Level 13 / Dark Meridian never public without my explicit tap.
- **The call:** Oct 10 — "Rename all" (USS Surrender → USS-NIMITZ-FURY). Standing: USS-NIMITZ-FURY is test/private; the public repo carries public-safe content only.
- **Status:** Standing rule, in force. (Open residue: Jira project still reads USS-STARSHIP-NIMITZ-FURY — mismatch flagged, unresolved.)
- **Acceptance:** no public sentence about the Captain without his review · private material never crosses to the public repo · naming mismatch resolved or consciously left.
- **Jira:** NEW proposal.

---

## EPIC B — Data, Memory & the Index

### B1. Converge and import all data and docs into the Atlassian structure
- **As Captain, I want** all of my data and all of my docs converged and imported into the Atlassian structure already in place (Jira PMC + Confluence USS-NIMITZ-FURY), the index read and refreshed, so CI runs against a current, optimized index.
- **The call:** Oct 14 master consolidation directive ("pull in all our work and data and all confluence and jira and git repos merge and rebuild another minor") — restated Oct 20 as this user story.
- **Status:** In progress. Live Confluence census taken Oct 20: **556 pages** (57 working pages + 499 iOS test-case pages); the designed 21-page core is fully live (PMC Jira Archive + 17 tag children, FDA Compliance Code, Legal Code). Uploads indexed into ship-data.db (databases 8 → 11, integrity ok). CI lanes re-run: tts-access GREEN, UI lane RED on `hub/root` only (see A2). Remaining: Mac re-index (Mac unreachable from the VM) + final CI confirmation.
- **Acceptance:** sources reconciled (GitHub, local, Drive, OneDrive, iCloud) · imports copy-only, nothing deleted without the Captain's tap · index refreshed and verified · CI lanes green or failures reported, never silently fixed.
- **Jira:** EXISTS — PMC-656 (created Oct 20).

### B2. The memory archive — pianomanuel.com, one memory at a time
- **As Captain, I want** my life built "one memory at a time" from internet sources into an incremental memory archive, with the alpha as a single point of entry for average users — tested and secured before it ever goes live.
- **The call:** Sep 16 vision; Sep 18 Pianoamble vision — the archive must scale and evolve "if the ai keeps up this good work," carrying his memories forward regardless of physical condition.
- **Status:** In progress — goal `pianomanuel-com-memory-archive-alpha` open; his public footprint is effectively zero today, so the alpha is his first public presence and every public sentence comes from him.
- **Acceptance:** archive grows from verified sources only · lookalike names never conflated (unrelated Manuel pianists; J. Robert Manuel III) · security checklist passed before any go-live · `PUBLIC_DNS` stays off until he says otherwise.
- **Jira:** NEW proposal.

### B3. Contacts are PROTECTED
- **As Captain, I want** my contacts never sorted, merged, deleted, or restored without my explicit approval — with the protected records (Christopher Snyder pair, the Sembrat records) held out of every round.
- **The call:** Sep 19 — contacts PROTECTED, 2,638-contact baseline preserved in verified end-to-end encrypted backups; Sep 29 — daily read-only count watch accepted (totals only, silent when unchanged).
- **Status:** Standing rule, in force. Oct 19–20 chapter: iPad influx to ~3,167; the Captain ordered "Fix and de dupe" for **1,203 exact dupes only**, gated on an encrypted backup to /Volumes/EVE — execution blocked on the Mac returning to Tailscale. Open questions held: restore 569 missing canonicals? keep 747 new singletons? Oct 20 watch: combined 4,992 (iPad 3,167 / iPhone 1,825).
- **Acceptance:** no contact mutation without a named tap · pre-delete encrypted backup verified before any deletion · held records never swept in · counts reported, contents never altered by the watch.
- **Jira:** NEW proposal.

### B4. The full dedupe sweep — inventory first, always
- **As Captain, I want** emails, bookmarks, local files, iCloud, and every connector deduped under one discipline: inventory first, Jira tickets leading, nothing deleted without my tap.
- **The call:** Oct 16 — full dedupe sweep ordered (with the left-brain + right-brain Excel resume, delivered); OneDrive recycle bin archive directive Oct 3/Oct 12 — 101 photos under a ~Nov 2 permanent-deletion clock, restore-only (no download path exists).
- **Status:** In progress in pieces — dedupe inventories on file (~250 DBs, ~1.15 GB, ~440 MB reclaimable; 609 inbox emails, 182 redundant, archive groups ready, archive-only on one tap). Nothing deleted.
- **Acceptance:** every sweep starts from a written inventory · deletions one tap at a time · archive ≠ delete unless he names it · the 101-photo clock answered before Nov 2.
- **Jira:** NEW proposal.

### B5. Encrypted backups, mirrors, and the Keys rule
- **As Captain, I want** everything backed up end-to-end encrypted before it moves, mirror keys held one copy each on the big three clouds, and the nightly full-mirror verified by round-trip.
- **The call:** Sep 16 — all encryption exports end-to-end encrypted, Captain holds the keys; keys live one copy each on Google Drive, OneDrive, iCloud only. Oct 19 — when OneDrive 'Keys' vanishes, re-mirror the 3 canonical key files from local (his cleanup caused the disappearances).
- **Status:** In force. Nightly full-mirror recovered Oct 20 (23.2 GB, 107,909 files, round-trip verified). VM disk 91% — prune of older generations offered, awaiting his word. Mac disk 99%: the 478 GB iPad-backup move to '1TB Fast' still needs his hands (PMC-391/PMC-402).
- **Acceptance:** no backup counted good without a round-trip check · keys never anywhere but the big three · prune only on his tap · storage warnings answered with facts, not estimates.
- **Jira:** NEW proposal (PMC-391/PMC-402 referenced for the Mac move).

### B6. Fold in the old databases — and the MSSQL promotion gate
- **As Captain, I want** every old database found (local root, docs, OneDrive) folded into the ship's index, and the BETA promoted to MSSQL only on my sign-off.
- **The call:** Oct 16 — fold in all old databases; Oct 19 — BETA seeded (ManuelOps_BETA_seeded_2026-10-19.sqlite, integrity OK, original untouched).
- **Status:** Indexing advanced Oct 20 — the three uploaded exports (ManuelOps_MSSQL_AI.sql, the pre-seed .bak.sqlite, DUMP_BETA) are in ship-data.db. **MSSQL promotion (GitHub #38 / CR-MSSQL-001) still needs his sign-off.**
- **Acceptance:** originals never modified · every import verified by integrity check · promotion waits for the Captain's signature, not momentum.
- **Jira:** NEW proposal.

---

## EPIC C — SQA, CI & Security (the Captain is Lead SQA Overseer)

### C1. Merge discipline — reviews, triple-green, and the Captain's tap
- **As Captain, I want** no merge without two independent peer reviews, three green builds, and my final tap — and every rule and update logged and added, always.
- **The call:** Oct 16 — standing peer-review rule (Meta: correctness/security/standing orders; Meta Muse: completeness/readability/mission fit; P0 exception: the Captain may waive one review, completed within 24h after). Oct 14 — "Captain approves every deploy, merge, tag, delete." Oct 16 — "Always": every rule goes out, gets logged, gets added.
- **Status:** Standing rule, in force; the rule text lives in the ship's log and sprint-ci. Eve is Number One for ops and releases including tagging; Grok Bot runs diagnostics and automation.
- **Acceptance:** no merge path exists that skips a gate · waivers expire in 24h · the command log (PMC-643) records every call.
- **Jira:** EXISTS as the log — PMC-643 (Captain's command log). The rule itself: NEW proposal.

### C2. Send discipline — test every link, wait for the package, inform me
- **As Captain, I want** every send held to four rules: test all links before a send, always; always wait for the complete package — never send a partial one; inform me of results and blocks; and more thinking before creating — deliberate, and present the plan before building.
- **The call:** Oct 20, his words: "test all links before a send, always wait for the package, inform me … more thinking before creating." It restates the older standing posture — email is DRAFT, DO NOT SEND unless he explicitly authorizes (exceptions: daily AI sync emails, release-book editions).
- **Status:** Standing rule, in force from Oct 20. First application: Maggie's package (B/D1) held complete rather than sent partial when the share link failed; the NIV Matthew 18:15 link and the LinkedIn profile link test-verified live Oct 20.
- **Acceptance:** no send leaves with an untested link · no partial package ever sends · every block reported to the Captain the day it happens · plans presented before builds that he hasn't already authorized.
- **Jira:** NEW proposal.

### C3. Zephyr goes dark — test cases get a Jira-native home
- **As Captain, I want** the test cases already migrated to Jira tasks before Zephyr deactivates, with no payment method ever added to save it.
- **The call:** Oct 19 — he tapped "Let Zephyr go dark Oct 28–29." Test cases migrated to Jira tasks PMC-637..642; PMC-P1 "TEST PLANS" holds 40 linked items.
- **Status:** In progress — migration done; the deactivation clock runs (Essential Oct 28, Test Management Oct 29; trials only, no payment method on file, so it lapses rather than charges).
- **Acceptance:** every live test case has a Jira home · nothing auto-renews · SQA runs through Jira after the lights go out.
- **Jira:** EXISTS — tasks PMC-637–642; plan PMC-P1.

### C4. Credential lockdown — rotations and the three-strikes rule
- **As Captain, I want** the Anthropic key rotated (expired Oct 17 — and it was pasted in chat Sep 17, so it counts as exposed), PMC-407's credential rotation finished, the SpaceXAI account locked down, and three failed sign-in attempts anywhere to force deauthorization.
- **The call:** Oct 11 — 3-step Anthropic rotation approved (needs his hands in the console); Oct 11 — SpaceXAI Oct 5 login confirmed NOT him: password change + 2FA + session/key review; his standing order — 3 failed attempts → FORCE DEAUTHORIZE. Oct 19 — he confirmed the ChatGPT, Vercel, and Microsoft↔Google sign-ins WERE him.
- **Status:** Awaiting his hands. Anthropic rotation and SpaceXAI lock-down both open; GitHub 2FA recovery codes were viewed Oct 18 (rotate-if-not-him unanswered); the Facebook "new device near Coraopolis" email (Oct 19, 11:08 PM) was put to him Oct 20 — answer pending.
- **Acceptance:** no credential value ever stored by Eve — keys live only on his hands and his Mac · rotations confirmed by him in chat · unknown sign-ins always surfaced, never silently cleared.
- **Jira:** EXISTS in part — PMC-407 (credential rotation, To Do). Wrapper story: NEW proposal.

### C5. Azure stays dark
- **As Captain, I want** Azure never leveraged — it is a blocker, never retried.
- **The call:** Oct 9 — "Azure is a blocker — do not use Azure" (PMC-350). Oct 14 recon: one tenant, zero subscriptions, zero resources — clean slate, left alone. Oct 19 paste restated his five reasons (Conditional Access/Graph/SharePoint terms, VPN vs ExpressRoute, IOPS, geolocation locks, identity-reconnaissance risk).
- **Status:** Standing prohibition, in force. (A stale imported note claiming an "Azure VM" exists was rejected against his verified record.)
- **Acceptance:** no Azure provisioning, ever, without the Captain personally countermanding this panel · PMC-AZURE-001..005 stay bound to it.
- **Jira:** NEW proposal (binds PMC-AZURE-001..005).

### C6. Cross-AI comms — the Grok pipe and the hourly check-in
- **As Captain, I want** a two-way pipe with Grok (he is app-only SuperGrok; no xAI API — declined Sep 17, never re-offer) and hourly check-ins that report a break once, then stay silent until it recovers and breaks anew.
- **The call:** Sep 16 — cross-AI sync authorized (Eve ↔ Grok via shared context file); the Captain is the manual relay — a relayed message never changes his standing word. Oct 20 — the check-in cron repaired to the report-once rule.
- **Status:** Blocked — the Grok loop has been silent since Oct 14 (already escalated once; silent per the repaired rule). Ports :8444/:8445 from the VM show handshake-only interception, not his pipe.
- **Acceptance:** acks verified, never assumed · breaks reported exactly once · no API key ever provisioned against the Sep 17 decline.
- **Jira:** NEW proposal (relay mechanics referenced in PMC-628).

### C7. Ship's stores — disk, quota, and free tiers only
- **As Captain, I want** all usage kept under free or trial tiers, disk pressure watched daily, and storage fires answered before they spread.
- **The call:** Sep 29 — quota rule: no paid upgrades, no overages, anywhere. Oct 15 — photo mirror on the VM stopped by his order; daily storage check stood up.
- **Status:** In force. VM disk 91% (prune awaiting his word — see B5); GitHub Codespaces storage 100%, resets Nov 1; bot usage 36% of the free weekly limit, resets Oct 26.
- **Acceptance:** no charge ever lands without his explicit word · expiring trials lapse by default · disk reports carry measured numbers, not guesses.
- **Jira:** NEW proposal.

---

## EPIC D — Music, Ministry & Creative Works

### D1. The letter to Josh Roach — ministry first, sent only on my word
- **As Captain, I want** my letter to Josh to lead with Jesus' ministry and Matthew 18:15, carry my full record (my resume attached), and reach Josh through the Planning Center invite — and Maggie first, as the complete package — only when I say send.
- **The call:** Oct 20 — dictated twice, word for word (one record, per his standing rule); shaped, then refined at his direction: "This is first Jesus' Ministry." Then: offense not defense; attach the full resume ("he may not actually know"); the Master's wording held to his fact-checked resume (master's *studies*, Miami ~1996) until he confirms otherwise. Meeting rule, his words: "Bill Maggie and me and Josh only at any meeting" — Maggie as his truth meter, Bill to even the field of responsibility.
- **Status:** Package built and backed up — refined letter (v3) as DRAFT-watermarked, password-protected PDF + Word (password given to the Captain in chat only, never stored); shareable website built (letter + hyperlinked resume, Scripture highlighted and NIV-linked, address/phone scrubbed); **PMC-655 holds the backup. NOT sent anywhere.** Maggie's complete package is assembled and authorized but blocked on the artifact share link (refused twice Oct 20) — held whole, per C2. Josh send: awaiting his word.
- **Acceptance:** no partial package · every link tested before the send · Josh receives it only through Planning Center and only on the Captain's explicit word · the Sep 22 letter to Pastor Bill and the Oct 19 Gmail draft (r8982098598338849345) stay drafts unless he says otherwise.
- **Jira:** EXISTS — PMC-655 (backup story, created Oct 20 with the final v2 text; v3 delta noted in the group record).

### D2. The Mentor's Chair — reframed as servant service
- **As Captain, I want** to serve the Impact team from the piano — playing the singers' parts from the score in rehearsal, under Bill's blessing — never positioned as anyone's mentor.
- **The call:** Oct 20 — he picked Idea 2, then corrected the framing himself: "no me as the mentor … I am a servant leader, audience of one."
- **Status:** Plan drafted and reframed (`mentors-chair-plan-2026-10-20.md`); the short note to Bill is drafted inside it. **Awaiting his tap** — nothing sent.
- **Acceptance:** Bill's blessing asked before any session · Josh publicly honored as team leader · bounded (monthly, on the rehearsal night, on the Planning Center calendar) · if the Chair works, the D1 letter may never need sending.
- **Jira:** NEW proposal.

### D3. Eliminate the single clips — TTS consolidation
- **As Captain, I want** the single stray TTS clips eliminated in favor of the compiled sets and audiobooks, so the collection is one canon, not fragments.
- **The call:** Oct 20 — "eliminate the sinle clips" [sic], inside the converge-and-import direction.
- **Status:** Story only. **No deletion is authorized by this panel** — the compiled set stands at 31 unique files (~178 MB) in `~/workspace/tts/compiled/` with its manifest; which singles count as "strays" must be inventoried and named before any tap is asked.
- **Acceptance:** inventory names every candidate clip · compiled sets and audiobooks verified complete first · deletion only on the Captain's named tap, item by item.
- **Jira:** NEW proposal.

### D4. Floor 13 — scripts, the Secret Room, and the audiobooks
- **As Captain, I want** the Floor 13 work kept private and labeled — NSFW 18+ on every TTS output, the Secret Room behind its password, and no rendering until I say so.
- **The call:** Sep 18 / Oct 2 — all TTS labeled NSFW, private, never minors in any framing. Oct 19 — TTS password changed at his order (value never stored by Eve); audiobooks built on his "Create audio books."
- **Status:** In progress — two audiobooks done Oct 19 (Surrender Hours, 72m07s; Surrender Trilogy, 10m56s); 3 Floor 13 scripts (the-dressing-room, the-observation-deck, the-afterparty) written and **awaiting his review**, no audio rendered.
- **Acceptance:** scripts reviewed by him before any render · password lives only in the builds · private always, publish never without his tap.
- **Jira:** NEW proposal (story pages referenced in PMC-645…654).

### D5. Life documents — the resume rule: most likely wins, unverified is deleted
- **As Captain, I want** my resume and life documents kept truthful by my standing motto: "Ignore small discrepancies as my memory was off. Use what is most likely and delete all unverified information as a regular occurrence and norm."
- **The call:** Sep 20 motto; applied since to the picture resume (delivered, 7-page PDF), the left/right-brain workbook, and the combined resume. Standing: Omnicell stays out of drafts Eve writes; drafts await his review before emailing.
- **Status:** In force. Open flags: the St. Stephen's tenure conflict (1991–2010 vs 1993–2009) resolved to the most-likely reading; the Master's question from D1 sits under this same rule; the Facebook-bio resume post (Oct 3) needs a clean, address-free version + his tap.
- **Acceptance:** no document ever carries a claim his own files contradict · discrepancies flagged to him, never silently upgraded · public versions scrubbed of address and phone.
- **Jira:** NEW proposal.

### D6. The Monopoly cosmology — his copyright, never for sale
- **As Captain, I want** the five-level Monopoly cosmology guarded as my copyrighted work — © 2026 Joseph Robert Manuel, IV, all rights reserved, never for sale — with the repo private and `PUBLIC_DNS` off.
- **The call:** Sep 16–18 — the cosmology dictated by him; copyright automatic on creation, no registration filed.
- **Status:** Standing guard, in force.
- **Acceptance:** the copyright line never altered (including the comma before IV) · nothing from the cosmology published or sold · his sentence stands verbatim — "one like at a time," never silently corrected to "life."
- **Jira:** NEW proposal.

### D7. The Diane Bish letter — a superstar letter, his pick
- **As Captain, I want** a letter to a modern-day Diane Bish superstar, written to the organist I choose.
- **The call:** Diane Bish is his model (North Miami noon series; tailored pedalboard, ruby slippers). Candidates on the table: Anna Lapwood, Cameron Carpenter, Chelsea Chen.
- **Status:** Awaiting his pick — no draft sent, none will be without his tap.
- **Acceptance:** one name chosen by him · draft reviewed by him before any send · letter in his voice, facts from his record only.
- **Jira:** NEW proposal (goal `letter-to-a-modern-day-diane-bish-superstar` exists).

---

## EPIC E — Patient Mission & Life

### E1. The patient-centered app — "predict the future so the patient doesn't have to"
- **As Captain, I want** the ship to watch medication windows, rest, weather, and safety, and speak before the patient has to wonder — a UI that walks with you as a patient, built for the mentally disabled, not a demo.
- **The call:** Sep 16 — the alpha is a single point of entry (pianomanuel.com), tested and secured against intrusion before going live. Oct 14 — ALPHA FOUNDATION master directive: Mind = Starship; the Captain remains human — AI may plan/build/test, only the Captain approves deployment; release gates = Security, SQA, Regulatory, Patient Safety, Captain Approval. Sep 29 — the beta's target users are patients and end users; the Resurgence mission ("turbo-charge the disabled by bvFTD and others") stays in the BETA: just test, nothing public, nothing launched.
- **Status:** In progress — BETA seeded Oct 19; the SwiftUI app scaffold (NimitzFuryApp) typechecks on Linux, needs Xcode on his Mac to build; synthetic data only, patient tables empty, no real PHI anywhere.
- **Acceptance:** never claim a simulated feature (HealthKit/MapKit/weather/emergency/finance/payment) is operational · FDA-style package stays documentation-only · deployment only through the five gates, his tap last.
- **Jira:** NEW proposal.

### E2. The grant path — NIA SBIR is the lead lane
- **As Captain, I want** the patient app funded through the National Institute on Aging's SBIR program, with the Start-Up Challenge as the parallel smaller door.
- **The call:** Oct 13 — "apply for FREE grants in US Health and Human Services." Oct 20 — brief delivered: NIA SBIR lead lane (Phase I ~$300K, Phase II $1–2M+; precedents Hello Robot ~$3M, UC Davis/HiDO $2.48M, Neurotrack up to $3.3M); next realistic window **Jan 5, 2027** (to be re-confirmed on grants.gov); Start-Up Challenge Dec 1, 2026 – Jan 15, 2027, up to $70K. The Kissick FTD LOI lane was verified INELIGIBLE and is closed.
- **Status:** Awaiting his tap — options put to him Oct 20 (form the LLC / set NIA SBIR as lead / both). NIA webinar Dec 3, 2026 is on his calendar; registration nudge cron set for Nov 23.
- **Acceptance:** nothing filed without his signature decisions · dates re-verified on grants.gov before any deadline is trusted · free lanes only (quota rule, C7).
- **Jira:** NEW proposal (goal `government-grant-for-the-patient-centered-app` exists).

### E3. Form ManuelOps — the entity the grants require
- **As Captain, I want** ManuelOps formed as a real U.S. for-profit entity, because SBIR eligibility starts there — with SAM.gov and Grants.gov registrations sequenced after.
- **The call:** Sep 18 — Eve promoted to CEO of ManuelOps (operating name; legal entity TBD by Robert); foundation docs drafted (CHARTER, ORG, BUSINESS_PLAN, FIRST_100_DAYS) awaiting his approval. Owner holds final say on spending, legal, hiring, publication, signatures.
- **Status:** Awaiting his tap — the PA LLC filing checklist was offered Oct 20, not yet ordered drafted. Critical path for E2: entity → SAM.gov/Grants.gov (weeks of lead time) → Jan 5, 2027 window.
- **Acceptance:** no filing made by Eve — legal steps are his hands and his signature · charter approved by him before the entity acts · CEO runs day-to-day only within normal development parameters.
- **Jira:** NEW proposal.

### E4. Manage my calendar — Google only, Family Calendar untouched
- **As Captain, I want** overlaps and duplicates on my Google calendar found and fixed with my approval — and the iCloud Family Calendar never touched, ever.
- **The call:** Oct 2 — the "Manage my calendar" goal created. Oct 7 — he declined the first cleanup pass: "Keep everything as is" (the Tuesday garbage series and the past PA License Renewal stay; the "Build review" duplicate was a false alarm).
- **Status:** Standing arrangement — Eve may create/update on Google "Google cal" (authorized Sep 18); Family Calendar is read-only, his and Maggie's. Open residue: October has 22 double-books, 19 from the "10am Standup — MAN Go Live — DRAFT ONLY" series; delete/recreate-in-Eastern decision open. Time-bound: PA mail ballot — apply by 5 PM Tue Oct 27, return by 8 PM Nov 3. Also live: organ practice at St. Stephen's, Thu Oct 22, 10:30 AM (Kelli Nan) back-to-back with the 10:00 standup — flagged to him Oct 20.
- **Acceptance:** no calendar change without his approval · a "keep as is" ends the thread with no re-pitch · deadlines surfaced before they bite, never after.
- **Jira:** NEW proposal (goal `manage-my-calendar` exists).

### E5. My Life — the daily standup and the goal itself
- **As Captain, I want** one daily standup that tells me where everything stands — Jira, the bridge, the databases — and my life run as one goal, not scattered threads.
- **The call:** Sep 29 — "My Life" declared the next mission (goal_0574803d8e38); daily crew standup 10:00 AM EDT to main chat; Mon/Wed/Fri Jira standup briefing (read-only prep).
- **Status:** Running — standup delivered Oct 20 (Jira 104 To Do / 30 In Progress / 12 Done; PROCESSES Sprint 1 ends Oct 27; DB integrity 56/56; bridge 34/34). Open Monday questions ride along (OneDrive photos, Mac 478 GB, consolidation, Codespaces, Floor 13 scripts).
- **Acceptance:** briefings read-only unless he directs a write · numbers verified against live sources before delivery · silence from him means standing by — pending calls consolidated into one list, never nudged one by one.
- **Jira:** NEW proposal (goal `my-life` exists).

### E6. Health admin — MyChart briefs and the records line
- **As Captain, I want** my AHN MyChart notices briefed in plain language, and AI help kept to records and reminders only.
- **The call:** Standing — health help is records and reminders; his MoCA of Sep 17, 2026 stands at 29/30, stable (Dr. Tad Gorske).
- **Status:** Two MyChart notices (Oct 13 + Oct 15) still unbriefed — their content sits behind his login.
- **Acceptance:** nothing medical inferred or advised · briefs state only what the notices say · anything behind his login waits for his hands.
- **Jira:** NEW proposal.

### E7. Anna Lapwood — Cleveland, Feb 9, 2027
- **As Captain, I want** the call made on the Lapwood recital: resale now, or keep watching.
- **The call:** Decision brief ready (resale from $164/ticket via Vivid Seats, checked Oct 19); the Anna Lapwood letter draft was accepted Sep 29 and is held for his review, never sent without his tap.
- **Status:** Awaiting his decision.
- **Acceptance:** no ticket bought without his tap · the letter stays a draft until he says send.
- **Jira:** NEW proposal (goal `anna-lapwood-cleveland-trip` exists).

### E8. The correspondence queue — drafts that wait for his word
- **As Captain, I want** every outside letter to sit as a draft until I choose its channel and its moment.
- **The call:** Standing posture (C2). Current queue: the RFK Jr./Trump letters — draft approved as-is Oct 16, channel unchosen; the Julia Morgan (SmartBear) reply — Gmail draft saved, not sent (and a reply from the Captain himself appears in his mail Oct 20); the inbox archive batch — 609 messages grouped, archive-only, one tap.
- **Status:** Awaiting his calls, item by item.
- **Acceptance:** nothing in this queue sends, posts, or archives itself · each item gets one clear ask, not a drip of nudges.
- **Jira:** NEW proposal.

---

## Duplicates merged — a call repeated is one call

The Captain often gives the same order twice — a second identical paste, or the same call across several nights. Each was counted **once** above:

- **The Josh dictation (Oct 20)** — pasted twice, word for word, within the hour. One letter, one panel (D1).
- **The identity export (Oct 19)** — pasted twice; treated as one record. Its unverified claims (an "Azure VM," a foreign reply-style) were never adopted — see C5.
- **Consolidation** — ordered Oct 14 (master directive), Oct 16 (dedupe push), Oct 19 (the 380-file batch), Oct 20 (PMC-656). One program, four calls: A1/A3/B1 are its faces, not four programs.
- **"Always allow"** — asked Sep 18, Oct 10, and Oct 19; declined the same way each time. One standing rule: approval cards stay Captain-tapped (inside C1/C4).
- **Contacts protection** — set Sep 19, stress-tested by the Oct 19 influx, restated by the Oct 20 counts. One rule (B3).
- **Azure** — killed Oct 9 (PMC-350), re-verified empty Oct 14, restated Oct 19. One prohibition (C5).
- **DRAFT, DO NOT SEND** — set for status email Oct 15, restated for the Josh/Bill drafts Oct 19 and Oct 20. One posture (C2).
- **The backstop rule** — "You have the command when I am gone" (Sep 20) and "I am big picture … take charge, confer" (Oct 2) are the same call in two phrasings: Eve runs ops and confers; the Captain's tap still gates spending, publication, deletion, credentials, legal, hiring, and final SQA. It underlies every panel above.
- **Kelli/Kelly Nan** — one person (St. Stephen's), two spellings across his calendar and his people file; counted once (E4).

---

*End of draft. Prepared for the Captain's review — on his tap, and only then, these panels become Jira stories under the Atlassian structure already in place, linked to PMC-643 (the command log) and to PMC-656 (the convergence story).*

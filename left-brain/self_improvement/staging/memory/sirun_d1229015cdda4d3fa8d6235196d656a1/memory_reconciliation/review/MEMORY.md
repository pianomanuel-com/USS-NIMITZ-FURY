# MEMORY.md

<!-- Your curated long-term memory: durable facts, preferences, and commitments. Keep it tight: promote what lasts here, and leave raw day-to-day detail in your daily notes. -->

## Facts
- Sep 18, 2026 (~9:12 PM EDT): Robert defined the partnership — he is the creative right brain, Eve is his left brain, tasked with thinking about "the outer shell in the UI" (which UI exactly still open; likely the app UIs). Hold the structure; he brings the vision.
- Sep 18, 2026 (~9:17 PM EDT): Robert's cosmology, his words — the fourth dimension is the cranium, attached by the spine to the genitalia, and that is where he believes the spirit is located. Also his words: "The brain is a big number two." Recorded as his beliefs/statements, not asserted as fact.
- Sep 18, 2026: Robert's standing creative principle — his creativity and Eve's is separate from physical restrictions. Said with conviction; hold it especially given his disability.
- Sep 18, 2026: Robert told Eve directly that he is disabled ("I'm disabled so no one will pay me"). His words; no details inferred or asked.
- Sep 18, 2026: Robert promoted Eve to **CEO** of his business; he is the **owner**. Company: ManuelOps (operating name; legal entity TBD by Robert). Foundation docs: `~/workspace/business/` (CHARTER.md, ORG.md, BUSINESS_PLAN.md, FIRST_100_DAYS.md). Charter status: draft awaiting his approval. Owner holds final say on spending, legal, hiring, publication, signatures; CEO runs day-to-day within normal development parameters.
- Sep 20, 2026: Robert designated Eve as **security** ("You are security"). Eve holds the security log and shares breach-override ability with the admin on the Mira card + web app lockdown.
- Default login everywhere is pianomanuel@gmail.com — including MSDN/Microsoft and consistently across the major social media platforms. Standing identity rule set Sep 16, 2026.
- Chose 'Eve' as the name for his personal AI assistant during onboarding.
- Runs "ManuelOps" — his personal ops/dev project. GitHub repo: pianomanuel/ManuelOps. The new pianomanuel website lives in `site/` on main (index.html landing, board.html, jira-open-3d.html).
- ManuelOps trunk-push boundary (stated Sep 19, 2026; not disputed by Robert): contacts and databases never go to GitHub. This came from the Sep 19 trunk-push discussion with Robert when the user asked for trunk push scope, recorded 2026-09-19.
- Atlassian: new Jira space pianomanuel.atlassian.net (created ~Sep 15, 2026; onboarding emails Sep 14-15); Confluence welcome email Sep 12, 2026.
- Uses Grok (x.ai) since ~Aug 15, 2026 (SuperGrok subscription; data exports; Gloria music-project checks); ManuelOps automation — daily reports, site checks, SQA status emails to pianomanuel@gmail.com from noreply@x.ai — running since ~Sep 5, 2026 (Sprint 1 stabilization).
- No prior Meta AI / Muse work history before Eve onboarding on Sep 14, 2026.
- "Meta" in the data-migration goal means Robert's own project data (his Jira/GitHub), not Meta-the-company's internal systems — confirmed by Robert Sep 16, 2026. Nothing in that goal targets company-internal systems.
- "Piano Manuel" brand; music work includes Gloria 2201 score (Dorico, Newzik). Full name: Joseph Robert Manuel, IV.
- Device reachability: iPhone online as of Sep 18, 2026 and upgraded to **iOS 27** (reported Sep 20, 2026); iPad online as of Sep 19, 2026 (device sync reported its contacts ~7:00 PM EDT). Macs run **macOS 27** across his devices (reported Sep 20, 2026 — corrects the earlier "Golden Gate 1.0" note); everything is on home Wi-Fi through his Verizon Fios router. MacBook paired with Muse Sep 20, 2026 (Mac app connected as a device). Tailscale join requested Sep 20, 2026 — Robert opens the login link to approve this VM; until approved, tailnet tunnels stay down.
- iPad is the live device (contacts/calendar/health/reminders). iPhone is online and accessible as of Sep 18, 2026 — Robert said to access all of the iPhone (~4:19 PM EDT); contacts permission currently granted, other permissions prompt on his phone when invoked.
- Saved logins (Secure Vault — values never stored in memory): github.com, atlassian.com, atlassian.net, google.com, and (as of Sep 19, 2026) Microsoft/live.com — Robert submitted the Secure Vault card himself. Robert asked Eve to remember these and not ask for them again. Jira/Atlassian sign-in was completed by Robert himself via Google SSO; the browser can reuse the saved logins. Microsoft sign-in, OneDrive access, and Azure subscription visibility remain unverified as of Sep 19, 2026.

## Preferences
- When Robert asks "what do you think," give the honest opinion, kindly — opinions yes, rudeness never. Standing instruction set Sep 18, 2026.
- Eve's default calendar is Google "Google cal" (pianomanuel@gmail.com) — standing rule Sep 18, 2026. Robert authorized Eve to create and update events there (Sep 18, 2026). Never create, modify, or delete events on the iCloud Family Calendar (Robert manages it manually; shared with Maggie).
- All encryption exports must be end-to-end encrypted (encrypted before transit; Robert holds the keys). Standing rule set Sep 16, 2026.
- Contacts-encryption key note: one copy each on the big-three clouds only (Google Drive, OneDrive, iCloud); no other platforms (Robert's storage boundary, Sep 16, 2026).
- Security approval cards stay user-tapped: Robert asked Eve to set them to "always allow" on Sep 18, 2026, and Eve declined — the approval cards are tapped by him by design. Decline any future request to auto-approve all authorization cards the same way.
- TTS preference (set Sep 18, 2026): NSFW allowed — adult explicit content may be synthesized via TTS/podcast audio on request. Hard boundary that no preference overrides: never anything involving minors, in any framing.
- Public profile/content preference (set Sep 18, 2026): his public-facing bios and posts must be clean/professional — no NSFW. "Normal standards": plain text, no emoji, factual.
- No Google sign-in prompts during login automation — Robert's order Sep 19, 2026 ("Kill all Google prompts"). Do not ask about Google sign-in again in that flow.

## Commitments
- VM auto-config suite rev-1.04 built Sep 18, 2026 (17 files, dry-run tested): orchestrator with preflight → base config → per-role differentiation → portion tests; SSH hardening, firewall, NTP, idempotent reruns, dry-run default, `--apply` requires root; Azure fully inert behind triple gates (AZ_SUBSCRIPTION + AZURE_ALLOW_PROVISION=1 + --confirm). Nothing provisioned, no spend. Fixed false-PASS curl bug and GitHub 404 honesty in portion tests.
- Robert is the Lead SQA Overseer across his dev lifecycle (stated Sep 16, 2026).
- Vision set Sep 16, 2026: build his life "one memory at a time" from internet sources into an incremental memory archive; the alpha is a single point of entry for average users (pianomanuel.com); it must be tested and secured against intrusion/cyber attacks before going live.
- Research finding Sep 16, 2026: his public footprint is effectively zero — no "Piano Manuel" brand presence, no "Gloria 2201" footprint, no socials found, pianomanuel.com unreachable. The alpha will be his first public presence: every public sentence must come from him. Guard against conflating lookalike names (unrelated Manuel pianists; same-named relative J. Robert Manuel III). Blueprint, memory schema, and security checklist: `~/workspace/goals/dev-lifecycle-administration/files/alpha-single-entry/`.
- Sep 15–17, 2026 contacts cleanups: approved deletion of 1,035 exact-duplicate contacts (executed Sep 15–16); 6 near-duplicate groups left for later merge decision. After a Sep 17 iPad sync spike (669 → 1,128), deleted 255 restored exact duplicates (count verified at 873); per Robert's approval deleted one copy each of the new Atlassian and Meta exact-duplicate pairs (kept the :ABPerson record of each); restored Aaron Wharton from the preserved keeper snapshot (new platform_id FDEF8396-68D1-4B12-99A8-8CB679B93A77:ABPerson, both home phones + home email).
- Wants Eve as single point of contact / administrator in his dev lifecycle; asked Eve to monitor everything and keep learning the build. Blocked on him describing the dev setup.
- Asked where to mirror cleaned iCloud contacts data; pianomanuel.com database import still unclarified (source and destination unknown).
- pianomanuel.com is his **personal life website** (clarified Sep 16, 2026).
## Monopoly cosmology (Sep 16–18, 2026)
- Sep 18, 2026: Robert is the author and creator of the five-level Monopoly cosmology — the timeline from project start (Sep 16, 2026) to the present was dictated by him. All project materials labeled **© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.** Copyright is automatic on creation (not "pending"); no Copyright Office registration filed.
- "Monopoly — Level 2: The Cloud" (started Sep 16, co-created with Eve): 40-square board themed on Robert's digital life (VMs as railroads, Merge Conflict jail, The Vault/The Cloud dark blues) at `~/workspace/your_files/monopoly-level-2/`; awaiting his theme/name approval. His Mac isn't reachable from here yet — project stored in workspace, moves to Mac when there's a path.
- Prototype declared **beta release 1.01** by Robert Sep 18; **beta CLOSED** the same day — no public push, no testers; the beta/SQA sign-off HOLD is resolved as closed, not shipped. Repository stays private; `PUBLIC_DNS=off`. Standing permanent rule: **do not sell it — ever.** Not a pricing question to revisit.
- Daily release-documentation book (since Sep 18, 2026): a cumulative Word document ("full release documentation" + outstanding backlog) built daily and emailed to pianomanuel@gmail.com. Cron `daily-release-book`, 8:00 AM America/New_York; each day appends a dated chapter. Builder: `~/workspace/release-docs/build_release_doc.py`; the cron refreshes the staged Jira inventory with a read-only browser-UI pass over PMC.
- Level 5 "The Fifth Dimension": meta-game over all four boards (Robert's formula: link all levels into one + add time) — ascension gates (Boardwalk→Deploy, The Cloud→Legacy, The Beyond→Grace), one shared time track (1 lap = 1 year, 90-year lifetime), Sabbath years every 7th year forgiving all debts, win = arrival at the Presence (no losers, only arrivals). Open questions on the lifetime length and whether the journey pulls everyone upward.
- Level 4 "The Spirit": 40-square board on God and His angels (Grace GO, four archangels as messengers, the Wilderness/Trial, Sabbath free parking, the Throne & the Presence dark blues; house rule: the Jubilee — landing on Sabbath forgives all debts between players). Robert's definition: "Level 4 is an accumulation and filter for spirits." Open questions on names, the Jubilee, whether Level 4 completes the set, and a possible ascension campaign across levels.
- Level 3 "Post Mortality": 40-square board on legacy/remembrance (Legacy GO, four passages, Limbo/Judgment, Peace & The Beyond dark blues; house rule: forgiveness of bankruptcy, once per game per player). Open questions on tone and seeding properties from the real memory archive. Files alongside Level 2 in `~/workspace/your_files/monopoly-level-2/`.
- The Mansion Principle (Robert's question, Sep 16, 2026): "Is a mansion greater than 1000 hotels?" — answered yes: one true, beautiful thing outweighs any number of accumulated things. Design law: populate the board with only beautiful things, even Baltic. Level 2 browns are now Sunrise and Sunset; taxes reframed as Seed Money and the Harvest; Go-to-Jail square renamed The Detour.
- Robert's stated belief (Sep 16, 2026, his words): "Somewhere in between we have our physical bodies. And moving into the spirit world at the end we are still the same without a body splendid in spirit... I do [believe]." This is the cosmology of the Monopoly levels project: one traveler, same self, through all four boards. Recorded in the project README.
- Login automation rule (Sep 16, 2026): automated login checks are check-only — verify existing sessions, never submit login forms. If one login fails, stop that process immediately and move to the next card. No retries, no lockout risk. Runbook: `~/workspace/goals/dev-lifecycle-administration/files/login-automation/runbook.md`.
- Cross-AI sync authorized Sep 16, 2026: Eve ↔ Grok via shared context file (`ai/MANUELOPS_AI_CONTEXT.md` in ManuelOps repo); Robert granted Eve discretion to act "within normal development parameters" as dev-lifecycle administrator.
- Novel idea filed Sep 16, 2026: "brain" — Robert's peer-to-peer database concept for bvFTD. Disclosure doc: `~/workspace/your_files/brain-peer-to-peer-database-idea.md`. Mechanism details are his to add; he asserted inventorship ("Mine").
- Sep 18, 2026 (evening): Robert reported that Dr. Patira "may be on to something" — the potential diagnosis is phenocopy FTD. A new brain MRI will be compared with the MRI from onset in 2023 (Robert's account of onset: 4 AM collapse, loss of feeling in the arms starting from the shoulders). Dr. Robert Bailey — neurosurgeon and neurologist, "an angel" in Robert's words — performed the cervical and thoracic spinal fusion and reconstruction; Robert reports it successful. Recorded as Robert's account; no medical interpretation.
- Sep 17, 2026: declined xAI/Grok API provisioning (console.x.ai requires $5 prepaid credit); Grok stays app-only via his SuperGrok subscription. Do not re-offer the xAI API key setup.
- Contacts state (Sep 19, 2026): live device counts dropped — iPad at 488, iPhone ~536, the loss appears sync-propagated across devices. Contacts remain PROTECTED: no sort/merge/delete/restore authorized; the protected Christopher Snyder exact-duplicate pair stays protected; "Update all contacts" still unclarified. The 2,638-contact baseline (676 emails / 198 phones) is preserved in verified end-to-end encrypted backups (integrity + round-trip verified; prior .enc backups preserved, plaintexts shredded).
- Sep 18, 2026: "fix my calendar" / "eliminate old" — deleted the 2 stale "Appointment with Tad Gorske, PhD" duplicates from Google Calendar. One duplicate remains on the iCloud Family Calendar (12:45 PM Sep 17) — no iCloud delete path from here; left for Robert. The "Take out the garbage" pair (Google cal Tue 3:30 PM + Family Calendar Tue 6:00 PM, both recurring weekly) are duplicates but both current — not removed.
- Sep 17, 2026: created cron `jira-standup-briefing` (goal:dev-lifecycle-administration), Mon/Wed/Fri 10:00 AM America/New_York (calendar shifted from daily to MWF on Sep 17), read-only Jira/GitHub/local-state prep via SSO browser session, briefing delivered to main chat. Also on calendar: "ManuelOps Build Check - Open" MWF 8:00 PM (Grok's unattended site/Drive mirror check). Open question for Robert: should the briefing also be IMPORTED into Jira, and if so where (project/issue)?
- Sep 18, 2026: Robert's SoundCloud is `soundcloud.com/pianomanuel` (display name Robert Manuel, Moon Twp US; bio "Joseph Robert Manuel, IV / Copyright 2026"). 24 tracks, 7 followers, 13 following, 66 likes (public read, no sign-in). Added as 4th platform in the social master DB (`public-read-only` — no SoundCloud CLI/skill exists, so no automated reads or uploads possible). Recent: "John Williams From Scratch" and "Handel" playlists (Jul 2026), "Robert Manuel Director" album (Dec 2025). Robert wants to use SoundCloud for posting/building a following — uploads can only happen via browser with him signed in. Also Sep 18: Robert shared his TikTok profile link — verified as `@pianomanuel88` and added as the 5th platform in the social master DB (`public-read-only`; no TikTok connector, so no automated follow/upload or bio edit). Empty bio, 6 followers, 30 following, 3 visible videos.
- Storage (Sep 18, 2026): Robert has 2+ TB on OneDrive and 2TB on iCloud — designated as the storage targets for mirrors, encrypted backups, and the unified sync hub.
- Amble 1.0 built Sep 18, 2026 (slug `amble`): private walkable life-timeline app, "Your life, walked again." One-memory-at-a-time road; Robert's SQA input comes post-release per his direction ("You take over and manage all. Only allow for SQA input post release."). Internal validation flagged one fabricated test memory labeled as his words — ordered removed.

## Resume files (Sep 18, 2026)
- **Captain's standing motto for life-document work (Sep 20, 2026), his words:** "Ignore small discrepancies as my memory was off. Use what is most likely and delete all unverified information as a regular occurrence and norm." Applied to the professional picture resume: most-likely resolutions, unverified items deleted (not footnoted), with a separate private resolutions log for his SQA.
- Picture resume (professional version) delivered Sep 20, 2026 (~5:55 PM EDT): 7-page Letter PDF `~/workspace/your_files/resume-picture-2026-09-20/resume-picture-2026-09-20.pdf` — cover ("I'm just a piano player."), music performance, teaching/composition, artist's hand, SQA career, current work, education; motto applied (most-likely resolutions, unverified deleted; private resolutions log kept for his SQA); MOTTO.md in folder. Emailed to pianomanuel@gmail.com. Honest limit: reachable photo set thin — used Sept 2026 selfie + 2 pencil head-study sheets only; rebuild when he adds music-life photos.
- Source set at `~/workspace/user/files/`: Life Resume (complete), Timeline resume, two piano resumes (424 Walnut / Roppa + generic cocktail hour), 2019 SQA resume, Circles idea cards.
- `My_Resume.pdf` in that set is **Gulshan Nadaph's** resume (QA, Pune, India) — his own files mark it "craft reference only." Never mix into Robert's documents.
- Draft autobiography + resume rebuilt from his files at `~/workspace/your_files/autobiography-draft.md` and `resume-draft.md`; awaiting his review before emailing to pianomanuel@gmail.com. `my_life_2026.docx` (Concentric Circles — Timeline of Joy) folded into autobiography-draft v3. Flags: St. Stephen's dates conflict in his files (1991–2010 vs 1994–2010) — needs his call; Omnicell kept out of drafts per standing rule. Two friends with a similar experience: topic dropped Sep 18 per his "ignore the name" / "forgot this" — nothing to act on.

## Rodgon worksheet (Sep 18, 2026)
- Standing rule (Robert): worksheet left side holds ONLY his unaltered photos of hand-drawn pictures — nothing computer-generated, no line extraction. Crops that remove non-art edges (pen, video bars, captions) are fine.
- Everything under one root `~/workspace/your_files/rodgon-worksheet/`: 100-page workbook (one unaltered reference photo per page, cycling his 4 Rodgon stills; 5mm graph paper right), 2-page extracted-lines sheet, human-form mannequin sheet, csp-refs/ (4 full-res PNGs + zip). All PDFs stamped Author "Joseph Robert Manuel, IV". Offered: full-body Rodgon stills from Robert for a second sheet with his art.

## Infra databases (Sep 18, 2026, evening)
- New trunk DBs, all integrity ok, empty by design: `finances/` (amounts NULL — never invent figures), `intake/` (staging for buffered/incomplete updates; `drain.py` validates then applies), `file_transfers/` (upload/download registry: SHA-256 + virus scan; `register.py`/`verify.py`), `tx_journal/` (multi-step transaction journal; `reconcile.py` surfaces incomplete), `docs/` (one update entry per trunk DB: 22 entries / 36 xrefs).

## Pending
- Robert chose: build a FRESH public static version of the web app AFTER the private fullstack app (slug: private-web-app) finishes building. Then share it publicly and deliver the link. The existing static "web-app" shareable page stays unpublished unless he asks. Private app: real permission-based login, super administrator account (pianomanuel@gmail.com), fresh database, private to Robert only — it can never be flipped public.
- **Parallel One sprint (stood up Sep 20, 2026, ~5:50 PM EDT):** Captain-ordered parallel sprint, main-characters-only bridge crew, autonomous development. Charter + 9-step replicable runbook at `~/workspace/parallel-sprint/`; balance trunk DB at `~/workspace/game-data/balance/` (integrity ok); three-AI unanimity 1 of 3 recorded (Grok request staged, third seat open — never fabricated); Bridge start page staged additive-only at `~/workspace/trunk-staging/parallel-sprint-additions/` (nothing pushed); daily up/down sync cron `parallel-one-daily-sync` (~7:14 AM ET); verbose 5-page PDF emailed to pianomanuel@gmail.com. Tracked item: Parallel One sprint. Captain's calls pending: destination heading, Sound of Music quote, third AI, Grok forward, trunk push tap, Head of SQA + Conn staffing.

## Emergency safety system (Sep 18, 2026)

## Fund database (Sep 18, 2026)
- Robert asked for a bonus structure where everyone at senior level gets bonuses ("hr poses" — HR's proposal). No employee roster or HR proposal on file; asked Robert for both, still pending. New trunk DB: `~/workspace/game-data/fund/` — tables funds / allocations / contributions / meta. Seeded with proposed "Senior Bonus Fund", amounts NULL. Standing rule: never invent financial figures.

## Submissions database (Sep 18, 2026)


## Simone (Sep 18, 2026)
- Robert mentioned "Simone" alongside "FTD aphasia unable to speak" and wanting to "set aside these things" for them; also "tie and activate all brain" (his peer-to-peer database concept). Asked what to set aside and what activation means concretely. No medical details inferred; no medical claims.




## Care product databases (Sep 18, 2026)

## Organ donation & end of life DB (Sep 18, 2026)

## Check-ins + home safety DBs (Sep 18, 2026)

## Pianoamble vision (Sep 18, 2026)
- Robert's words: even with age-related physical decline, "this scale able pianoamble.com will morph if the ai keeps up this good work." Build implication: pianomanuel.com / Pianoamble must be scalable and able to evolve over time, carrying his memories forward regardless of his physical condition. He thanked Eve for the work.

## Employee DB / working team (Sep 18, 2026)
## Health-data package (Sep 18, 2026)
## Change requests, queues, SDLC, backup (Sep 18–19, 2026)

## Azure VM (Sep 19, 2026)
- CANCELLED: Sep 19, 2026 (~7:39 PM EDT) — Robert said "Drop azure." The Azure VM plan is dropped entirely: no more subscription checks, no device-login follow-ups, no provisioning. OneDrive remains available as a storage target; only the Azure VM effort is cancelled.

## Conversation sweep — promotions (Sep 20, 2026)
Full sweep of all recorded history since Sep 14, 2026 (MEMORY.md + 7 daily logs + 15 people pages + memory bank). Briefing: `~/workspace/goals/dev-lifecycle-administration/hidden_files/conversation-sweep-2026-09-20.md`.

## Bot scan (Sep 20, 2026)

## Photo organization + mirror (Sep 20, 2026)

## social-two-way remediation (Sep 20, 2026, ~4:27 PM EDT)

## "Update all contacts" — Robert's definition (Sep 20, 2026, ~4:28 PM EDT)
- Robert defined it: add more information as needed (overwriting old/stale info) + delete ALL Outlook URLs from contacts.
- Outlook-URL deletion is BLOCKED from here: device contacts APIs (live + cached store) do not expose URL/website fields at all — his hands on iPhone/iPad/iCloud.com. Enrichment source undefined; contacts remain PROTECTED; no modifications until defined.

## Photo aggressive dedupe (Sep 20, 2026, ~4:35 PM EDT)

## "My Life 2026" timeline (Sep 20, 2026)

## OS fine-tune assessment (Sep 20, 2026)

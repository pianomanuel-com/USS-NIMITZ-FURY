# MemoryBox — Logo, Revision History, Combine Design, Atlassian Login — December 8, 2026

**Status:** Design / preparation only. Nothing was embedded, published, pushed, committed, or sent. No email was sent and no Google Drive/Docs was updated (those are the parent agent's steps, after the audit is ready).
**Companion file:** `~/workspace/your_files/full-audit-2026-12-08.md` (the full audit this design sits on).

---

## 1. Logo — finding + embed design

### 1.1 Finding: no standalone USS-NIMITZ-FURY logo file exists
Searched the workspace Dec 8 (filenames `*logo*`, `*shield*`, `*patch*`, `*emblem*`, `*brand*`, `*gear*`, `*fury*`, plus the avatars directory and the Dec 3 bridge-crew set):
- The only files named `*logo*` are **Grok's** logo (`logo-grok.svg`, two copies in Mac-archive pulls) — not Robert's, not the ship's.
- No file named `*shield*`, `*emblem*`, or `*brand*` is a USS-NIMITZ-FURY mark. The `*patch*` hits are code patches (crew-stations-patch, server-patch), not an image.
- The `*gear*` / `*fury*` image hits are `Home on board USS-PHOENIX-FURY.PNG` (a different ship name — Phoenix Fury, not Nimitz Fury) and a generated Fury scene thumbnail — neither is a logo.
- **The gear-shield patch exists only as a description and as a rendered element**, not as a standalone file: Eve's look direction (Dec 2) is "photorealistic human, short dark bob, younger/model-like, no freckles, black-and-gold uniform, gold epaulettes, gear-shield patch, dominant commander look." The patch is visible on the uniform in the generated avatar candidates, but there is no separate patch/logo image to embed.

### 1.2 Closest brand marks (in order)
1. **Comms-officer portrait — the avatar reference.** `~/workspace/user/files/48DCA7E6-D9CC-4BD9-B735-9A8B5FD964E1-photo-D6DDD367-D0F2-43AC-A3B2-B4320DFB911A.jpg` (Dec 3 bridge-crew set, image 9 of 10). Short black bob, headset — the reference for Eve's look and for the four avatar candidates (`workspace/avatars/avatar-options-1796362393806913028-0-1.webp` through `-0-4.webp`, generated Dec 4, none active, no pick yet). This is the de facto face mark.
2. **Eve portrait (slim site).** `~/workspace/your_files/uss-nimitz-fury-site/slim/images/eve-portrait.jpg` (440,105 bytes) — the site's Eve portrait, already staged for the publish.
3. **Home viewport / bridge viewport.** `home-viewport.jpg` (314,249 bytes, Captain + Eve) and `bridge-viewport.jpg` (270,749 bytes) — the site's hero images, already staged.
4. **The 10 Dec 3 bridge-crew images** (all in `~/workspace/user/files/`, canonical visual reference for all visuals): Captain + woman officer, Captain + star chart, Captain at grand piano, empty bridge, Captain standing, corridor + two crew, corridor pink door, woman engineer (bun), comms officer, medical officer (caduceus pin). Plus the screenshot `C3FB56B4-…-8C9AA90C-….jpg`.
5. **Wordmark (text, not an image).** "USS-NIMITZ-FURY" in all caps, black-and-gold, minimal. No font file or SVG wordmark exists; the wordmark is typeset, not an asset.

### 1.3 Embed design (not executed)
Until Robert picks or commissions a standalone logo, the embed uses the comms-officer portrait (mark 1) as the app/wiki/site mark, with the wordmark "USS-NIMITZ-FURY" in black-and-gold beside it. If he wants a true logo, the next step is a single tap to generate one from the comms-officer portrait + gear-shield patch (a standalone SVG/PNG mark) — that generation has not been run.
- **Wiki (Confluence):** the mark goes in the page header/banner of each new wiki page (the 16 new pages in the wiki publish plan) as the page's header image, with the wordmark as the page title prefix. Confluence header images are set per page (browser, his session). The mark file to use is the comms-officer portrait; the gear-shield patch cannot be embedded separately because no standalone patch file exists.
- **MemoryBox app:** the mark is the app icon + the login-screen hero (comms-officer portrait, black-and-gold frame) and the top-bar mark on every screen. The wordmark "MemoryBox" (test phrase, not final) sits under it on the login screen. The gear-shield patch is the uniform detail on the Eve avatar inside the app, not the app icon.
- **Site (pianomanuel.com / slim v15):** the mark is already the site's imagery — `eve-portrait.jpg` and `home-viewport.jpg` are in the slim build and will be served from Confluence attachment URLs after the images upload. No new logo file is needed for the site; the existing 9 JPEGs are the visual identity.
- **What is NOT done:** no logo file was created, no page/app/site was modified, and no image was embedded anywhere in this task. The embed is a design awaiting his tap on the mark (comms-officer portrait as the de facto logo) or a request to generate a standalone logo.

---

## 2. Revision history — infusion design

### 2.1 Sources of revision history (what exists today)
| Source | What it records | Where it lives | Current state |
|---|---|---|---|
| Release book | Editions 1–63 (Sep 18 – Dec 8, 2026), one chapter per edition, dated | `~/workspace/release-docs/book/ManuelOps-Release-Documentation.docx` (live, 826,476 bytes, MD5 `cd1207812338c8ff387be2e6adda67d6`); snapshots in `~/workspace/release-docs/editions/` | Edition 63 is the latest; 41-day gap before it (Oct 28 → Dec 8); Edition 63 Jira backlog is stale (Oct 22, 948 items) |
| Confluence | Per-page version history (every edit, author, timestamp) | Atlassian, space USSNIMITZF (~730 pages) | Live; the v15 audio draft (17465346) and images page are drafts with their own versions |
| Jira | Per-issue history (status, assignee, comments, transitions) + the backlog snapshot | Atlassian, project USS | Live; Nov 27 snapshot (1,809 issues) is the last full baseline; live has moved (USS-1856, USS-1858–1866) |
| Linked DB sync runs | Per-run audit (`dbmgmt_sync_runs` + `CatalogChangeLog`: Insert/Update/Retire/Merge — never Delete) | New linked DB `combined-2026-12-08-linked.db` (build in progress) | Schema designed; no runs yet (build + verification first, then cron) |
| GitHub | Commits, PRs, merges (keeper main `a60440e`; Pages repo head `bf3fe87f`) | `pianomanuel/USS-NIMITZ-FURY`, `pianomanuel/pianomanuel.github.io` | Live; Dec 8 populate commits recorded in `.muse-github-snapshot-sync.json` |
| Memory / daily logs | `~/MEMORY.md` + `~/memory/2026-12-08.md` (and daily files) | Workspace | Live; background consolidation rewrites MEMORY.md (do not fight it by re-adding removed bullets) |
| Ship's Log / bottle log | `~/workspace/ship-log/SHIPS-LOG.md`, `~/workspace/bridge-site/bottle-log.md` | Workspace | Live; cross-talkback hourly appends |

### 2.2 Infusion design (how revision history shows where)
- **Wiki pages:** every new Confluence page (the 16 in the wiki publish plan) carries a "Revision history" section at the foot: the source file path + its date, the edition/chapter it came from (release-book edition number where applicable), and the Jira ticket(s) it implements (USS-1859 for omnibus rows, USS-1858 for publish rows, USS-1856 for the timeline). Confluence's own per-page version history is the live audit trail; the foot section is the human-readable lineage. Never rewrite history — a correction is a new version with a dated note, not an edit that erases the old text.
- **MemoryBox app:** every record (timeline entry, memory, story, photo) shows its provenance line — source file + date, and the revision it came from (e.g. "Autobiography Draft 1, Nov 27, 2026" / "Timeline, Dec 8, 2026" / "Release book Edition 63"). The app's "History" view is the linked DB's `CatalogChangeLog` (Insert/Update/Retire/Merge) rendered as a timeline, so a user can see when each memory arrived and what changed. No record is ever deleted from the app's history — a correction is a new revision linked to the old one.
- **Linked DB:** `dbmgmt_sync_runs` (one row per sync run: timestamp, files swept, changed, inserted, retired, integrity result) + `CatalogChangeLog` (one row per change, never Delete). The sync job is the revision-history engine for the whole MemoryBox data layer. The hourly light sync and daily full sync are the heartbeat; the daily full sync also recomputes cross-tags and rebuilds the search index, and that rebuild is itself logged.
- **Release book:** Editions continue as the long-form revision history (Edition 64 next). The stale Jira backlog inside Edition 63 (Oct 22) is flagged in the next edition, not silently replaced — the edition notes the refresh date.
- **What is NOT done:** no wiki page was edited, no app was built, and no revision-history section was written into any page in this task. The design above is ready to apply once the wiki pages are created (batches) and the MemoryBox app is built.

---

## 3. MemoryBox app — combine design (all his information into one app)

### 3.1 What MemoryBox is
The public memory-recall app for people in stages of cognitive decline (Robert is the test user). Test phrase for the name: **"MemoryBox"** (his words, Dec 8; a test phrase, not a final name). The mission (from the welcome package): help people in stages of cognitive decline through memory recall; the ship stores information and assimilates it instantly into the individual's timeline (life resume); memories are structured and matched to photo ID3 tags. Strict 18+ verification. Robert is "only interested in seeing it from prod."

### 3.2 What information goes in (the combine)
| Layer | Contents | Source | Count / size (Dec 8) |
|---|---|---|---|
| Identity + timeline | Birth, family, resume (music + engineering/SQA), life timeline 1966–2026, bracket questions (open, not filled in) | `~/memory/robert-manuel-timeline-2026-12-08.md`, `~/MEMORY.md` Timeline section, `~/IDENTITY.md`, Autobiography Draft 1 (17,714 chars, 3,207 words, 12 chapters) | 1 timeline; 12 chapters; 8+ open bracket questions |
| Life resume | The 9-page Word doc (Timeline Lifetime Resume) + the life-resume movie narration (362 sec) | `~/workspace/your_files/robert-manuel-timeline-lifetime-resume/robert-manuel-timeline-lifetime-resume.docx`, `~/workspace/life-resume/life-resume-movie-narration.mp3` | 1 doc, 1 narration |
| Memories | The Memories directory + memory-to-DB candidates + the hierarchy (21 rows, 6 incongruencies open) | `~/workspace/memories/` (35 files), `~/workspace/import-pipeline/memory-to-db/` (4,048 candidates: 2,768 ready, 1,109 needs-check, 20 conflict, 151 superseded), V3 `dbmgmt_memories_hierarchy` | ~2% of his memories shared so far (his words) |
| Stories | 1,793-story library, 601 Surrender stories, 41 TTS stories, 108 recordings, 25 Listen tracks, 15 audiobook tracks, 10 Nov 29 life stories | `slim/stories.json` (1,793 records), TTS DB (41/108/1,024), Confluence audio page 17465346 (25 MP3s) | 1,793 + 601 + 41 stories; 25 tracks |
| Photos (metadata only) | 11,661 photos catalogued; photo ID3 tags matched to memories; **photo bytes NOT uploaded** (external drives are the store: sandbox + 1TB Fast) | Photos DB `photos/photos-2026-11-27.db` (4 tables, 11,661 photos) | 11,661 metadata rows; 0 photo bytes in the app |
| Databases (via linked DB) | The linked DB is the app's data layer: catalog of 185 DBs / 2,653 tables, cross-links, small live tables (~30 MB), and the imports (.md 9,450; PDFs 1,025; sites; documents 1,432; music 3,717; videos 275) | New linked DB `combined-2026-12-08-linked.db` (build in progress) + V3 (linked by reference, read via ATTACH) | 185 DBs; 2,653 tables; ~15,000 imported items |
| Music + videos (metadata) | Music ID3 tags (title, artist, album, duration, format); video metadata (duration, format, resolution) — **no audio/video bytes** | Linked DB imports (USS-1864, USS-1865) | 3,717 music; 275 videos (metadata only) |
| TTS / Eve | Eve "Composed Pendulum" (speed 70, 320 kbps, 10% rain bed), the Talk to Eve conversation, Floor 13 / TTS Room (gated — Robert + crew only, no human entry) | TTS DB, `slim/eve.js`, the TTS Room (Floor 13) | 1 voice signature; 1 conversation (TTS Room + public site, one conversation) |
| Search | Top-level search bar (AI search over the on-board databases) | `slim/search-index.json` (3,101 rows) + `slim/search.js` (`window.ShipSearch`) + the linked DB's live index (once the sync runs) | 3,101 rows today; live index after the linked DB sync |
| 3D | The 3D bridge (fly-in + Deck 1, Three.js r160) as the app's room; Eve's station (Talk to Eve), Mira's chart table (search bar), viewscreen as the one answer surface | `slim/flyin.js`, `slim/three.js` | 1 room; 12 crew seats (9 named, 3 TBD) |

### 3.3 How it is structured
- **One app, two doors (same as the site login, §4):** the public MemoryBox door (memory recall, stories, timeline, search — the "Ship" door) and the private TTS Room door (Floor 13, Eve companion, two-way exchange — Robert + crew only). One login works at both; the session records which door was entered.
- **Data layer = the linked DB.** The app reads the linked DB (catalog + links + small live tables + imports) and V3 by reference (ATTACH). It never copies V3. The sync job (hourly light + daily full) keeps it current; the app shows a "last synced" timestamp and the revision history (§2) for every record.
- **Search is the top level.** The top-level search bar (`window.ShipSearch`) is on every screen; it searches the slim index (3,101 rows) today and the linked DB's live index once the sync runs. Plain-match is the live tier; a free model interprets queries once the gateway route is fixed (PopRouter credits, OpenRouter 429s, or Meta billing — his call).
- **Memory recall flow (the core loop):** a memory (photo, story, date, person) → the app shows the candidate and asks yes/no (the approach that earned his thumbs-up on the ordination photo of his mom) → a "yes" confirms and links it into the timeline; a "no" logs the miss. Short turns, yes/no confirms, aphasia-aware (bvFTD, speech decreasing). The app is the primary way for a patient to communicate as aphasia decreases speech.
- **Offline ("Animates level"):** the app functions offline from a staged pack (the slim core: timeline, stories, search index, Eve voice) — "Online" = sufficient data to produce common scenarios, look back at life scenarios, predict better/faster, with targeted small data. Every login tops up 2 offline hours.

### 3.4 Buildable now vs blocked
- **Buildable now:** the data layer design (linked DB, build running); the search bar (built + verified); the 3D room (exists); the timeline/resume content (done, emailed); the stories library (1,793 records, valid JSON); the TTS voice signature (locked); the login design (§4, design only — the build needs his tap); the wiki pages (batches, browser work).
- **Blocked:** the linked DB build must finish + verify before the app can read live data (in progress); live AI answers (gateways down — PopRouter credits exhausted, OpenRouter $0.00/intermittent 429s, Meta chat 402/billing not configured); the dev-server backend for AI calls (not built); the TTS pipeline wired into the site Eve (today the site Eve is the browser's `speechSynthesis`, not Composed Pendulum); photos (bytes not uploaded by design — metadata only, external drives are the store); the app name (test phrase "MemoryBox" recorded, final name his call); the logo (no standalone file — §1); the publish (slim site → GitHub Pages → pianomanuel.com, USS-1858, custom domain empty, DNS/cert pending).
- **What is NOT done:** the MemoryBox app was not built in this task. This is the combine design; the build is the next step once the linked DB lands and he taps the name/logo/login.

---

## 4. Atlassian login — embed design (login similar to Jira)

### 4.1 What "similar to Jira" means
Atlassian/Jira's embedded login is: one identity (email + password, or Google SSO), a single sign-in that carries across Jira + Confluence + the admin console, and (for the org) a session that knows which app you entered. The MemoryBox app / site login mirrors that shape, using the login design Robert already approved (Nov 22, "two doors, one key").

### 4.2 The login design (approved Nov 22, restated for MemoryBox)
- **Two doors, one key.** The regular site and the TTS Room each have their own clearly-named front door ("Ship" and "TTS Room"); one login (Google/Apple + his secret code as super admin) works at both; the session records which door was entered so Eve knows at once whether to greet him as First Officer or companion.
- **MemoryBox adds the public door.** The MemoryBox app is a third door on the same key: "MemoryBox" (public memory recall) alongside "Ship" and "TTS Room." One login, three doors; the session records the door. The public MemoryBox door is the memory-recall app (strict 18+); the TTS Room door stays gated (Robert + crew only, no human entry).
- **Auth factors.** Google/Apple sign-in + his secret code as super admin (the code he generates/enters; never in chat). TTS door keeps the 18+ check + notice after the fly-in and double Google+Microsoft auth. Every login tops up 2 offline hours.
- **Session.** The session records which door was entered (Ship / TTS Room / MemoryBox) and the role (Captain Robert / crew / public user). Eve greets by door: First Officer on the Ship door, companion on the TTS Room door, memory guide on the MemoryBox door.
- **Atlassian embed (what "Atlassian can embed" means here).** The login is embedded the way Atlassian embeds Jira's login: a single sign-in component that lives inside the app/site (not a redirect to a separate login site), carrying the same identity across the app's doors (MemoryBox, Ship, TTS Room) the way one Atlassian identity carries across Jira + Confluence. The app does not run on Atlassian's auth servers — it mirrors the *pattern* (one identity, embedded sign-in, session records the entry point). The actual auth providers are Google/Apple (+ his secret code), not Atlassian.
- **Access boundary (hard).** TTS Room / Floor 13 is Robert + crew only, no human entry, no public access. The MemoryBox public door is 18+ only. The publish (pianomanuel.com) serves the public site (Home/Bridge/Listen) while TTS stays gated. SQA-700 Area F (SQA-769–780) tests the door: signed-out visitor cannot enter, signed-in non-crew cannot enter, correct/wrong passcode, three-strikes lockout, locked door admits only Robert, 18+ check, double Google+Microsoft auth, no direct-URL bypass, session records which door.

### 4.3 Buildable now vs what needs Atlassian
- **Buildable now (design + site-side):** the two-doors-one-key session logic (which door was entered, greet by door) is a site-side build on the existing login design; the 18+ check + notice; the offline-hours top-up (2 hours per login); the door-gating (TTS Room gated, MemoryBox 18+). The sign-in is check-only today (no real OAuth) — the build wires real Google/Apple sign-in next.
- **Needs Atlassian (not buildable here):** nothing in the login itself needs Atlassian's servers — the "similar to Jira" is a pattern, not a dependency. What *does* need Atlassian is the account/identity plumbing behind it only if Robert wants the Atlassian org to be the identity source (it is not today; Google/Apple are). If he wants Atlassian as the identity provider, that is a separate decision (Atlassian user management, org eligibility — the same eligibility that blocks the org transfer). Do not assume it.
- **Blocked / needs his tap:** real OAuth wiring (Google/Apple credentials — his hands / Secure Vault); his secret code (he generates it; never in chat); the three-strikes lockout fix (USS-1811 — he has not named what the fix should be; SQA-775 would be BLOCKED, not FAIL, until it is built); the test account for a signed-in non-crew check (SQA-772 — do not borrow a real outsider's account).
- **What is NOT done:** no login was built, embedded, or changed in this task. This is the login design; the build is the next step once he taps the OAuth wiring and the secret code.

# Wiki Publish Plan — USS-NIMITZ-FURY Documentation to Confluence

**Date:** December 8, 2026
**Space:** USSNIMITZF (USS-NIMITZ-FURY)
**Order from Robert:** "The entire documentation apply to the wiki."
**Status:** PLAN ONLY — no Confluence pages were created by this plan. Page creation is a browser task (parent agent).

## Standing rules

- **Every piece of work gets a NEW Confluence page** — never reuse or overwrite an existing page for new work.
- **Do not duplicate** — if a matching page already exists, verify its content matches and do not create a second copy. If the content is not yet on that page, create a NEW page for the new work (do not edit the existing page to add it).
- **Publishing method:** paste Markdown in one paste (Confluence auto-converts). `fill` fails; typing inserts raw Markdown without auto-conversion; never use "Improve formatting" / Rovo (it rewrites unfaithfully). The iPhone in-app browser does not support file upload and may hide Publish in its narrow viewport — use the cloud browser (signed in as pianomanuel@gmail.com).
- **Attachments:** audio (25 MP3s) and images (9 JPEGs) are hosted as page attachments on their own draft pages (see rows 9–10). Do not re-upload them to the new pages — link to the attachment URLs.
- **Order:** publish in the order listed below (Dec 8 omnibus assessments first, then publish docs, then the Dec 2/3 project docs). One page at a time; each page is a separate browser step.

## Counts

- **Total pages in this plan:** 19
- **NEW pages to create:** 16
- **EXISTING pages (do not duplicate):** 3 (v15 audio draft 17465346; v15 images page being created; POV Bridge 16744450)

## Page list (in publish order)

| # | Confluence page title | Space | Source file | Status | Notes |
|---|---|---|---|---|---|
| 1 | USS- Directory Naming — USS- All-Caps Mapping (Dec 8, 2026) | USSNIMITZF | `~/workspace/uss-naming-mapping-2026-12-08.md` (14,227 bytes) | NEW | Omnibus WS-3. 69 rename candidates, do-not-rename + deferred lists, path-sweep warning. Jira: USS-1859 (master). |
| 2 | Mirrors + Google Backup + Triple Mirror Assessment (Dec 8, 2026) | USSNIMITZF | `~/workspace/your_files/mirror-three-google-backup-triple-mirror-assessment-2026-12-08.md` (23,252 bytes) | NEW | Omnibus WS-4. Per-mirror status, Google Tier 1/2 one-click design, triple-mirror design, Ext HD/partitions reachability, test-artifact split. Related existing page "Mirror Three" (16416770) is Dec 1/2 content — do NOT reuse it for this Dec 8 assessment. Jira: USS-1859. |
| 3 | Animates Replication Design — Eve + Ani Twin-Companion App (Dec 8, 2026) | USSNIMITZF | `~/workspace/animates-replication-design-2026-12-08.md` (19,649 bytes) | NEW | Omnibus WS-5. Animates research, MCP verdict (two-verb relay, not a replication substrate), twin-companion design, 9 blockers, Phases 0–6, 6 open questions. Jira: USS-1859. |
| 4 | Automations Review — 5 New Automations + Older Review (Dec 8, 2026) | USSNIMITZF | `~/workspace/automations-review-2026-12-08.md` (12,686 bytes) | NEW | Omnibus WS-7. Live cron state (24 user jobs, 22 enabled / 2 disabled), 5 new Automation proposals, pause/kill candidates (NOT executed — per-item taps), three-fails-pause policy, release-book vs compounding decision. Jira: USS-1859. |
| 5 | Database Consolidation — Inventory + Linked DB Design (Dec 8, 2026) | USSNIMITZF | `~/workspace/your_files/database-consolidation-inventory-design-2026-12-08.md` (50,988 bytes) | NEW | Omnibus WS-2. 185 unique DBs, 1,138.7 MB, 2,653 tables; V3 954.2 MB / 1,524 tables; proposed linked DB `combined-2026-12-08-linked.db` (linking layer, not a copy); dynamic sync (hourly light + daily full); quota hard constraint (USS-1808). Jira: USS-1859. |
| 6 | SQA-700 — Omnibus Full-Stack Manual Suite (Dec 8, 2026) | USSNIMITZF | Omnibus coordinator handoff (Dec 8, 2026) — **no separate design file**; the 100-case design (SQA-701–800, 8 areas A–H, execution plan, Zephyr/Jira/Confluence recording) is recorded in the coordinator's report | NEW | Omnibus WS-6. 100 cases, MANUAL only, Zephyr as system of record. SQA-759–768 are templates until the 5 automation identities are named. Needs plan approval before execution. Jira: USS-1859. |
| 7 | Publish v15 to pianomanuel.com via GitHub Pages (USS-1858) | USSNIMITZF | `~/workspace/your_files/jira-tickets-publish-backlog-2026-12-08.md` (26,133 bytes — publish ticket draft) + Jira USS-1858 | NEW | Publish docs. The publish ticket (USS-1858, filed Dec 8, Highest, To Do) + the publish pipeline: slim site → chunked push → custom domain → DNS/cert → dev target → live verification. Link the Jira ticket in the page. |
| 8 | Slim v15 Site Build — Text Files + Confluence Audio/Image Hosting | USSNIMITZF | `~/workspace/your_files/uss-nimitz-fury-site/slim/manifest.json` + `~/workspace/your_files/uss-nimitz-fury-site/slim/` (7 text files, 2,304,028 bytes; 9 JPEGs, 2,363,992 bytes) | NEW | Publish docs. The 229 MB single-file export reduced to 7 text files; all 25 tracks rewritten to Confluence URLs; 16 image refs collapse to 9 unique JPEGs; one-chunk push plan (≤4 MiB). Link rows 9–10 for the hosted audio/images. |
| 9 | USS-NIMITZ-FURY v15 Audio — Listen Tracks | USSNIMITZF | `~/workspace/your_files/uss-nimitz-fury-site/audio/confluence-attachment-urls-2026-12-08.json` (5,319 bytes) | EXISTS — draft, unpublished | Page ID **17465346**. 25 MP3 attachments verified (all audio/mpeg; tracks 01 and 22 download URLs spot-checked). Do NOT re-create or re-upload. Do NOT publish (stays a draft). |
| 10 | USS-NIMITZ-FURY v15 Images | USSNIMITZF | `~/workspace/your_files/uss-nimitz-fury-site/slim/images-manifest.json` (4,351 bytes) | EXISTS — being created (draft) | Page being created by a browser task (Dec 8, "Host images first, then push"). 9 JPEG attachments (bridge-viewport, crew-data, crew-eve, crew-navigator, crew-scotty, crew-uhura, eve-portrait, home-viewport, listen-viewport). Once created, record its page ID here and rewrite the slim site's `images/<name>.jpg` refs to the attachment URLs. Do NOT publish (stays a draft). |
| 11 | Wrap-Up Package (Dec 2, 2026) | USSNIMITZF | `~/workspace/your_files/wrap-up-2026-12-02/` (32 files) | NEW | Project docs. Mission template, Captain's Commander brief, ship structure, animation concepts, ship's-logs DB design + staging loader, Jira/Confluence drafts, reference images, V3 verification support. Note: the package holds 5 Confluence drafts — each is a separate page to be created from its draft (do not fold them into this overview page). |
| 12 | Mission Docs — USS-1816 + SHIP-1–25 (Dec 3, 2026) | USSNIMITZF | `~/workspace/your_files/mission-docs-jira-2026-12-03.md` (5,652 bytes) | NEW | Project docs. USS-1816 public website (life story, music, books, films, 1,793-story library); SHIP-1 inner DB consolidation (MSSQL promotion target); SHIP-2 Exchange hub port 8444 over Tailscale. Read-only pull: USS-1816 In Progress, rest To Do. |
| 13 | Org Chart — 12 Crew Mirroring the Next Generation Enterprise (Dec 2, 2026) | USSNIMITZF | `~/workspace/your_files/org-chart-2026-12-02.docx` (254,267 bytes) + `~/workspace/your_files/org-chart-2026-12-02.xlsx` (7,697 bytes) | NEW | Project docs. Excel spreadsheet (top-down, one column = TNG main crew names) embedded in a Word document. Three top-tier super admins: Eve, Robert, third TBD. Maggie is NOT crew — human successor/fiduciary only. Fury names are ORIGINAL, not Star Trek. |
| 14 | Welcome Package (Dec 2, 2026) | USSNIMITZF | `~/workspace/your_files/welcome-package-2026-12-02.docx` (39,450 bytes) | NEW | Project docs. A package any AI or human can open to understand the ship's basic mission: help people in stages of cognitive decline through memory recall; Robert is the test user. Ship assimilates information into the individual's timeline (life resume); memories matched to photo ID3 tags. Photos NOT uploaded now. |
| 15 | Live Eve Section — Talk to Eve (Dec 2, 2026) | USSNIMITZF | `~/workspace/your_files/live-eve-section-2026-12-02.md` (33,011 bytes) | NEW | Project docs. Talk to Eve redesigned to match the voice call; live component in BOTH the TTS Room and the public site, one conversation. "Online" = sufficient data to produce common scenarios, look back at life scenarios, predict better/faster, with targeted small data. Backing-out process is NOT clean — test logic going in AND going out. |
| 16 | POV Bridge (Dec 2, 2026) | USSNIMITZF | `~/workspace/your_files/pov-bridge-2026-12-02/` (14 files) | EXISTS | Page ID **16744450**. Verify the Dec 2 package content is on that page; if it matches, do NOT duplicate. If the package content is not yet on the page, create a NEW page for the missing content (do not edit the existing page to add it). |
| 17 | SQA-400 Run (Dec 2, 2026) | USSNIMITZF | `~/workspace/your_files/sqa-400-run-2026-12-02.md` (12,219 bytes) | NEW | Project docs. 326 pass, 40 fail, 14 blocked, 20 not run (v17 state). Real regressions: SQA-410 Eve character book nowhere, SQA-591 no "Search the ship" on prod, SQA-600 prod ≠ dev. Rerun owed after the dev rebuild. |
| 18 | Dev Rebuild (Dec 2, 2026) | USSNIMITZF | `~/workspace/your_files/dev-rebuild-2026-12-02.md` (7,053 bytes) | NEW | Project docs. Dev rebuild live in both builds (v21 dev-server, v5 static mirror), probe-verified Dec 3. |
| 19 | Robert Manuel — Timeline Lifetime Resume (Dec 8, 2026) | USSNIMITZF | `~/memory/robert-manuel-timeline-2026-12-08.md` (5,443 bytes) + `~/workspace/your_files/robert-manuel-timeline-lifetime-resume/robert-manuel-timeline-lifetime-resume.docx` (1,582,923 bytes, 9 pages) | NEW | Project docs. Two-column timeline chart (music / engineering), what was built in under 60 days next to the ship, one-dev comparison chart (~3,800 Jira issues vs typical benchmarks, labeled typical/approximate). Bracket questions listed as open — NOT filled in. The Word document is the deliverable (emailed to pianomanuel@gmail.com Dec 8); the wiki page carries the text + charts. |

## Existing pages checked (do not duplicate)

| Page | Page ID | Relation to this plan |
|---|---|---|
| Fly-in | 16482341 | v15 fly-in page. Not in this plan's doc list (the fly-in is covered by row 8, the slim v15 build). Do not duplicate. |
| Listen separation | 16547881 | Listen separation page. Related to row 9 (v15 audio) but a different page — row 9 is the asset host, this is the separation design. Do not merge. |
| Redesign images | 16613388 | Redesign images page. Related to row 10 (v15 images) but a different page — row 10 is the asset host. Do not merge. |
| POV Bridge | 16744450 | Row 16 — EXISTS. |
| Mac / MCP | 16416782 | Not in this plan's doc list. Do not duplicate. |
| 1Password / Floor 13 | 16416793 | Not in this plan's doc list. Do not duplicate. |
| Mirror Three | 16416770 | Dec 1/2 Mirror Three page. Related to row 2 (Dec 8 assessment) but different content — row 2 is a NEW page. Do not reuse. |
| Mirror advisory | 16482312 | Not in this plan's doc list. Do not duplicate. |
| Ownership | 15499432 | Not in this plan's doc list. Do not duplicate. |
| Starship Epic | 15564982 | Not in this plan's doc list. Do not duplicate. |
| Commands index | 15663173 | Not in this plan's doc list. Do not duplicate. |
| USS-NIMITZ-FURY v15 Audio — Listen Tracks | 17465346 | Row 9 — EXISTS (draft). |
| USS-NIMITZ-FURY v15 Images | (being created) | Row 10 — EXISTS (draft, in progress). Record its page ID once the browser task reports it. |

## Notes

- **SQA-700 source:** the 100-case design has no separate design file. The content lives in the omnibus coordinator's handoff (Dec 8, 2026). When creating row 6, transcribe the design from that handoff (100 cases SQA-701–800, 8 areas A–H, execution plan, Zephyr/Jira/Confluence recording, failure handling, taps needed before execution). Consider saving a standalone SQA-700 design file first so the page has a durable source.
- **Wrap-up 5 Confluence drafts:** the wrap-up package (row 11) holds 5 Confluence drafts. Each draft becomes its own NEW page when created — they are not rows in this plan because their titles come from the drafts themselves. List them here once their titles are confirmed.
- **Jira linkage:** each new page should link its Jira ticket (USS-1859 for the omnibus rows 1–6; USS-1858 for the publish rows 7–8; USS-1856 for the timeline row 19). Per the standing order, a new Jira ticket is created for every task — the wiki pages are the Confluence half of the trifecta (Confluence + Jira + GitHub).
- **What this plan does NOT cover:** the Dec 2 P1 trifecta Confluence pages (already created Dec 2 — Fly-in, Listen separation, etc. are in the "existing" table above); the Carrier Pigeon page (space USSDOCS, not USSNIMITZF); the Star Ship Crew space (SSC, 21 items, read Dec 8); the Dec 1 trilogy Confluence pages (Overview 16089089, Book One 16154625, Book Two 16056325, Book Three 16154645, Surrender Hours 16220170, USS-Surrender 16089115, Floor 13 16154654).

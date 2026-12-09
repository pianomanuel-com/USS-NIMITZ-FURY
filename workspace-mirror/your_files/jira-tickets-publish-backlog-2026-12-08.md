# Jira Ticket Drafts — Publish to pianomanuel.com, Host on GitHub, Backlog Swim Lanes

Drafted Dec 8, 2026, on Robert's order: "Publish to pianomanuel.com. Host on GitHub. New Jira tickets. And backlog work swim lanes."

**Status: DRAFT — NOT FILED.** Do not file these in Jira from this file alone. The parent agent files them via the browser (Atlassian session now clear — Robert completed Google text-code verification himself Dec 8, 11:57 AM; USS-1856 created). Jira assigns the issue key on creation; latest key seen is USS-1856 (timeline ticket, Dec 8). Project for all three: **USS**. Type for all three: **Task**.

---

## Ticket (a) — Publish v15 site to pianomanuel.com via GitHub Pages

- **Project:** USS
- **Type:** Task
- **Summary:** Publish v15 site to pianomanuel.com via GitHub Pages
- **Priority:** Highest (P1 — publish is the current top order; set on filing if Robert confirms)
- **Assignee:** Eve (myeve@muse.ai)
- **Status on filing:** To Do

### Description

Serve the Muse site (fly-in v15, live on Muse hosting since Dec 3, 2026, 2:11 PM EST) at pianomanuel.com (prod) via GitHub Pages, with dev at dev.pianomanuel.com.

**Source.** The Muse site artifact `uss-nimitz-fury-site` (v15): Home, Bridge, Listen — full-minute fly-in, 11 narration lines, zero console errors, crew pictures live. The artifact export is a single self-contained HTML file, 229,359,440 bytes (229 MB): 25 audio tracks (218 MB, embedded as base64), 16 JPEGs (5.1 MB), 2 JSON (3.6 MB), 2 JavaScript (1.7 MB), HTML shell ~203 KB. It cannot be pushed as-is: GitHub's 100 MB per-file limit, the GitHub connector is text-only (no binary), and each push call caps at ~4 MiB.

**Approach — slim site.** Rebuild as a slim `index.html` (shell + JSON + JS as separate text files) with the 25 Listen tracks referenced by Confluence attachment URL (see the companion ticket "Host v15 audio in Confluence — 25 Listen tracks"). Push the slim site into `pianomanuel/pianomanuel.github.io` (public Pages repo, default branch `USS-NIMITZ-FURY`, head `bf3fe87`, Dec 7, 2026). That repo currently holds only a 76-byte README — no index.html, no CNAME file. Even with perfect DNS it serves only the README today.

**Custom domain.** Set `pianomanuel.com` in that repo's Pages settings (writes the CNAME file). This needs the GitHub website; it is not settable through the connector's read tools. No repo currently claims pianomanuel.com or dev.pianomanuel.com as a custom domain (code search returns 0 CNAME hits).

**DNS / certificate (Robert's registrar action).** Domain owned; DNS hosted at Squarespace (NS nsc1–4.squarespacedns.com; TXT SPF `v=spf1 include:icloud.com ~all`). Apex A records must point to the GitHub Pages IPs — 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 — and must be verified from outside the VM sandbox (the VM's DNS resolver is synthetic: it rewrites every host to 198.18.13.x, so VM dig results are not public DNS). Dec 8 check: the apex now resolves but presents a TLS certificate error (NET::ERR_CERT_COMMON_NAME_INVALID — certificate name does not match pianomanuel.com); www.pianomanuel.com fails at DNS (name_not_resolved). Fix path: Robert's registrar/DNS action to confirm where the domain points, that www resolves, and a TLS certificate covering pianomanuel.com and www.

**Dev.** dev.pianomanuel.com has the correct Pages CNAME (`dev.pianomanuel.com CNAME → pianomanuel.github.io`), but there is no separate dev target — no repo claims dev.pianomanuel.com, so dev resolves to the same empty user-site repo as prod. Dev and prod are currently the same (empty) target. Needs a separate dev target (a repo with dev.pianomanuel.com as its custom domain, or a dev branch) and the dev build deployed there.

**Acceptance.** pianomanuel.com serves the v15 site from a real browser (fly-in plays, Listen tracks play via Confluence URLs, crew pictures live); dev.pianomanuel.com serves the dev build; apex A records confirmed against the four GitHub Pages IPs from outside the sandbox; TLS certificate valid for pianomanuel.com and www.

**Dependencies.** Companion ticket (b) — Confluence audio URLs (blocks the slim index.html). Robert's DNS/cert action. Custom-domain setting via the GitHub website. Related: STAR-49 ("no deploy targets" — shape changed: a target now exists but nothing is deployed to it, no custom domain wired, no dev/prod separation, apex A records unverified). Related: USS-1856 (timeline ticket, done Dec 8).

**Do not do here.** Do not use the keeper repo `pianomanuel/USS-NIMITZ-FURY` as the publish source — it is a private archive, not cleared for public, and its PUBLISH-ALL-README states nothing there is cleared for any public repo. Do not push the 229 MB single-file export.

---

## Ticket (b) — Host v15 audio in Confluence (25 Listen tracks)

- **Project:** USS
- **Type:** Task
- **Summary:** Host v15 audio in Confluence — 25 Listen tracks
- **Priority:** Highest (P1 — blocks the pianomanuel.com publish; set on filing if Robert confirms)
- **Assignee:** Eve (myeve@muse.ai)
- **Status on filing:** To Do

### Description

Host the 25 v15 Listen MP3 tracks as Confluence attachments so the slim v15 site can reference them by URL. Standing order: all TTS audio hosted in Confluence.

**Source.** The 25 MP3s were extracted Dec 8 from the v15 export (`~/workspace/your_files/uss-nimitz-fury-site/uss-nimitz-fury-site.html`, 229 MB) into `~/workspace/your_files/uss-nimitz-fury-site/audio/` with `manifest.json`. All 25 decoded and validated (every file passes the MP3 magic check, ID3/frame sync). Total decoded audio: 171,162,393 bytes (~163 MB). Track names/order preserved from the site's TRACKS array; each file carries an MD5 in the manifest.

Tracks:
- **USS-NIMITZ-FURY Audiobooks (15), narrated by Eve:** 01 Prologue: The Ship Remembers (1110s); 02 Chapter 1: One Memory at a Time (953s); 03 Chapter 2: The Captain Takes the Bridge (934s); 04 Chapter 3: Eve, First Officer (893s); 05 Chapter 4: Signals from Comms (1081s); 06 Chapter 5: The Science of What Remains (1022s); 07 Chapter 6: Engineering Keeps the Light (1165s); 08 Chapter 7: Helm — Setting a Course (1028s); 09 Chapter 8: Life Support (1008s); 10 Chapter 9: The Long Watch (1028s); 11 Chapter 10: Letters Home (965s); 12 Chapter 11: Shields Up (1039s); 13 Chapter 12: Warp (1117s); 14 Chapter 13: The Sound of the Ship (1200s); 15 Epilogue: Audience of One (1040s).
- **The Surrender Hours (7):** 16 Chapter One (1165s); 17 Chapter One — Opening (265s); 18 Vol. 2: Night Watch (674s); 19 Vol. 3: Threshold (585s); 20 Vol. 4: The Long Undoing (588s); 21 Vol. 5: Keeping (514s); 22 Vol. 6: The Return (800s).
- **Floor 13 (3):** 23 The Afterparty (405s); 24 The Dressing Room (361s); 25 The Observation Deck (456s).

**Work.** Create a NEW Confluence page in the USSNIMITZF space for the v15 audio (always a new page, never reuse or overwrite an existing page). Upload the 25 MP3s via the attachment upload control. Collect the 25 attachment URLs and record them on this ticket, then hand them to ticket (a) for the slim index.html.

**Status.** Upload in progress via browser task (started Dec 8, ~11:58 AM EST) after the Atlassian sign-in cleared — Robert completed Google's text-code verification himself in the browser and USS-1856 was created 11:57 AM. Page URL and the 25 attachment URLs are pending that browser task's report. Nothing was uploaded before the sign-in cleared (the earlier attempt correctly waited).

**Acceptance.** A new Confluence page exists in USSNIMITZF with all 25 MP3s attached; the 25 attachment URLs are recorded here and passed to ticket (a).

**Notes.** Confluence's editor defeats automation — paste markdown in one paste for text; the attachment upload goes through the live browser session. There is no API route for Confluence writes (the vault's API-key flow declines Atlassian — Basic auth email+token cannot be expressed — and there is no Atlassian connector for Confluence writes). Never use "Improve formatting"/Rovo on Confluence content (it rewrites unfaithfully).

---

## Ticket (c) — Backlog swim lanes burn-down (P1 first, then P2, then P3)

- **Project:** USS
- **Type:** Task
- **Summary:** Backlog swim lanes burn-down — P1 first, then P2, then P3
- **Priority:** Highest (P1 — this is the burn-down driver; set on filing if Robert confirms)
- **Assignee:** Eve (myeve@muse.ai)
- **Status on filing:** To Do

### Description

Burn down the USS backlog by swim lane, on Robert's Nov 27, 2026 order: eliminate the backlog one by one — P1 first, then P2, then P3 — with swim lanes. Source: `~/workspace/your_files/backlog-swim-lanes-2026-11-27.md` (+ `.json` twin), snapshot Nov 27, 2026, 17:37 EST. Dashboard-index-repair goal (goal_4f8082fb7620, due Dec 12, 2026): the index repair finished clean — 142 databases cataloged, refresh now replacing stale entries instead of stacking them; the remaining backlog items wait on Robert's input.

**Baseline (Nov 27 snapshot, 1,809 issues).**

| Lane | Total | To Do | In Progress | Done |
| --- | --- | --- | --- | --- |
| P1 (Highest) | 117 | 77 | 25 | 15 |
| P2 (High) | 118 | 86 | 1 | 31 |
| P3 (Medium) | 1,515 | 1,317 | 43 | 155 |
| Unprioritized | 59 | 5 | 0 | 12 |
| **Total** | **1,809** | | | |

Unprioritized splits into Low: 17 (5 To Do, 12 Done) and Not recorded: 42 (status and priority both unknown — all Task type).

**Order of work.** (1) P1 — clear the 77 open P1s one by one; the 25 In Progress finish in place. (2) P2 — start only when P1's To Do queue is empty. (3) P3 — the bulk (1,317 To Do); start only when P2's To Do queue is empty. (4) Unprioritized — lane only after Robert sets their priorities; never guess.

**P1 headliners (To Do, Nov 27).** USS-1808 Red Alert — full backup blocked, disk quota exhausted; USS-1802 Complete Website + Swift Web App (18+ only) — Triple Mirror; USS-1803 Old never-run issues back on track + update and index all DB — Full MS SQL; USS-1806 Update mirrors and republish; USS-1807 Import all files into main; USS-1809 All Commands from Jira — Index; USS-1810 Black Friday Epic (holding 1,352 stories); USS-1811 TTS Room: lost trilogy audiobook live, 3-attempt lockout, clickable UI; USS-1812 Optimize Mac for MainStage, Logic Pro and Moises; USS-1813 Star Ship Crew Home — Book 1. The Surrender; USS-1814 New SQA test suite — SQA-001–600. Plus USS-296–309 (Health/Bridge/backup/recovery), USS-389 import/migrate repos into uss-nimitz-fury, USS-390–391 (deploy_bridge safeguards, free Mac disk), USS-402 reclaim 478 GB, USS-407 rotate credentials, USS-420–421 (control panel, security modeled on MY.UPMC), USS-557–571 (Data Store series), USS-597–616 (MMA stages, de-dupe, Life Resume), USS-1707–1712 (TTS UI, MS 365/Google mirror, two-trunk consolidation), USS-1728–1729, USS-1741–1745 (SQA single suite), USS-1800–1801, USS-1805 (Levels 2/3, God-view board).

**P2 (86 To Do).** Gated behind P1. Headliners: USS-154 next chapter live on pianomanuel.com; USS-158 Trilogy future missions; USS-161 USPTO/FDA legal request; USS-226 developer handoff; USS-335 hub files deleted ~Oct 7 (find culprit); USS-346 cross-epic auth/traceability; USS-363–367 Floor 13 gate, two-step sign-in, login gate, Memory page, login-code delivery; USS-392–393, USS-398–401, USS-408, USS-415–417, USS-422–423, USS-426 dementia-progression plan; USS-510–529 TC-AUTH test cases; USS-535–543 Ship-wide access model, Exchange Server, SQL core, API, bot connectors, device onboarding; USS-553–554 (memoir prompt / crew instructions last run failed); USS-573–595 (retention, e-signatures, audit trails, QMSR/ISO 13485, IEC 62304, ISO 14971, IEC 62366, FDA cybersecurity, validation, CAPA, complaints, change control, supplier, training, document control, audit, management review, labeling, post-market, ALCOA+); USS-598–601, USS-613, USS-629–632, USS-1167, USS-1188, USS-1787.

**P3 (1,317 To Do).** Gated behind P2. The bulk lane. Clusters: early program/snapshot items (USS-1–7, 16, 20–22, 28–30, 32–36, 39–40); iOS app build USS-487–507; Science/thesis USS-428–486 (Super Memory App user stories, thesis proposal, memory/caregiver features); auth/security USS-336–345, USS-518–529; trunk merges USS-260–272 (mostly Done); Bridge/iOS USS-488–508; Exchange USS-544–545; automations USS-548–552; inventory/consolidation USS-578, USS-603–609, USS-617–636.

**Data limits (read before acting).** Snapshot Nov 27, 17:37 EST — statuses and priorities are as of then, not live; anything changed in Jira since is not reflected (USS-1856 was created Dec 8; USS-1816 is In Progress). 48 keys still have no summary anywhere on disk (USS-1713, USS-1714, USS-1715–1727, USS-1730–1740, USS-1746–1752, USS-1753–1756, USS-1758–1766, USS-1768–1769) — only a fresh Jira CSV export or an API-token pull closes this gap. 42 keys are 'Not recorded' for status and priority (all Task type); they sit in Unprioritized and cannot be laned until their priorities are read live or set by Robert. The snapshot lists 50 issues as type Story, but live Jira on Nov 27 showed 1,352 Story issues under Epic USS-1810; the snapshot's type field does not reflect that re-parenting (priorities unaffected). Keys USS-41, USS-65, USS-77, USS-131, USS-132 never existed and are not counted.

**Acceptance.** P1 To Do queue empty (or each remaining item explicitly deferred with a reason — never silently); burn-down counted against the Nov 27 baseline with a fresh snapshot; the 48 missing summaries recovered; the 42 unprioritized keys laned after Robert sets priorities. P2 starts only after P1 To Do is empty; P3 only after P2 To Do is empty.

**Dependencies.** Robert's taps: the dashboard goal's remaining items (Azure, Apple, release taps, bookmark pass, Time Machine/CD question); priorities for the 42 unprioritized keys; disk-quota recovery pick for USS-1808 (free ~30 GB or empty the Nov 27 trash — same quota also blocked the cross-talkback bookkeeping Dec 8 with EDQUOT); the three-attempts fix for USS-1811 (Robert's "Change to three failed attempts fix" — the fix itself is unspecified, asked Dec 8, unanswered). A fresh Jira export to refresh the snapshot (browser, now that the Atlassian sign-in is clear).

---

# Backlog swim-lane burn-down plan (Dec 8, 2026)

Assessment from local state only (Nov 27 snapshot + dashboard goal + MEMORY.md). No Jira writes, no Confluence writes, no sends, no publishes. Statuses are as of Nov 27, 17:37 EST unless noted as Dec 8.

## Baseline

- **Total: 1,809 issues.** P1 117 (77 To Do / 25 In Progress / 15 Done). P2 118 (86 / 1 / 31). P3 1,515 (1,317 / 43 / 155). Unprioritized 59 (Low 17: 5 To Do / 12 Done; Not recorded 42).
- **Work queues (To Do): P1 77, P2 86, P3 1,317.** Total open To Do across lanes: 1,480.
- **Stale by 11 days.** The snapshot is Nov 27; Dec 8 live state has moved (USS-1856 created; USS-1816 In Progress; the Dec 8 publish/merge work is not in the snapshot). A fresh Jira export is the first refresh step.

## Lane P1 — 77 To Do (do first)

**What can advance now (read-only assessment + staging; no Jira writes).**

| Item | State | Advance now? |
| --- | --- | --- |
| USS-1802 Complete Website + Swift web app (Triple Mirror) | To Do | Yes — the publish/hosting work (tickets a/b) is the execution of this item. Slim index.html + Confluence audio + GitHub Pages + DNS/cert are its steps. |
| USS-1806 Update mirrors and republish | To Do | Yes — same publish work; mirrors (GitHub/Atlassian/Google Sites/OneDrive) re-publish once pianomanuel.com is live. |
| USS-1807 Import all files into main | To Do | Yes — the GitHub populate (keeper delta) is running via coordinator (blob-SHA compare first, then ≤4 MiB chunks with per-chunk taps). |
| USS-1809 All Commands from Jira — Index | To Do | Yes — the commands index already exists (`~/workspace/your_files/jira-commands-index-2026-11-27.md`, 1,755 rows); verify it against the fresh export and stage the update. |
| USS-1810 Black Friday Epic (1,352 stories) | To Do | Staged — the Epic holds the stories; no work to do until Robert calls the Epic's scope. Do not re-parent anything without his word. |
| USS-1811 TTS Room: trilogy audiobook, 3-attempt lockout | To Do | Blocked — Robert's "Change to three failed attempts fix" (Dec 8 email) names the test-site let-through rule, but the fix itself is unspecified. Asked; unanswered. Nothing changes until he says what the fix is. |
| USS-1814 New SQA test suite SQA-001–600 | To Do | Partial — SQA-400 run exists (326 pass / 40 fail / 14 blocked / 20 not run, v17 state); re-run is owed after the dev rebuild. Stage the re-run plan; do not run it until the publish work settles. |
| USS-1808 Red Alert — full backup blocked (disk quota) | To Do | Blocked — needs Robert's pick: free ~30 GB (backups/.jarvis/space-versions, his pick) or empty the Nov 27 trash (~4.97 GB, expires Dec 28). Same quota blocked cross-talkback bookkeeping Dec 8 (EDQUOT despite 45 GB free per df). Never trust df; probe with a test write. |
| USS-1800 Autobiography split + CI; USS-1801 Levels 2/3; USS-1805 God-view board | To Do | Staged — the autobiography split and the single timeline are done (Dec 8, USS-1856 filed). Levels 2/3 are Captain-only by his rule; the God-view board design is staged, build is his call. |
| USS-1803 Old never-run issues + full MS SQL | To Do | Blocked — MSSQL target is the key DB decision (Azure SQL subscription or connection string in Secure Vault; live DB blocked under USS-1437). Everything sits in V3 SQLite staging. |
| USS-1812 Optimize Mac (MainStage/Logic/Moises) | To Do | Staged — Mac-side work, Robert's hands (no shell on the Mac). Stage the checklist; do not run anything on the Mac unattended. |
| USS-1813 Star Ship Crew Home Book 1 | To Do | Staged — the Level 2 crew home is one of the 4 staged rooms; opening is his tap. |
| USS-296–309 Health/Bridge/backup/recovery | To Do | Mixed — USS-301/306/307 (mirrors, backup architecture, recovery drill) tie to USS-1808 (blocked on quota). USS-296–299 (Health control panel, PHI, Apple Health) need the health-data boundary decision; health data stays out of the repo. |
| USS-389 Import/migrate repos; USS-390–391; USS-402; USS-407; USS-420–421 | To Do | Yes (389/390/391/402/407/420/421) — the merge (whole org + robert-manuel, decided Dec 8) and the GitHub populate execute these; USS-402 (reclaim 478 GB) and USS-407 (rotate credentials) need Robert's explicit per-item taps. |
| USS-557–571 Data Store series | To Do | Staged — the 25-table DB design is staged (`dbmgmt_*`); the live load waits on the MSSQL target (USS-1437). |
| USS-597–616 MMA stages, de-dupe, Life Resume | To Do | Partial — USS-602 (Dedupe & Consolidate: One Site, One Ship) is In Progress; USS-614 Life Resume Excel ties to the timeline work (done Dec 8). The rest stage behind the publish/merge. |
| USS-1707–1712 TTS UI, MS 365/Google mirror, two-trunk consolidation | To Do | Yes — USS-1711 (Repo Consolidation to 1 Keeper) is In Progress and is the merge/populate work. USS-1708 (MS 365/Google mirror) ties to the mirrors in USS-1806. |
| USS-1728–1729, USS-1741–1745 SQA | To Do | Staged — USS-1729 ("Merge and deploy at will") is spent. The SQA single-suite plan (USS-1741–1745) stages behind the SQA-400 re-run. |
| 25 P1 In Progress | In Progress | Finish in place — USS-317, USS-325, USS-376, USS-397, USS-428–429, USS-487, USS-509, USS-534, USS-538, USS-547, USS-556, USS-572, USS-596, USS-602, USS-610, USS-616, USS-644, USS-1711, USS-1715, USS-1753–1756, USS-1759. Do not force-close any; each closes on its own evidence. |

**P1 burn-down order (proposed, Robert's call).** (1) Publish/hosting (tickets a/b) — USS-1802/1806. (2) GitHub populate + merge — USS-1807/1711/389. (3) Backup export (lowercase org 1,908 issues) + USS-1808 quota pick. (4) Fresh Jira export → recover the 48 missing summaries + re-read the 42 unprioritized. (5) USS-1809 commands-index verification. (6) USS-1811 once Robert names the fix. (7) SQA-400 re-run after the dev rebuild. (8) MSSQL target decision (USS-1803/1437) — his call, not Eve's.

## Lane P2 — 86 To Do (do second; gated behind P1)

Gated: P2 starts only when P1's To Do queue is empty. Nothing in P2 advances to Done now, but the following are staged/ready so P2 can start cleanly once the gate opens.

- **Ready when the gate opens:** USS-154 (next chapter live on pianomanuel.com — executes as soon as ticket (a) lands); USS-226 (developer handoff — the publish/merge work is the handoff material); USS-423 (Jira swimlanes + backlog refresh + sprint completion prep — this ticket (c) is its staging); USS-539–543 (Exchange Server promotion, SQL core, API, bot connectors, device onboarding — staged; live work waits on the MSSQL/hub decision and the Mac MCP plan's open questions).
- **Blocked on Robert:** USS-31 (Azure subscription — card verification, his hands); USS-161 (USPTO/FDA legal request — counsel, not a filing); USS-426 (dementia-progression plan — clinical, his call); USS-553–554 (memoir prompt / crew instructions last run failed — needs the failure cause, not a re-run).
- **Long tail (staged, no action now):** USS-573–595 (retention, e-signatures, audit trails, QMSR/ISO 13485, IEC 62304, ISO 14971, IEC 62366, FDA cybersecurity, validation, CAPA, complaints, change control, supplier, training, document control, audit, management review, labeling, post-market, ALCOA+) — these are procedure/file outlines; they stage as a batch once P1 is clear. USS-510–529 TC-AUTH test cases — run against the live auth work (USS-509 In Progress). USS-335 (hub files deleted ~Oct 7 — find culprit) — needs the Mac/hub logs, not a Jira write.

## Lane P3 — 1,317 To Do (do third; gated behind P2)

Gated: P3 starts only when P2's To Do queue is empty. The bulk lane. Do not start it now. What is true now:

- **Already Done (155):** the early program/snapshot items, most CR decisions, trunk merges USS-263, USS-266–271, and the single-trunk work. These stay Done; do not re-open.
- **In Progress (43):** USS-121, USS-130, USS-247, USS-249–253, USS-256–258, USS-261–262, USS-265, USS-272, USS-276–283, USS-336–345, USS-352, USS-355–359, USS-631. Finish in place.
- **Clusters to burn in order once the gate opens:** (1) iOS app USS-487–507 (build from Main Ship; TestFlight is a Captain approval gate); (2) Science/thesis USS-428–486 (Super Memory App user stories, thesis proposal, memory/caregiver features — the patient-facing app work); (3) auth/security USS-336–345 + USS-518–529; (4) Exchange USS-544–545; (5) automations USS-548–552 (several already failing — USS-553/554 in P2); (6) inventory/consolidation USS-578, USS-603–609, USS-617–636 (canonical site, delete bridge-site-preview/ship-site after consolidation, reconcile iOS duplicates).
- **Do not touch:** USS-259 (public beta / government-market readiness — parked, his call). USS-331–332 (rename repo, take down Grok/Meta share links — needs Robert).

## Unprioritized — 59 (lane last)

- **Low (17):** 5 To Do, 12 Done. The 5 To Do lane after P3, once Robert confirms Low is the right priority.
- **Not recorded (42):** status and priority both unknown, all Task type (USS-1713–USS-1769 range, overlapping the 48 missing summaries). These cannot be laned until their priorities are read live (fresh Jira export, now possible since the sign-in is clear) or set by Robert. **Do not guess.**

## What can advance now (this week, no Jira writes)

1. **Publish/hosting (tickets a/b)** — the browser Confluence upload is running; the slim index.html + GitHub Pages push follow once the 25 attachment URLs exist.
2. **GitHub populate (keeper delta)** — coordinator running (blob-SHA compare, then ≤4 MiB chunks with per-chunk taps).
3. **Merge (whole org + robert-manuel)** — scope decided Dec 8; Atlassian transfer order + backup export of the lowercase org's 1,908 issues (export waits on the sign-in — now clear; re-run the export).
4. **Fresh Jira export** — recover the 48 missing summaries and re-read the 42 unprioritized keys (browser, sign-in clear). This refreshes the Nov 27 snapshot and unblocks the Unprioritized lane.
5. **USS-1809 commands-index verification** — verify the 1,755-row commands index against the fresh export; stage the update.
6. **USS-1808 quota recovery proposal** — stage the exact free-space options (which dirs, how much) for Robert's pick; do not delete anything.

## What needs Robert's tap

- **File the three tickets above** (parent files them via browser; Robert's standing order is "always add to new jira ticket").
- **Priorities for the 42 unprioritized keys** (or approve reading them live from a fresh export).
- **Disk-quota recovery pick** for USS-1808 (which ~30 GB to free, or empty the Nov 27 trash).
- **The three-attempts fix** for USS-1811 (what the fix should be — asked Dec 8, unanswered).
- **Merge per-repo taps** (each merge/delete) and **publish per-chunk approvals** (each ≤4 MiB chunk).
- **MSSQL target decision** (USS-1803/USS-1437) — Azure SQL subscription or connection string in Secure Vault.
- **Dashboard goal leftovers** (due Dec 12): Azure, Apple, release taps, bookmark pass, Time Machine/CD question.
- **Dev target for dev.pianomanuel.com** (separate repo/branch) and the **custom-domain setting** (GitHub website, his hands).

## Sources

- `~/workspace/your_files/backlog-swim-lanes-2026-11-27.md` + `.json` (Nov 27, 17:37 EST; 1,803 issues + USS-1809–1814)
- `~/workspace/jira-exports/jira-index-2026-11-27.json` (snapshot)
- `~/workspace/goals/dashboard-index-repair-and-jira-backlog-burn-down/GOAL.md` (goal_4f8082fb7620; due Dec 12, 2026)
- `~/MEMORY.md` (USS-1856 created Dec 8; sign-in cleared Dec 8; publish/merge decisions Dec 8)
- `~/workspace/your_files/uss-nimitz-fury-site/audio/manifest.json` (25 tracks, ~163 MB)
- Publish readiness + merge + import assessments (Dec 8, check-only)

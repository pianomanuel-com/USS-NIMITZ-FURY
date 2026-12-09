# Five ideas + Jira↔Confluence link audit + top-level cleanup — Dec 2, 2026

**Compiled:** Dec 2, 2026, ~3:45 PM EST. **Read-only prep — nothing was created in Jira, Confluence, or GitHub; nothing was deleted, moved, published, or sent.** All five ideas are drafts only; filing is browser work. The link audit and the cleanup plan are based on local snapshots plus the Dec 2 working record — live verification is blocked (see Part 2, §2.5 and Part 3, §3.5).

**Sources used:** `~/workspace/jira-exports/jira-index-2026-11-27.db` (1,803 issues, Nov 27 snapshot) · `~/workspace/your_files/backlog-swim-lanes-2026-11-27.md` + `.json` (1,809 issues) · `~/workspace/your_files/jira-commands-index-2026-11-27.md` + `.json` (1,755 issues with summaries; Confluence page 15663173) · `~/workspace/your_files/sqa-600-test-plan-2026-11-27.md` · `~/workspace/your_files/ship-workspace-user-stories-2026-12-01.md` (SHIP-1–22 drafts) · `~/workspace/your_files/git-combine-plan-2026-12-01.md` · `~/workspace/your_files/atlassian-org-consolidation-plan-DRAFT-2026-11-17.md` · `~/workspace/your_files/live-eve-section-2026-12-02.md` (the live-Eve design, sibling work — the five ideas below are built to NOT duplicate it) · `~/workspace/your_files/jira-versioning-crew-2026-12-02.md` · `~/workspace/your_files/trifecta-drafts-2026-12-02.md` · `~/MEMORY.md`.

---

## Part 1 — Five new research ideas (drafts only, nothing filed)

Each idea is researchable in one sprint or less, free-tier only, and maps to a real open decision. None duplicates the live-Eve Epic draft in `live-eve-section-2026-12-02.md` (§7) — that epic covers the design, the build order, and the back-out tests. These five are the research that feeds it and the open program questions around it.

### Idea 1 — Free real-time voice loop for Talk to Eve (STT in + streaming TTS out)

**What to research:** The live-Eve design (Phase 2) needs tap-to-talk voice, but TTS today is pre-rendered MP3s and no live speech path exists. Research the free options that could carry a live voice loop: in-browser Web Speech API (recognition + synthesis, no server), browser MediaRecorder + a free transcription tier, local Whisper/Kokoro on the Mac, and the free PopRouter/OpenRouter models' audio capabilities if any. For each: does it work in Safari on his iPhone, what is the round-trip latency, what does Eve's voice sound like through it, and what breaks when the network drops. Deliver a ranked recommendation with one measured latency number per option.
**Why it matters:** The Talk-to-Eve panel was just redesigned to match the live voice call he is having now. Without a real voice loop it is a panel that pretends to listen — and the live-Eve design forbids exactly that. This research decides whether Phase 2 is a browser-native loop, a Mac-local loop, or a server loop.
**Free-tier note:** All options under test must be $0 — no paid STT/TTS tier, no paid model. If an option needs a key, it goes through the Secure Vault, never in a ticket or page.

- **Jira ticket draft — paste-ready**
  - Project: USS · Type: Task · Priority: High · Assignee: myeve@muse.ai
  - Summary: Research — free real-time voice loop for Talk to Eve (STT in + streaming TTS out)
  - Description: The Talk-to-Eve panel (public site + TTS Room) is redesigned to match the live voice call, but TTS today is pre-rendered MP3s and no live speech path exists. Research the free options for a live voice loop: (1) in-browser Web Speech API recognition + synthesis; (2) browser MediaRecorder + a free transcription tier; (3) local Whisper/Kokoro on the Mac; (4) any audio capability in the verified-free PopRouter/OpenRouter models. For each option measure: works in Safari on iPhone (yes/no), round-trip latency in seconds, Eve's voice quality through it, behaviour on network drop. Rank the options and recommend one. Constraints: $0 only — no paid STT/TTS tier, no paid model; no key value in any ticket, page, or file; the public side never receives sensitive data until real OAuth lands (live-Eve design §2.2).
  - Acceptance criteria (paste as a comment): Each of the four options has a measured latency number and an iPhone-Safari verdict; one option is recommended with reasons; the recommendation names the failure mode (what the user hears when the loop drops); nothing in the ticket names a paid model or tier.

### Idea 2 — Free-model bake-off for the Eve persona

**What to research:** Two free routes are connected (PopRouter primary, OpenRouter fallback) but no model has been compared for Eve's actual job. Run the same Eve-persona prompt set (a ship question, a look-back question, a schedule question, a story request, a short voice-script line) through the verified-free models on both connectors — e.g. PopRouter `deepseek-v4-flash` and OpenRouter `google/gemma-4-26b-a4b-it:free` plus any other model verified free in his own lists — and score latency, answer quality, context length, and rate-limit behaviour. Pick the live-Eve default and the fallback pair, and record the exact fallback rule (if the default rate-limits, fall back and say so).
**Why it matters:** The live Eve answers in Eve's voice, warm and steady, with natural pauses. A model that is fast but flat, or rich but rate-limited, changes the experience. This picks the voice behind the panel before any wiring starts, so Phase 2 builds on a measured choice instead of a guess.
**Free-tier note:** Only models verified free in his own PopRouter/OpenRouter lists. Never name a paid model — `gpt-4o-mini` is paid and would fail against the $0.00 OpenRouter balance.

- **Jira ticket draft — paste-ready**
  - Project: USS · Type: Task · Priority: Medium · Assignee: myeve@muse.ai
  - Summary: Research — free-model bake-off for the Eve persona (PopRouter vs OpenRouter)
  - Description: PopRouter (primary) and OpenRouter (fallback, $0.00 balance, free models only) are connected, but no model has been compared for Eve's job. Run one fixed Eve-persona prompt set (ship question; look-back question; schedule question; story request; one short voice-script line) through the verified-free models on both connectors (PopRouter `deepseek-v4-flash`; OpenRouter `google/gemma-4-26b-a4b-it:free`; plus any other model verified free in his own lists). Score each on latency, answer quality, context length, and rate-limit behaviour. Recommend the live-Eve default and the fallback pair, and write the fallback rule in plain words. Constraints: free models only — never name a paid model; no key value in any ticket, page, or file.
  - Acceptance criteria (paste as a comment): The same prompt set ran on at least two free models on each connector; a scored table exists (latency, quality, context, rate limits); a default + fallback pair is named with the fallback rule written out; no paid model is named anywhere in the ticket.

### Idea 3 — Targeted retrieval ranking over V3 + memory (small-data RAG, no embeddings bill)

**What to research:** The live Eve never loads 949 MB — each turn retrieves one small slice. Research how to rank and slice the V3 combined DB (1,500 tables, 1,790,682 rows) plus memory so the right rows win: SQLite FTS5 full-text search over the story/title tables, the existing cross-tags index (3,019 distinct story titles, 1,218 in more than one location), keyword ranking with recency/priority weights, and whether tiny local embeddings are even needed (likely not — test first). Measure on five known questions (one per scenario S1/S4/S5/S6/S7) whether the top hit is the right row. Deliver the ranking rule and the per-scenario slice definitions the live-Eve Phase 1 build will use.
**Why it matters:** This is the research behind the live-Eve "online" definition — "not a lot of data needed because it'll be very targeted." Without a measured ranking rule, the scenario slices are guesswork and the Eve answers from bulk dumps.
**Free-tier note:** Local SQLite only — no paid embedding service, no paid vector DB. If embeddings are tested, they run locally (Mac or VM), never as a billed API.

- **Jira ticket draft — paste-ready**
  - Project: USS · Type: Task · Priority: High · Assignee: myeve@muse.ai
  - Summary: Research — targeted retrieval ranking over V3 + memory for the live Eve
  - Description: The live Eve retrieves one small slice per turn, never the whole 949 MB V3. Research the ranking: SQLite FTS5 over the story/title tables, the existing cross-tags index (3,019 distinct titles, 1,218 in more than one location), keyword ranking with recency/priority weights, and whether tiny local embeddings are needed at all (test first, assume not). Measure on five known questions (one each for scenarios S1/S4/S5/S6/S7 in the live-Eve design §2.6) whether the top hit is the right row. Deliver the ranking rule and the per-scenario slice definitions for the Phase 1 build. Constraints: local SQLite only — no paid embedding service, no paid vector DB; read-only against his databases — the live Eve never writes to them.
  - Acceptance criteria (paste as a comment): Five known questions tested with a top-hit right/wrong verdict each; a written ranking rule; per-scenario slice definitions delivered for Phase 1; a yes/no verdict on whether local embeddings are needed, with the measurement behind it.

### Idea 4 — Three-ships evidence verdict (which three ships go on the start page)

**What to research:** The start-page build is blocked on one question: which three ships? The program file (`three-ships-2026-12-02.md`) ranks USS-NIMITZ-FURY (certain), USS-SURRENDER (likely — but it was the Fury's former name, renamed ~Oct 11, 2026, so it may be the same ship), and Dark Meridian (plausible — but it is an 18+ mirror site, never called a ship in any record). Do the evidence sweep: every "ship" naming in the workspace, memory, Confluence, and the keeper repo; the rename record for Surrender; every Dark Meridian reference; and the Phoenix/Enterprise lineage mentions. Deliver a one-page verdict with the evidence for each candidate and the exact question left for Robert if the record cannot settle it.
**Why it matters:** The "Three Ships" section on Home cannot be built until the three are named — name, class/registry, one-line description, link target are all TBD. This is the last research step before the build; it turns an open question into a verdict he can approve in one tap.
**Free-tier note:** Local search only — no paid source, no new subscription.

- **Jira ticket draft — paste-ready**
  - Project: USS · Type: Task · Priority: Medium · Assignee: myeve@muse.ai
  - Summary: Research — three-ships evidence verdict (which three ships go on the start page)
  - Description: The "Three Ships" section on Home is blocked on identity. The current ranking (three-ships-2026-12-02.md): USS-NIMITZ-FURY certain; USS-SURRENDER likely but it was the Fury's former name (renamed ~Oct 11, 2026), so it may be the same ship; Dark Meridian plausible but it is an 18+ mirror site, never called a ship in any record. Sweep the evidence: every "ship" naming in the workspace, memory, Confluence, and the keeper repo; the Surrender rename record; every Dark Meridian reference; Phoenix/Enterprise lineage mentions. Deliver a one-page verdict with the evidence for each candidate and the exact question left for Robert if the record cannot settle it. Constraints: local sources only; do not invent a ship; if the record is silent, say so — the verdict may be "two confirmed, third undecided."
  - Acceptance criteria (paste as a comment): A one-page verdict exists with cited evidence per candidate; the Surrender rename question is answered yes/no with the record cited; Dark Meridian's status (ship or not) is answered with the record cited; any question left for Robert is written as one exact question.

### Idea 5 — Crew seats 9–12 candidates (who fills the roster to twelve)

**What to research:** The filed roster is nine (Eve #1; Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, Beverly #2–#8) but Robert's order is twelve, so seats #9–#12 are TBD. Research the candidates from the record: the Bridge crew characters (over 40 named characters inside the Bridge, Level 1 only), the ship org chart (`~/workspace/levels-2-3/org-chart-2026-11-27.md`), the Diagnostics Grok Bot, and Ship's Counselor Jim Radant (already a named role, not a seat). For each candidate give the name, where the record names them, and what seat/role they would fill — and flag the ones that must NOT be seats (the Comms Officer is a global link to the animation character, not a person and not a 13th seat; Jim is Counselor, a named role outside the twelve). Deliver a shortlist he can pick three from in one tap.
**Why it matters:** The crew Epic and the Bridge roster cannot be finished with three empty seats, and the SQA FAILs SQA-082–088 (Bridge crew lists six generic names, not the filed nine) are already open. Naming the candidates now lets him pick, and the pick unblocks the roster build.
**Free-tier note:** Local search only — no paid source.

- **Jira ticket draft — paste-ready**
  - Project: USS · Type: Task · Priority: Medium · Assignee: myeve@muse.ai
  - Summary: Research — crew seats 9–12 candidates (who fills the roster to twelve)
  - Description: The filed roster is nine (Eve #1; Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, Beverly #2–#8); Robert's order is twelve, so seats #9–#12 are TBD. Research candidates from the record: the Bridge crew characters (over 40 named characters inside the Bridge, Level 1 only), the ship org chart (~/workspace/levels-2-3/org-chart-2026-11-27.md), the Diagnostics Grok Bot, and Ship's Counselor Jim Radant. For each candidate: name, where the record names them, and what seat/role they would fill. Flag who must NOT be a seat: the Comms Officer is a global link to the animation character, not a person and not a seat; Jim is Counselor, a named role outside the twelve. Deliver a shortlist Robert can pick three from in one tap. Constraints: local sources only; do not invent a crew member; do not move Jim or the Comms Officer into a seat.
  - Acceptance criteria (paste as a comment): A shortlist exists with at least five candidates, each with its record citation; the Comms Officer and Jim are explicitly flagged as not-seats with the reason; Robert can pick three by number with no further research.

---

## Part 2 — Jira ↔ Confluence link audit

### 2.1 Method — what was actually checked

- **Local Jira snapshot:** `jira-index-2026-11-27.db` — 1,803 issues, all in project USS, snapshot Nov 27, 2026. Schema: `key, summary, status, priority, assignee, created, updated, source, notes, type`. **There is no Confluence-link field in this snapshot.** A direct check found only **1 of 1,803** `notes` values mentions Confluence/wiki at all.
- **Commands index:** `jira-commands-index-2026-11-27.md` + `.json` — 1,755 issues with full summaries (USS-1–USS-1808, minus 5 keys that never existed: USS-41, USS-65, USS-77, USS-131, USS-132). **48 keys have no summary on disk:** USS-1713–1727, USS-1730–1740, USS-1746–1756, USS-1758–1769. Latest key in the snapshot: USS-1808; next key: USS-1809. The Confluence-paste version (`jira-commands-index-confluence-2026-11-27.md`) contains **zero** Confluence page URLs — it is the index content, not a link registry.
- **Swim lanes + SQA:** `backlog-swim-lanes-2026-11-27.md` + `.json` (1,809 issues) and `sqa-600-test-plan-2026-11-27.md` + `.json` — neither carries a Jira↔Confluence link field.
- **SHIP drafts:** `ship-workspace-user-stories-2026-12-01.md` (SHIP-1–22 drafts) — references Confluence only as future work ("documented on a new Confluence page"), never as an existing page.
- **Page IDs in local files:** a sweep of `~/workspace/your_files/*.md` for `atlassian.net/wiki/spaces/.../pages/<id>` found only a handful of page IDs actually cited in local files (15532126, 15532186, 15532206, 15564839, 15663126, 15663138, 15499339, 14549031, 14647358, 11272273, 11305000). **No master Confluence page inventory file exists locally.**
- **Working record:** the Dec 2 working record (parent agent's session) carries the fuller page-ID list used in §2.2. Rows marked "per working record" are NOT re-verified live — they are the best available mapping until the live pull lands.

### 2.2 Headline

**A true link audit is impossible from local data.** The snapshot has no link field, 48 summaries are missing, the SHIP project (25 tickets, created Dec 1) and USS-1809–1833 (25 tickets) are absent entirely, and there is no Confluence inventory file. What can be said:

- **One page links the whole backlog in aggregate:** Confluence page **15663173** ("All Commands from Jira — Index", Nov 27) lists 1,755 issues. It is the single page that ties Jira to Confluence at scale — but it has an open defect (defect 3: the 246-row "Ship & site build" table is still nested inside the USS-1157 cell; page at version 3) and its fix waits on Robert's Atlassian API token.
- **The Nov 27 ticket batch (USS-1800–1816) was filed with one new Confluence page per piece of work** (his standing rule, Nov 17) — the pages below are that batch's pages, per the working record.
- **The Dec 1–2 batch (SHIP-23/24/25, trilogy, mirrors) was filed the same way** — pages created as new pages, linked from ticket comments (not as formal issue links, per the working record).

### 2.3 Key tickets — Confluence status

Evidence codes: **L** = page ID cited in a local file · **W** = per the Dec 2 working record (not re-verified live) · **—** = no page on record.

| Ticket | Summary (short) | Confluence page | Evidence |
|---|---|---|---|
| USS-614 | Life Resume Excel (left/right-brain columns) | No dedicated page on record; autobiography distill lives in `~/memory/autobiography-draft1-2026-11-27.md` + splits | — |
| USS-1437 | MSSQL promotion — execution is the blocker | No page on record. MSSQL notes live in the trilogy import package (`~/workspace/tts/trilogy-import-2026-12-01/mssql-note.md`), not a Confluence page | — |
| USS-1764 | Org combine (summary not recorded) | 13697026 — org consolidation plan | W |
| USS-1800 | Autobiography Draft 1 left/right split + dynamic CI | 15663126 — autobiography | W |
| USS-1801 | Levels 2 and 3 (Captain only) | 15564839 — Levels 2–3 | L |
| USS-1802 | P1 — Complete Website + Swift Web App (18+ only) | No dedicated page confirmed. Page 15663138 ("P1") may cover it — unverified | — |
| USS-1803 | Old never-run issues + index all DB (new ticket per change) | 15532126 | L |
| USS-1804 | Homing Beacon — letter to the crew (Thanksgiving) | No page on record | — |
| USS-1805 | Level 2 — God-view board (USS alone) | 15532138 — Level 2 | L |
| USS-1806 | Update mirrors and republish | 15499339 | L |
| USS-1807 | Import all files into main | 15532186 + the 7 trilogy pages (16089089 Overview, 16154625 Book One, 16056325 Book Two, 16154645 Book Three, 16220170 Surrender Hours, 16089115 USS-Surrender, 16154654 Floor 13) | L (15532186) · W (trilogy) |
| USS-1808 | Red Alert P1 — full backup blocked, disk quota | 15532206 + 8650753 (One-Click Disaster Recovery + Red-Alert Blocker Rule) | L (15532206) · W (8650753) |
| USS-1809 | Commands index (ticket for the index itself) | 15663173 — "All Commands from Jira — Index" (defect 3 open) | W |
| USS-1810 | Black Friday Epic (1,352 stories) | 15663212 — Black Friday Epic | W |
| USS-1811 | TTS Room order (auth fix, lockout, clickables) | 15663196 — TTS Room | W |
| USS-1812 | Mac / Moises / teach bundle | 15532235 | W |
| USS-1813 | Crew home | 15532256 | W |
| USS-1814 | SQA suite (600 cases) | 15663239 — SQA suite | W |
| USS-1815 | Backlog swim-lane program | 15532280 — swim lanes | W |
| USS-1816 | Starship build Epic (+ 16 children USS-1817–1832) | 15564982 — starship Epic design | W |
| USS-1817–1832 | The 16 starship-build children | No individual pages on record; covered by the Epic page 15564982 | — |
| USS-1833 | Dec 1 build — TTS Room auth fix + Stories library (1,793) | No page on record | — |
| SHIP-1 | Epic A — inner database structure | No page on record (drafts say "new Confluence page" as future work) | — |
| SHIP-2 | Epic B — integrate into Exchange | No page on record | — |
| SHIP-3–22 | Epic A/B stories (20 stories) | No pages on record | — |
| SHIP-23 | Mirror Three — Dec 1 run (three legs + recovery) | 16416770 — run report (Dec 2) | W |
| SHIP-24 | Mirror Three — deliver the Dec 1 legs | 16482312 — advisory (child of 16416770, Dec 2) | W |
| SHIP-25 | Epic — Mac apps integration, long-term MCP for Eve | 16416782 — Mac apps inventory + MCP plan; 16416793 — 1Password + Floor 13 (child of 16416782, Dec 2) | W |

**Tickets with no Confluence page on record (need a page or an explicit "no page needed" ruling):** USS-614, USS-1437, USS-1802 (unconfirmed), USS-1804, USS-1817–1832 (individually), USS-1833, SHIP-1, SHIP-2, SHIP-3–22. That is **25 tickets** (1 + 1 + 1 + 1 + 16 + 1 + 2 + 20, counting USS-1802 as unconfirmed).

### 2.4 Confluence pages with no Jira ticket on record (or an unverified pairing)

- **15564867** (wiki update) and **15564875** (Quick Start) — no ticket on record.
- **6979594 + 6946886** (PMC archive) — no ticket on record.
- **11272193** (Surrender audiobooks) — no ticket on record.
- **14582936** (contacts inventory) — no ticket on record.
- **14843905** (Tavo), **14876682** (Eve persona), **15269889** (Captain's Log → TTS), **15237124** (Janitor) — the Nov 24 API sprint filed USS-1788–1791 with one new Confluence page per piece; the exact ticket↔page pairing is **unverified** in the local record. Do not assume which page belongs to which ticket.
- **Trilogy pages** (16089089, 16154625, 16056325, 16154645, 16220170, 16089115, 16154654) — filed under USS-1807 by closing comments, not as formal issue links (per the working record).
- **Mirror + Mac pages** (16416770, 16482312, 16416782, 16416793) — linked from SHIP-23/24/25 comments, not as formal issue links (per the working record).
- **Trifecta pages C1–C5 — planned, not created.** The filing plan (`trifecta-drafts-2026-12-02.md`) defines five Confluence pages (C1 notes safe subset → C2 core index → C3 per-directory index pages → C4 cross-tags → C5 plan cover) plus four Jira tickets (J1–J4). Nothing has been filed yet — execution is gated on his merge tap for the GitHub branch first.
- **Live-Eve Epic + page — drafted, not filed.** The Jira Epic draft (§7) and Confluence page draft (§8) in `live-eve-section-2026-12-02.md` are paste-ready drafts only.

### 2.5 What could NOT be verified live — and what unblocks it

1. **No live Jira pull exists.** The Nov 27 snapshot ends at USS-1808. Everything after (USS-1809–1833, SHIP-1–25) is absent from local data, and the 48 missing summaries (USS-1713–1727, 1730–1740, 1746–1756, 1758–1769) are still missing. **Unblocker: Robert's Atlassian API token** — the secure-entry card was sent Nov 27, 7:01 PM EST and was never completed. The token also unlocks the commands-index defect-3 fix and sprint reconciliation.
2. **No live Confluence inventory exists.** There is no local file listing all Confluence pages, so pages created after Nov 27 (trilogy, mirrors, Mac/MCP, and any others) are known only from the working record. **Unblocker: the same API token, or a browser pass over the USSNIMITZF space page list.**
3. **Formal issue links were never checked.** The working record shows pages linked via comments, not via Jira's link field. Whether any ticket carries a formal "relates to" / "mentions" link to its page is **unverified** — that check needs the live pull or a browser pass per ticket.
4. **The lower-case org's projects (UNF 12, KAN 131, STAR 1,765 issues) are not in any local snapshot** — zero UNF/KAN/STAR keys in the commands index. Their Jira↔Confluence linkage is entirely unverified. (See Part 3 — this is part of the cleanup, not a separate audit.)

**Audit verdict:** the *practice* (one new Confluence page per piece of work, linked from the ticket) is being followed for the Nov 27–Dec 2 batches, but the *verification* is not in place: 25 tickets have no page on record, a dozen pages have no ticket on record, and no live check can be run until the API token lands. The fix is one token + one re-run of this audit against the live pull — not more pages.

---

## Part 3 — Top-level cleanup, FIRST priority

### 3.1 What the three top-level things actually are — verified before any cleanup is proposed

Robert's words: "we don't have multiple top level repositories… there were like three projects but we wanted to make them all under the one all caps USS-NIMITZ-FURY and remember there's another one there that's created and has information in it and has the same exact name in lowercase. And then I think the third one is pianomanual.com I don't know."

The verified map has **three Atlassian orgs** (the "three projects"), **one keeper GitHub repo**, **one separate GitHub org**, and **one expired domain**. The domain is the one he is unsure about — and the evidence says it is not a project at all.

| # | Thing | What it is (verified) | What lives in it |
|---|---|---|---|
| 1 | **USS-NIMITZ-FURY** (all-caps) — the survivor | Atlassian org, ID 37ccef93-babc-4a03-ab95-7bd76cfd3788, pianomanuel.atlassian.net. 15 apps, all Free. Robert org admin, Active. myeve@muse.ai Invited (directory display lags; live Jira session proves acceptance). **And** the keeper GitHub repo pianomanuel/USS-NIMITZ-FURY (private, main 6357fa6e, PRs #1–13 all merged). | Jira USS project (~1,816+ issues) + SHIP project (25 tickets) + Confluence USSNIMITZF (~706+ pages) + the keeper repo. His confirmed top level (Nov 17 + Dec 1: "combine it, one at a time"). |
| 2 | **uss-nimitz-fury** (lowercase) — the same name in lowercase | Atlassian org, ID 42f208d8-709f-40b4-aacb-808bbe8a6e7f, uss-nimitz-fury.atlassian.net. 7 apps. 1 user (Robert). Jira Free confirmed (Premium downgraded to Free Dec 1 by his own tap). | **UNF 12 + KAN 131 + STAR 1,765 = 1,908 issues.** This is the one "created and has information in it." Its contents are NOT in any local snapshot (zero UNF/KAN/STAR keys in the commands index) — unverified locally. Tempo "Structure" Advanced app pending deactivation, ends Dec 19, 2026, $0.00 owed. |
| 3a | **robert-manuel** — the third Atlassian org | Atlassian org, ID 2adf90af-378b-44ef-9e9c-ff956b634dca, robert-manuel.atlassian.net. 10 apps, no projects. Holds Teamwork + Service Collections. pianomanuel+eve@gmail.com is Org admin + Invited here (Nov 5). | No Jira projects. The Collections here are the likely blocker for the transfer (see §3.2). |
| 3b | **pianomanuel-com** — the GitHub org (the likely "third one" he half-remembers) | GitHub org, github.com/orgs/pianomanuel-com. Repos per the Oct 1 record: Starship-Phoenix-Ascent, social-two-way, sand-arch-ocean-garden, piano-man, demo-repository. **Not visible to the Muse GitHub App** — unverified live. | The keeper's `repos/` directory already mirrors several of these (sand-arch-ocean-garden, social-two-way, and others). Trunk merges USS-268 (piano-man), USS-270 (sand-arch-ocean-garden), USS-271 (social-two-way) are all Done. A goal `pianomanuel-com-memory-archive-alpha` exists (his public-footprint memory archive alpha). |
| — | **pianomanuel.com** — NOT a project | **Expired domain, not his, not under his control** (MEMORY.md, clarified Sep 16, 2026). `PUBLIC_DNS` stays off. It was the intended single point of entry for average users for the memory-archive alpha — but the domain itself is gone. | Nothing. There is nothing to clean up here and nothing to merge — it is a dead domain, not a container. |

**Reconciliation:** Robert's "three projects" are the three Atlassian orgs (#1, #2, #3a). The "same exact name in lowercase" is #2, uss-nimitz-fury. The "third one… pianomanuel.com I don't know" is the uncertain one — the evidence says the domain is dead, and the real third top-level container he may be thinking of is either #3a (robert-manuel, the third Atlassian org) or #3b (pianomanuel-com, the GitHub org). **One confirmation tap settles it** (see §3.4, tap 0).

### 3.2 Why the combine is still blocked — the exact blockers

- **Transfer 1 (robert-manuel → USS-NIMITZ-FURY) BLOCKED.** Attempted Dec 1; stopped at "Select destination" with Next disabled. Two errors remain: (1) **eligibility** — source and destination must have the original user management experience or be enrolled for Units (both use the centralized experience); (2) **a subscription must be deactivated or unlinked** — unnamed in the UI, likely an Atlassian Collection (robert-manuel holds Teamwork + Service Collections; Atlassian guidance says Collections need support). What genuinely got fixed: the app-access-settings error (reset to default). Nothing was transferred.
- **Route:** the Nov 17 plan's Route B (Atlassian Support consolidation request) is the route — self-service transfer does not apply with centralized user management. The old request process stopped accepting new requests Sep 18, 2026; the new consolidation workflows rolled out Oct 19–Dec 2026, availability depending on org type. **The single unblocking step is opening the Support request** — Eve offered this Dec 1, 7:12 PM; it is still unanswered.
- **Transfer 2 (uss-nimitz-fury → USS-NIMITZ-FURY) NOT STARTED.** It carries 1,908 issues (UNF/KAN/STAR) into the survivor. It must run one at a time, after Transfer 1 verifies — never both at once. Its contents are unverified locally, so the pre-transfer backup matters most here.
- **Bitbucket is already done.** Both workspaces (pianomanuel + mirror-1) deactivated Dec 1 on his tap; data kept 60 days, permanently deleted ~Jan 30, 2027, reactivable with Reactivate until then. The DVCS link (robert-manuel Jira ↔ pianomanuel Bitbucket) was left alone — its remove-or-leave verdict is still open.
- **Eve invite handling (from the Nov 17 plan):** pianomanuel+eve@gmail.com is Invited in robert-manuel; myeve@muse.ai is Invited in USS-NIMITZ-FURY. Verify Eve's status in the destination directory after each source org merges; do not let the invite get lost in the move. If consolidation happens before the password step, re-issue the invite under USS-NIMITZ-FURY afterward.
- **Note (Dec 2, added to MEMORY.md):** the org chart keeps the Star Trek theme — Jira documents, for test purposes and for his mind to keep track of things. The cleanup does not change the org chart's theme.

### 3.3 GitHub side — what "one top level" means there

- **Keeper stays:** pianomanuel/USS-NIMITZ-FURY is the one top-level repo. Everything else feeds into it via the snapshot-push procedure (branch from main head, ≤4 MiB chunks, verify, PR, his merge tap).
- **NimitzFuryApp stays separate — by his explicit Dec 1 pick** ("New private repo" for the Xcode app). It is an exception, not a second top level. PR #1 is open, unmerged (his tap). The keeper's Nov 29 dev-branch copy (412abd8) is stale and redundant — leave or clean on his tap.
- **TTS-i-SURRENDER:** text already combined into the keeper (PR #11, merged Dec 1). Keep the repo as the binary holder for its 14 photos + 1 bridge video (13.7 MB, the only copy), or delete on his explicit tap after he decides what happens to the attachments.
- **pixel-frost-delta-prism:** no ship content; do NOT merge. Delete candidate (Nov 29, still pending his tap). Deletion is his hands on GitHub — the connector has no delete_repository tool.
- **pianomanuel-com org (#3b): survey before any move.** The App cannot see it. Do not merge it blindly: the keeper already mirrors several of its repos and three trunk merges are Done. Survey first (add the org to the GitHub App installation — his tap — or check by hand in the browser), then decide per repo: already mirrored (leave), needs moving (snapshot-push), or unrelated (leave alone).
- **Invisible personal repos** (ManuelOps, pianomanuel.github.io, uss-surrender, pianomanuel, SQL) and **USS-NIMITZ-FURY org repos** are also unverified — same rule: survey first, then decide. ManuelOps visibility is USS-574 (GitHub App install).

### 3.4 Cleanup plan — in order, FIRST priority

1. **Tap 0 — confirm the map.** Is the "third one" the robert-manuel org, the pianomanuel-com GitHub org, or something else? One word answers it. (The domain pianomanuel.com is dead — nothing to do there either way.)
2. **Back up before any transfer.** Export the Jira USS issue list (fresh, dated name — never overwrite an existing backup) and confirm the Confluence spaces inventory is on file locally. The uss-nimitz-fury org's 1,908 issues have no local copy — the export is the only safety net for Transfer 2.
3. **Tap 1 — open the Atlassian Support request (Route B) for the robert-manuel transfer.** This is the single unblocking step for the whole combine. Eve offered Dec 1, 7:12 PM — still unanswered.
4. **Transfer 1: robert-manuel → USS-NIMITZ-FURY.** His hands in Atlassian Administration (or Support performs it). Wait out the window without touching sites or products. Verify: destination shows the transferred sites with unchanged URLs; users and groups present; Jira projects and Confluence spaces intact; Eve's status correct in the destination directory.
5. **Transfer 2: uss-nimitz-fury → USS-NIMITZ-FURY.** Only after Transfer 1 verifies. Same verification. This is the big one — 1,908 issues move.
6. **Confirm the source orgs are deactivated/removed** and re-check the top-level org home loads. End state: one org, USS-NIMITZ-FURY.
7. **GitHub, after the Atlassian side verifies (or in parallel — it does not depend on it):** merge NimitzFuryApp PR #1 (his tap); retry the space-versions-1 push (209 files, fresh tap); survey the pianomanuel-com org and the invisible repos; then per-repo taps for TTS-i-SURRENDER (keep vs delete) and pixel-frost (delete).
8. **Nothing is deleted or moved by Eve.** Every delete, transfer, and merge in this plan is Robert's tap or his hands, per the standing gates.

### 3.5 What could NOT be verified — and what unblocks it

- **The lower-case org's contents** (UNF/KAN/STAR, 1,908 issues): not in any local snapshot; no summaries, no statuses, no Confluence linkage. Unblocker: the transfer itself (apps move as-is) plus a fresh Jira export before Transfer 2 — or the API token + a live pull.
- **The pianomanuel-com org's live state:** not visible to the GitHub App. Unblocker: add it to the App installation (his tap) or a hand check in the browser.
- **The invisible personal repos + USS-NIMITZ-FURY org repos:** same unblocker as above.
- **Whether the Dec 1 transfer attempt left any partial state:** the attempt stopped at "Select destination" with Next disabled — nothing moved per the record, but only a live admin check confirms no partial state. That check is a browser pass, not a subagent pass.

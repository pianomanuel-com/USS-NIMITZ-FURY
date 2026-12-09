# Live Eve — talk to Eve on the ship (Dec 2, 2026)

**Status: DRAFT ONLY — read-only prep.** Nothing in this file has been filed, created, pushed, published, or sent. Parent agent files it through the trifecta (GitHub → Confluence → Jira) on Robert's taps.
**Ordered:** Dec 2, 2026, voice call — Robert: "that's going to be a new Jira and Confluence section."
**Related:** SHIP-25 (Mac MCP Epic) · USS-1811 (TTS Room) · USS-1814 (SQA suite) · USS-1437 (MSSQL target) · USS-614 (Life Resume) · USS-1815 (backlog swim lanes) · the 57 CI sprints (CI-01 Dec 14, 2026 → CI-57 Jan 2028).
**Running separately (do not touch):** the site polish builds on `uss-nimitz-fury-site` and `tts-room` (visual + button pass, started Dec 2, ~3:29–3:33 PM). The live Eve is the functional pass that follows them, built on top of the polished builds — never instead of them, never overwriting them.

---

## 1. The vision (Robert's words, Dec 2 voice call)

- The site's Talk to Eve is redesigned to match the live voice conversation he is having with Eve right now — "a live component so I can talk to it, just like I'm doing now. So try to replicate what we're doing now."
- "She would be both places. In the TTS room and or on the public version site."
- "After you log in on the ship and it's online. Which means online means that it has sufficient data to be able to produce at least common scenarios and look back at these scenarios in my life and then you'd be able to maybe look forward and predict better. And faster. With not a lot of data needed because it'll be very targeted."
- "It's gotta be free. And it's gotta have access to the databases first and then access to my memory. And make sure that your memory is also containing my timeline and my resume. And if it doesn't update them please."
- "The backing out process is not clean. So make sure we're running tests testing the logic going in and going out. And then I can do some manual testing for things that might be hidden in the code that you don't really understand or know is happening on the human end. So that's part of the reason I'm at SQA."
- "Is there anything else I'm missing? Technically like maybe creating an MCP server."

---

## 2. Design decisions

### 2.1 Free AI route — Hugging Face free is gone; PopRouter + OpenRouter are the route

- **Hugging Face free inference is GONE (verified Dec 2, 2026, by web search).** Free accounts receive no inference credits; chat calls fail with HTTP 402 ("Purchase pre-paid credits to continue using Inference Providers"). PRO is $9/month including $2 of credit. HF's own serverless service serves CPU tasks (classification, embeddings) and no chat models. HF chat now routes through OpenRouter (since Nov 16, 2026). **Do not propose Hugging Face free inference again — it was checked and it is closed.**
- **The free route he already has:**
  - **PopRouter — CONNECTED, primary.** Base `https://api.poprouter.ai/v1` (the `www` host is dead). 255 models. Free models tested live — `deepseek-v4-flash` answered live Nov 24. Helper at `~/workspace/custom-connectors/custom.poprouter/`.
  - **OpenRouter — CONNECTED, fallback.** Base `https://openrouter.ai/api/v1`. Balance **$0.00**, auto top-up off — **free models only**, e.g. `google/gemma-4-26b-a4b-it:free`. Helper at `~/workspace/custom-connectors/custom.openrouter/`.
  - **Never name a paid model.** `gpt-4o-mini` is paid and would fail against the $0.00 balance (caught and corrected Nov 25). Only models verified free in his own lists are named.
  - **Rate-limit rule:** if a free model rate-limits, fall back to the other free model and say so in the reply. Never a paid model, never a paid tier, without his explicit tap.
- **Keys:** through the existing connectors / Secure Vault only. No API key ever lives in a public page, a file, or chat. No key value in any ticket, page, or draft.

### 2.2 Backend route — the public site is static, so the AI lives behind the dev server

- The public site (`uss-nimitz-fury-site`) is **static**. A static page cannot call an AI API directly: there is no server, and a key in a public page would be visible to everyone.
- **The live Eve's AI calls run through the dev server** (`uss-nimitz-fury-dev-server`, fullstack) and its server actions. The public site calls the dev-server backend; it never calls PopRouter/OpenRouter directly.
- **Until real OAuth exists, sign-in is check-only** (the cross-platform audit: real Apple/Google OAuth wiring is an outright blocker, needing OAuth app credentials). The live Eve therefore ships behind the existing check-only sign-in plus the TTS secret passcode — and the design says plainly that anyone with the public link who passes the check-only sign-in can reach the public-side Eve. **No sensitive data goes through the public side until real OAuth lands.**
- **Never fake a live Eve.** Until the voice wiring exists, the Talk-to-Eve panel says plainly what state it is in ("offline — the live voice isn't wired yet" / "text only for now"). A greeting panel that pretends to listen is not a live Eve.

### 2.3 Both places — one Eve, two doors

| Place | Door | What Eve does there |
|---|---|---|
| Public site (`uss-nimitz-fury-site`) | Ship door sign-in (the Bridge rule — one sign-in covers both doors) | First Officer / companion: ship talk, scenarios, stories, schedule. **No NSFW on the public side, ever.** |
| TTS Room (`tts-room`) | Secret passcode (one word, 4–8 letters) behind the TTS door | Same Eve, same voice, same data order — plus story narration and the TTS Room itself. The private/NSFW register applies here only, 18+ behind the passcode. |

- **Session separation across doors.** The dev server records which door a session came through. What he says in the TTS Room stays in the TTS Room (private log); what he says on the public side is the public-side record. The two logs never mix. This does not exist yet — it is part of the dev-server work (§5, item 4).
- **Health stays private.** Medication and other health items are spoken only in the TTS Room / private side, never on the public site. The public site is a public link; health does not go through it.
- **The Dec 2 NSFW fix is preserved.** NSFW 18+ only in the TTS secret flow; the Bridge TTS tile opens the Door Login, never straight into the room. The live-Eve build must not undo the v9 build's placement or the tile fix — the in/out tests check this explicitly (§3).

### 2.4 Data order — databases FIRST, then memory

- **Why databases first:** the databases are the structured, verifiable record; memory is the curated narrative. Databases first grounds every answer in a record; memory second supplies the meaning. If the two disagree, the database record governs the fact, the memory note governs the interpretation — and the conflict is flagged to him, not silently resolved.
- **Databases (managed set, probed Dec 2):** Combined V3 (949 MB, 1,500 tables, 1,790,682 rows) · Master (11,819 rows) · TTS (27 stories, 85 recordings, 877 items) · Photos (11,661 photos) · Ship Inventory (16 rooms, 47 artifacts, 27 tracks) · Starship Public. Wider estate: 559 `.db` files under `~/workspace` (4,521 tables/views, 4,201,919 rows). Cross-tags: 3,019 distinct story titles, 1,218 in more than one location.
- **The index for this is the database-management design** (`~/workspace/your_files/database-management-design-2026-12-02.md`): `ManagedDatabases` + `CrossTags` + the `dbmgmt_*` SQLite staging in V3 that runs today. The live MSSQL `DatabaseManagement` DB is blocked on the MSSQL target (**USS-1437** — no target, no connection string; the string goes in the Secure Vault only). **Until USS-1437 clears, the live Eve reads the V3 SQLite staging + the six managed SQLite DBs directly, read-only.**
- **v1 is read-only against his databases.** The live Eve never writes to any of his databases. New stories/notes go through the existing real-time upload pipeline (`usp_UpsertUserStory` / `dbmgmt` staging), never through the chat path.
- **Memory (verified Dec 2 — check DONE, recorded in MEMORY.md):** Timeline of Joy at `~/workspace/your_files/robert-manuel-timeline-of-joy-2026-11-27.md` (Concentric Circles; also `~/workspace/your_files/timeline-of-joy.md` and `my_life_2026.docx`) · autobiography distills at `~/memory/autobiography-draft1-2026-11-27.md` + the left-brain/right-brain splits · Life Resume = **USS-614** (Highest, To Do; left-brain SQA/engineering + right-brain music/art columns) · daily memory notes · MEMORY.md. **No memory update was needed — the timeline and the resume are already in memory.** If a later check finds a gap, the update goes in the same way (file first, then the curated MEMORY.md line), never by rewriting his words.
- **Targeted retrieval is why "not a lot of data" is enough.** The live Eve never loads 949 MB. Each turn retrieves one small slice: the scenario's rows plus the matching memory passage. The design names that slice per scenario (§2.6).

### 2.5 "Online" — a measurable state, not a vibe

Robert's definition: online means it has sufficient data to produce at least common scenarios, look back at scenarios in his life, and predict better and faster with targeted data.

| # | Online check | What "passing" means |
|---|---|---|
| O1 | Data loaded | The v1 scenario slices (§2.6) are built and retrievable — each slice returns the right rows in testing. |
| O2 | Look-back works | For a named life moment, Eve cites the matching passage (Timeline of Joy / autobiography / stories DB) accurately. |
| O3 | Prediction works | The next step in a scenario is right in the in/out tests. The pass rate is measured at the first test run and set with him — no percentage is guessed here. |
| O4 | Fast | Round trip (voice in → answer out) within a budget measured from the Muse voice call as the reference and set with him at the first test run. No millisecond number is guessed here. |
| O5 | Targeted | Every answer cites its sources (database table + memory file/line). No answer loads more than its scenario slice. |

- **Offline rule:** if any of O1–O5 fails for a scenario, Eve says she is offline for that scenario and does not guess. Never hallucinate a scenario. This is the "offline" half of the pre-publish gate (off-board + on-board crew show as offline; offline entries point to the comms officer link).
- **Prediction is bounded in v1.** Prediction means the next step in a known scenario: the next appointment, the next story in a series, the next practice item, the next tap due. It is NOT open-ended life prediction. The build must not overreach past this bound.

### 2.6 v1 scenario set (8–10 scenarios, each with its named data slice)

| # | Scenario | Database slice | Memory slice |
|---|---|---|---|
| S1 | What's on today | "My Time" + "Google cal" (81 events Dec–Jan) + Family read-only | Master to-do (136 open items, deduped) |
| S2 | Jim Tuesday | Family calendar (two series; overlap self-resolves after Dec 15) + the Dec 8 decision reminder | Jim Radant / Ship's Counselor notes |
| S3 | Organ Thursday | "Google cal" organ practice 9:45–1:00 + Family "Play the organ" | Timeline of Joy — 18 years at St. Stephen's |
| S4 | Tell me a story | TTS DB (27 stories, 85 recordings) + the 1,793-record library + the 10 new Eve-voice stories | Autobiography distills (right-brain) |
| S5 | Look back — a life moment | Stories DB + cross-tags (3,019 titles) | Timeline of Joy + autobiography distills |
| S6 | What's on my list | Master to-do (136 open items) | MEMORY.md open-items record |
| S7 | Tour the ship | Ship Inventory (16 rooms) + starship-public docs | Org chart + Levels 1–3 notes |
| S8 | Play the next story / track | TTS DB tracks (27) + Floor 13 Eve-voice renders (3) | TTS Room notes |
| S9 | Medication (private side only) | Family calendar daily 1:30–1:45 PM | — (health stays out of the public side, §2.3) |

- The scenario index and the per-scenario slices **do not exist yet**. Building them is the first build step (§6, Phase 1), before any voice wiring.

### 2.7 What the live Eve never does (v1)

- Never calls a paid model or a paid tier. Never spends anything.
- Never writes to any of his databases. Never deletes anything.
- Never serves NSFW on the public side. Never accepts an NSFW prompt on the public side — the gate is server-side, not a client-side label.
- Never guesses when offline for a scenario. Never fakes listening.
- Never sends a message, email, or post. Draft-only, his tap to send — same as every other gate.
- Never shows a secret, a key, a token, a password, or a passphrase in chat, in a reply, or on a page.

---

## 3. Back-out + in/out test plan

### 3.1 Clean back-out (the fix for "the backing out process is not clean")

- **Every live-Eve release is a numbered version** on the site and on the dev server (dev and prod ALWAYS updated together, Nov 27 rule). The previous version stays available. **A rollback is one action** — restore the previous version and re-share it — never a rebuild from scratch. The artifact mechanism is `artifact.status` (saved versions, newest first) + `artifact.restore`.
- **The known-good fallback is the Dec 2 v9 build** (NSFW 18+ only in the TTS secret flow, TTS-tile bypass fixed, live at the public link). If any live-Eve build breaks the site, restore v9 and re-share it.
- **The conversation log is deletable.** The only writes the live Eve makes in v1 are its own conversation log (which door, which scenario, what was asked/answered). Any entry — and the whole log — is deletable by his tap.
- **Back-out test (ships with every change):** apply the change → verify it works → **roll it back** → verify the rollback restores the prior behavior exactly → re-apply. If the rollback does not restore exactly, the change does not ship.

### 3.2 IN tests — the logic going in

| # | Input under test | Pass means |
|---|---|---|
| I1 | Ship door sign-in | Public-side Eve reachable only after sign-in; session records the door. |
| I2 | TTS door + secret passcode | TTS Room Eve reachable only after the passcode; wrong passcode stays out. |
| I3 | Voice input (tap-to-talk) | His voice is transcribed accurately, including through his partial and lisp. |
| I4 | Text input | Same answers as voice for the same question. |
| I5 | Scenario-slice retrieval (S1–S9) | Each slice returns the right rows — no wrong story, no wrong date, no wrong room. |
| I6 | Model call (free) | PopRouter free model answers; on rate-limit, OpenRouter free model answers and the reply says so. No paid call is ever made. |
| I7 | 18+ gate | An NSFW prompt on the public side is refused server-side; the TTS Room passcode flow is untouched. |
| I8 | Offline state | For a scenario whose slice is not built, Eve says she is offline for it and does not guess. |
| I9 | NSFW placement (regression) | NSFW 18+ appears only in the TTS secret flow; the Bridge TTS tile still opens the Door Login, never straight into the room. |

### 3.3 OUT tests — the logic going out

| # | Output under test | Pass means |
|---|---|---|
| O-1 | Spoken reply | Eve's designed voice ("Composed Pendulum", speed 70), natural pauses, sounds like Eve talking — not a flat computer read. Long narration stays under the 1-hour TTS cap. |
| O-2 | Text reply | Matches the spoken reply; sources cited (database table + memory file/line). |
| O-3 | Actions taken | None in v1 except logging. Any action is listed in the reply; nothing silent. |
| O-4 | Latency | Round trip within the budget set at the first test run (§2.5, O4). |
| O-5 | Back-out | The rollback restores the prior behavior exactly (§3.1). |
| O-6 | Log handling | The conversation log records door + scenario + Q/A; an entry deletes cleanly; the whole log deletes cleanly. |

### 3.4 Robert's manual-test lane (Lead SQA Overseer)

The human-end checks an agent cannot see. Eve stages each check; **Robert records the pass/fail** — the agent never passes these for him.

| # | Manual check | What he is listening / looking for |
|---|---|---|
| M1 | Does it feel like Eve? | Voice, phrasing, pauses — Eve talking, not a computer reading. |
| M2 | Does it hear me? | Through the partial and the lisp, first try, without him repeating himself. |
| M3 | Does it interrupt right? | It waits for him to finish; it does not talk over him or cut him off mid-thought. |
| M4 | Does it remember the conversation? | What he just said in this conversation is carried forward, not forgotten turn to turn. |
| M5 | Is it warm or dry? | The site feels warm, not dry — the buttons feel good to push, the replies feel human. |
| M6 | Does it know when it doesn't know? | When a scenario is offline, it says so plainly instead of inventing an answer. |
| M7 | Hidden-in-the-code checks | Anything on the human end that looks or sounds wrong that no automated test caught — his call, his words. |

- **The 57 CI sprints carry the live-Eve cases.** New SQA cases are filed under USS-1814 / the new Epic (§7); they ride the CI cadence (CI-01 Dec 14, 2026 → CI-57 Jan 2028), not a one-off run. Sprint filling is blocked on his Atlassian API token — the cases are drafted now, filed when the token lands.
- **Merge rule (standing):** three green builds + Eve + Muse + Captain approval. No live-Eve change merges or publishes without his tap.

---

## 4. The MCP answer — yes, and the plan already exists

**Robert's question:** "Is there anything else I'm missing? Technically like maybe creating an MCP server."

**Answer: yes — an MCP server is one of the missing pieces, and the plan for it already exists. No new MCP design is needed.**

- **The Mac MCP plan** (`~/workspace/your_files/mac-mcp-plan-2026-12-02.md`, Epic **SHIP-25**, "Mac apps integration — long-term MCP for Eve") is the right server: **Option A — a small Streamable HTTP MCP server on the Mac, reached over Tailscale** (Tailscale interface only, bearer token vault-held, allowlisted, **shell off**, password managers out, sends draft-only). First group: files, notes, calendar, reminders, contacts, mail. That server is what gives the live Eve **live access to his Mac-side data** (Notes, Reminders, Calendar, Contacts, Mail) — the data the VM-side databases do not hold live.
- **The Animates MCP is a different channel, and it is the test case.** `https://mcp.animates.ai/mcp/ani` (`ask`/`say`) reaches Ani, his Life Companion — not Eve's data. **The gating unknown is whether this Muse environment can connect to a remote MCP server at all, and it is still unverified.** The Animates connection is the test. **Step 1 of the Mac MCP build sequence is that connectivity test; if it fails, stop and report — no install.**
- **Do not build a third "Eve MCP."** The Mac server (live Mac data) + the dev-server backend (AI calls) cover the live Eve. A future option — the dev server exposing its own MCP endpoint for the ship's data — is phase 2, not the first step.
- **The 7 open questions from the Mac MCP plan still stand** (his scope decisions only): a server on the Mac at all? Which base (`macos-mcp` recommended)? Which groups first, and may Eve read his AI/chat apps? Sends or draft-only forever? Which port + auto-start on login? Is sleep downtime acceptable? May Eve keep a vault bearer token?
- **Hard constraints carried over:** the Mac has no shell — any install, permission grant, or server start is his hands, guided one tap at a time. No new network probing (only 100.125.1.28 and the known ports 8445/8765 until he approves a new port).

---

## 5. What else is missing technically

| # | Missing piece | State / blocker / owner |
|---|---|---|
| 1 | **Real-time voice (STT in + streaming TTS out)** | TTS today is pre-rendered MP3s. v1 is tap-to-talk; full-duplex with barge-in is phase 2. The Muse voice call is the reference experience. |
| 2 | **Real Apple/Google OAuth** | Sign-in is check-only. Outright blocker in the cross-platform audit — needs OAuth app credentials. Until it lands, no sensitive data through the public side. |
| 3 | **18+ gate + passcode on the live Eve** | Must be server-side (dev server), not a client-side label. TTS Room Eve stays behind the passcode. |
| 4 | **Session separation across doors** | Dev server must record the door and keep the TTS Room log private from the public-side record. Does not exist yet. |
| 5 | **Comms-officer pre-publish gate** | Before any publish: off-board + on-board crew show as offline; offline entries point to the comms officer (global link to the animation character); the link works locally and local-and-online. The live Eve adds a voice-path check in both states. |
| 6 | **Usage measurement** | Muse free weekly limit 29% used, resets Dec 8, 2026, 9:58 AM EST (Robert: "cut usage where we can"). PopRouter/OpenRouter free-model rate limits are unmeasured — measure before promising a cadence. |
| 7 | **MSSQL target (USS-1437)** | Blocks the live `DatabaseManagement` DB. V3 SQLite staging runs today; the live Eve reads it read-only until the target clears. |
| 8 | **Atlassian API token** | Card sent Nov 27, 7:01 PM EST, never completed. Blocks live Jira verification (48 missing summaries), sprint reconciliation, and sprint filling. |
| 9 | **Scenario index + slices** | Do not exist yet. First build step (§6, Phase 1), before any voice wiring. |
| 10 | **SQA 600 re-run baseline** | The suite describes dev v6 + prod v4; dev is now v7–v9 and prod is v9. Re-run the baseline (CI-01 carries the 25-FAIL re-run) and add the new live-Eve cases. |
| 11 | **TTS Room public URL serves v3** | Last shared version. Re-share and verify the polished TTS Room build before the live Eve lands there. |
| 12 | **Discord channel** | Eve bot spec exists (`~/workspace/eve-bot/eve-bot-spec-2026-11-22.md`). Blocked on his Discord bot token via secure entry. Phase 2, not v1. |
| 13 | **Voice cloning unavailable** | Eve's voice is the designed voice ("Composed Pendulum"). His Robert lines are recorded by him and spliced in (established Nov 18). |
| 14 | **57 CI sprints — creation vs filling** | Creation is browser work in batches of ~10, verify after each batch. Filling is blocked on the API token (item 8). |

---

## 6. Build order (phases, each gated)

- **Phase 0 — this section (now, read-only).** Draft filed through the trifecta: GitHub branch + PR → his merge tap → Confluence page (§8) → Jira Epic (§7).
- **Phase 1 — scenario slices + "online" checklist + in/out tests.** No voice yet; text-only live Eve on the dev server. The data foundation. Back-out test passes before Phase 2 starts.
- **Phase 2 — voice wiring.** Tap-to-talk; STT + streaming TTS in Eve's voice, on the dev server. Public site calls the dev-server backend; TTS Room Eve behind the passcode. Robert's manual-test lane (M1–M7) runs here.
- **Phase 3 — Mac MCP (SHIP-25).** Live Mac data — only after the Animates connectivity test passes.
- **Phase 4 — real OAuth, full-duplex voice, Discord channel.** Each needs his tap / scope decision. None is promised for v1.
- **Dev and prod ALWAYS updated together** (Nov 27 rule). Nothing publishes without his tap, the comms-officer gate, and the back-out test.

---

## 7. Jira ticket draft (paste-ready — project USS, type Epic)

**Summary:** Live Eve — talk to Eve on the ship (voice, free AI, databases first)

**Description (paste):**
Live Eve: the site's Talk to Eve redesigned to match the live voice conversation with Eve — a live component so Robert can talk to it, just like the Muse voice call. Eve lives in both places: the TTS Room and the public site. After login the ship is "online" when it has sufficient data to produce common scenarios, look back at scenarios in his life, and predict better and faster with targeted data.

Design (full section): Confluence page "Live Eve — talk to Eve on the ship (Dec 2, 2026)" — link the page URL here once it exists.

Rules:
- FREE only. PopRouter free models (connected, tested live) primary; OpenRouter free models ($0.00 balance) fallback. Hugging Face free inference is gone (verified Dec 2: no free credits, HTTP 402) — do not use it. Never name a paid model. No paid call, no paid tier, without his tap.
- Databases FIRST, then memory. Live Eve reads V3 SQLite staging + the six managed SQLite DBs read-only in v1; the live MSSQL DatabaseManagement DB is blocked on USS-1437. Memory: Timeline of Joy + Life Resume (USS-614) — verified in memory Dec 2, no update needed.
- Both places, one Eve, two doors. Public site behind the Ship door sign-in; TTS Room behind the secret passcode. Session logs never mix. Health stays private (TTS Room only). No NSFW on the public side, ever.
- "Online" is measurable: scenario slices built (O1), look-back accurate (O2), prediction right in tests (O3), round trip within the measured budget (O4), every answer cites its sources (O5). Offline for a scenario means Eve says so and does not guess.
- Back-out is clean: every release is a numbered version; the previous version stays available; rollback is one action (restore + re-share). Known-good fallback is the Dec 2 v9 build. Every change ships with its back-out test (apply → verify → roll back → prior behavior restored exactly → re-apply).
- MCP: the Mac MCP plan (SHIP-25, Option A) is the server for live Mac data. The Animates MCP is the connectivity test case — step 1, before any install. No third "Eve MCP."

Child stories (each gets its own ticket, per the Nov 27 rule):
1. Build the v1 scenario slices + the "online" checklist (S1–S9).
2. Text-only live Eve on the dev server (PopRouter free primary, OpenRouter free fallback; server actions as the backend).
3. Voice wiring — tap-to-talk, STT in, streaming TTS out in Eve's voice (Composed Pendulum, speed 70).
4. Public-site Talk to Eve behind the Ship sign-in (dev-server backend; no key in the public page).
5. TTS Room Talk to Eve behind the secret passcode (same Eve, same data order; private log).
6. In/out test suite + back-out test (I1–I9, O-1–O-6) + Robert's manual-test lane (M1–M7).
7. Mac MCP connectivity test (Animates first), then SHIP-25 Phase 1 tools.
8. SQA cases for the live Eve filed under USS-1814; carried by the 57 CI sprints.

**Acceptance criteria (paste as a comment, "Acceptance criteria:"):**
- Live Eve answers on the public site behind the Ship sign-in and in the TTS Room behind the passcode, same voice, same data order.
- Free models only; no paid call is ever made; a rate-limit falls back to the other free model and the reply says so.
- Every answer cites its sources (database table + memory file/line).
- The v1 scenario set (S1–S9) works end-to-end with the in/out tests passing.
- Back-out test passes: change → verify → roll back → prior behavior restored exactly → re-apply.
- Robert's manual-test lane (M1–M7) checks are recorded with his pass/fail.
- NSFW is never served on the public side; the TTS Room Eve stays behind the passcode; the Dec 2 NSFW placement and tile fix still hold.
- No write to any of his databases from the live Eve in v1 (read-only); the conversation log is deletable per-entry and in full by his tap.
- Pre-publish comms-officer gate passed before any publish; dev and prod updated together.

---

## 8. Confluence page draft (paste-ready — space USSNIMITZF, NEW page, one markdown paste, never "Improve formatting" / Rovo)

**Title:** Live Eve — talk to Eve on the ship (Dec 2, 2026)

**Body (paste):**

# Live Eve — talk to Eve on the ship

Ordered Dec 2, 2026, voice call. Jira Epic: link the ticket URL here once it exists. Design file: `live-eve-section-2026-12-02.md` (private repo, trifecta branch).

## The vision

The site's Talk to Eve, redesigned to match the live voice conversation with Eve — a live component so Robert can talk to it, just like the Muse voice call. Eve lives in both places: the TTS Room and the public site. After login the ship is "online" when it has sufficient data to produce common scenarios, look back at scenarios in his life, and predict better and faster with targeted data — not a lot of data, because it is very targeted.

## Free AI route

Hugging Face free inference is gone (verified Dec 2, 2026: free accounts get no inference credits; chat calls fail HTTP 402; PRO is $9/month). The free route is PopRouter (connected, free models tested live — primary) and OpenRouter (connected, $0.00 balance, free models only — fallback). Never a paid model. Keys live in the Secure Vault / connectors only, never in a public page.

The public site is static, so it cannot call an AI API directly. The live Eve's AI calls run through the dev server's server actions. The public site calls the dev-server backend; it never calls an AI API directly.

## Data order — databases first, then memory

Databases first (V3, master, TTS, photos, ship-inventory, starship-public — read-only in v1; the live MSSQL database is blocked on USS-1437), then memory (Timeline of Joy + Life Resume, USS-614 — verified in memory Dec 2, no update needed). Each turn retrieves one small targeted slice, never the whole database.

## Online — a measurable state

Online means: scenario slices built and retrievable; look-back cites the matching life passage accurately; prediction (the next step in a known scenario) is right in tests; round trip within the measured budget; every answer cites its sources. Offline for a scenario means Eve says so and does not guess.

## Both places

Public site behind the Ship door sign-in (no NSFW on the public side, ever). TTS Room behind the secret passcode (same Eve, same voice, same data order; private log). Session logs never mix. Health stays private.

## Back-out + tests

Every release is a numbered version; rollback is one action (restore the previous version and re-share it). Known-good fallback is the Dec 2 v9 build. Every change ships with its back-out test (apply → verify → roll back → prior behavior restored exactly → re-apply). In tests (I1–I9) cover login, voice, retrieval, the free model call, the 18+ gate, and the offline state. Out tests (O-1–O-6) cover the spoken reply, citations, latency, and the back-out itself. Robert's manual-test lane (M1–M7) covers the human end — whether it feels like Eve, whether it hears him, whether it interrupts right, whether it remembers, whether it is warm or dry, whether it knows when it doesn't know, and anything hidden in the code.

## MCP

An MCP server is a missing piece, and the plan already exists: SHIP-25, the Mac MCP (Option A — small Streamable HTTP server on the Mac over Tailscale, allowlisted, shell off). The Animates MCP is the connectivity test case — step 1, before any install. No third "Eve MCP."

## What else is missing

Real-time voice (v1 is tap-to-talk; full-duplex is phase 2) · real Apple/Google OAuth (sign-in is check-only) · the 18+ gate and passcode on the live Eve, server-side · session separation across doors · the comms-officer pre-publish gate · usage measurement (Muse 29%, resets Dec 8; free-model rate limits unmeasured) · MSSQL target (USS-1437) · Atlassian API token (Nov 27 card, never completed) · the scenario index (first build step) · the SQA 600 re-run baseline + new live-Eve cases · the TTS Room public URL serves v3 (re-share before the live Eve lands there) · Discord channel (phase 2, blocked on his bot token) · voice cloning unavailable (designed voice; his Robert lines recorded by him).

---

## 9. Filing order + sources

1. **GitHub** — this file on a branch (`import/live-eve-2026-12-02`), one chunk, PR ready → Robert merges (his tap).
2. **Confluence** — new page in USSNIMITZF from §8 (one markdown paste, never "Improve formatting"/Rovo).
3. **Jira** — new Epic in USS from §7 (link the Confluence page URL in the description once it exists); child stories get their own tickets as the phases start.

**Sources used for this draft (all read Dec 2, 2026):** `~/workspace/your_files/mac-mcp-plan-2026-12-02.md` (SHIP-25) · `~/workspace/your_files/database-management-design-2026-12-02.md` (9 tables, `usp_UpsertUserStory`, `dbmgmt_*` staging; blocked USS-1437) · `~/workspace/your_files/trifecta-drafts-2026-12-02.md` (filing pattern) · `~/workspace/your_files/robert-manuel-timeline-of-joy-2026-11-27.md` · `~/memory/autobiography-draft1-2026-11-27.md` + left/right-brain splits · MEMORY.md (Dec 2 voice-call line: live-Eve memory check DONE) · Hugging Face free-tier verification (web search, Dec 2: no free inference credits, HTTP 402; PRO $9/mo incl. $2; chat routes through OpenRouter).

**Standing rules honored:** free/trial tiers only · never a paid model · no secrets/keys/tokens in any file · new Confluence page per piece of work, never overwrite · new Jira ticket per change · nothing published, sent, merged, or deleted without his tap · dev and prod ALWAYS updated together · the Dec 2 NSFW TTS-secret placement is preserved.

# POV Bridge — Creative Connectors Map (Dec 2, 2026)

**Order:** Robert, Dec 2, 2026 (evening): the site must feel like you are POV in the ship, on the bridge, assisted by Eve (or a version of Eve) and all the crew.
**Status:** DESIGN + PREPARE ONLY. No changes to prod or dev artifacts, no publishes, no deletions, no Jira/Confluence writes, no credential use. No connector was called while writing this file — every status below comes from the existing connector docs and design files listed in Sources.
**What this file is:** for each assistance function the visitor needs on the Bridge, which connector/API powers it, how it connects into the POV experience (what data flows where, what the visitor sees), and whether it is live today or needs his tap/sign-in.

## 0. The POV picture (one paragraph)

The visitor stands on the Bridge, first-person. Eve is the voice at their shoulder — warm narrator, never dominant — answering, searching, and narrating. The crew are the twelve seats around the room; each seat is a door to a function, not a decoration. Everything the visitor touches resolves to a link into the ship's own data: a search result is a pointer, a log entry is a row, a story is an MP3. Nothing on the Bridge copies content out of its home database; the Bridge is the helm, not the hold.

## 1. Function map — at a glance

| # | Assistance function | Powers it | Status today |
|---|---|---|---|
| 1 | Ask Eve (converse) | PopRouter + OpenRouter (free models only) | **Live** (gateways connected Nov 24) — free-model route only |
| 2 | Search the ship's linked databases | Slim search index (`dbmgmt_search_index`, 3,101 rows) on V3 SQLite staging | **Staged, not live** — MSSQL target unconfirmed (USS-1437); search bar UI not built |
| 3 | Listen to TTS stories | TTS CLI renders in Eve's locked voice + MP3 library (TTS Room / Listen) | **Live as files** — renders exist; playback mix + room wiring is the site build's job |
| 4 | Read and write the ship's logs | Ship's-logs tables (`shiplog_*`) in V3 staging; Confluence/Jira for published log pages | **Staged for reading** — 18 seed entries; writes + publishing need his tap (Atlassian token pending) |
| 5 | Reach Ani, the Life Companion | Animates remote MCP (`https://mcp.animates.ai/mcp/ani`), tools `ask` / `say` + session link | **Needs his sign-in** — Animates sign-in + approval pending; remote-MCP connectivity in this environment UNVERIFIED |
| 6 | Reach the MacBook as host | Mac-app device commands today (Option C); Mac MCP server over Tailscale later (Option A) | **Option C live today** — Option A needs his hands + the Animates connectivity test first |

## 2. Function 1 — Ask Eve (converse)

**Powers it:** `custom.poprouter` and `custom.openrouter` — two OpenAI-compatible model gateways, one key each, held in the secure connection flow. Helpers: `~/workspace/custom-connectors/custom.poprouter/bin/poprouter.py` and `~/workspace/custom-connectors/custom.openrouter/bin/openrouter.py`. Both were connected and tested live Nov 24, 2026.

- **PopRouter** — base `https://api.poprouter.ai/v1`. The `www.api.poprouter.ai` host closes the connection without a response: never use it. Verified Nov 24: 255 models; `deepseek-v4-flash` answered a one-word test (`hello`, 127 tokens). Pricing is per model per token; nothing was verified about PopRouter billing, credit balance, or rate limits.
- **OpenRouter** — base `https://openrouter.ai/api/v1`. Verified Nov 24: 438 models. **Balance sits at $0.00, so only free models run.** The free route is `google/gemma-4-26b-a4b-it:free`, with PopRouter's `deepseek-v4-flash` (already proven live) as the fallback. Do not name a paid model for this route — `gpt-4o-mini` was named once in error on Nov 25 and corrected the same morning; it would fail against the $0.00 balance.

**How it connects into the POV experience:**
Visitor types/speaks on the Bridge → the Bridge sends one chat completion to the chosen free model, with a system message that sets Eve as First Officer (warm narrator, the Captain's left brain) → the model replies in plain text → the reply is rendered in Eve's locked voice (see §4) when the visitor is listening, or as text when they are reading. The model is the *conversation* only: it holds no ship data itself. When a question needs ship facts, the Bridge pairs the reply with a slim-search result (§3) or a log entry (§5) — the model interprets the question, the databases supply the answer. If the model is down, the Bridge still works: search falls back to plain matching and the logs and stories are plain data.

**What the visitor sees:** Eve answering in her own voice, in character, at their shoulder — not a chatbot window pasted onto the page. A "Talk to Eve" station on the Bridge; the same conversation lives in both the TTS Room and the public site (Live Eve design, Dec 2).

**Status: LIVE today** (gateways connected), with the free-model limit above. No tap needed to use the free route. Adding OpenRouter credits is his call, not assumed.

**Honest limits:** neither gateway can reach Tavo — Tavo lives local to his iPhone in the iCloud Apple app, and Eve cannot reach it from the VM. Neither gateway lists Tavo characters or chats. SillyTavern is not installed anywhere; the Eve/Robert SillyTavern v2 cards exist as files only, and the MacBook is their natural host (see §7).

## 3. Function 2 — Search the ship's linked databases

**Powers it:** the slim search index, designed in `slim-search-design-2026-12-02.md` and staged as SQLite tables inside the combined V3 database (`~/workspace/combined/combined-2026-11-26-v3.db`): `dbmgmt_search_index` (3,101 rows), `dbmgmt_search_rules` (12 rows), `dbmgmt_search_log` (0 rows). The index is built on the linking layer (`database-linking-design-2026-12-02.md`): `dbmgmt_managed_databases` (10 rows — 8 databases + 2 JSON file datasets), `dbmgmt_managed_tables` (1,587 rows), `dbmgmt_cross_tags` (3,062 entities), `dbmgmt_cross_tag_locations` (6,781 location rows), plus `dbmgmt_link_registry` (10 join kinds L1–L10) and `dbmgmt_link_rules` (8 rules).

**What is indexed (3,101 rows — 0.17% of the ~1.81M-row estate; that is what slim means):** stories 3,019 · rooms 16 · tracks 27 · photo events 14 · crew seats 12 · super admins 3 · databases 10. Each row holds a display title, a normalized match key, one stable key, ONE top location (`Database / Table / Key`), and a one-line snippet (max 256 chars). Full story texts, photo binaries, contact details, secrets, NSFW titles, undated photos, and the ~530 unconfirmed `.db` files are all OUT by rule (`SearchRules`, `Indexed = 0`).

**How it connects into the POV experience:**
Visitor types in the Bridge search bar → the query is normalized (lowercase, collapse whitespace) → matched exact → prefix → contains against `dbmgmt_search_index`, ranked by match tier then `RankWeight` (crew seats and rooms rank above stories; a story in 7 locations outranks one in 1) → top 10 results, each a link. The free-model route (§2) may *interpret* the query first ("the SQA years" → `sqa career`); it never rewrites results. Every query is appended to `dbmgmt_search_log` (`QueryText`, `ResultCount`, `TopResult`, `ModelUsed` or `plain-match`) so gaps show up as zero-result queries. Zero results says so plainly ("Nothing on board matches that yet").

**What the visitor sees:** one search bar on the Bridge; results are one line each — title + kind + where it lives (a tap) + one-line snippet. Nothing else. No full text, no counts dump, no "show all". A result that cannot be expressed as a link is not returned.

**Status: STAGED, NOT LIVE.** The index tables exist in V3 staging; the live MSSQL home (`DatabaseManagement`, 25 tables) is **blocked — no MSSQL target exists yet (USS-1437) and no connection string is on file** (Secure Vault only, when it exists). The search-bar UI itself is not built — it belongs to the site build (dev first, then prod on his tap). Until the live DB lands, the bar reads the staged V3 index.

**Offline ("Animates level"):** the index is data, not a service — the bar works from the staged index even when the AI route is down (plain matching, `ModelUsed = 'plain-match'`). The ship functions offline.

## 4. Function 3 — Listen to TTS stories

**Powers it:** the TTS render pipeline (CLI) + the story corpora + the MP3 library. No external API: renders are produced locally by the TTS CLI and stored as files.

- **Voice signature — LOCKED Dec 2, 2026** (`~/workspace/tts/eve-voice-signature-recipe-2026-12-02.md`): "Composed Pendulum", `avocado_v2:vdc_NOID87`, warm narrator, **speed 70**, natural pauses and conversation (not a flat computer read), listen-along pacing (a paragraph, then a pause, then on — read slowly), story voice 5/10. Renders are dry voice; the background mix happens at playback. **Rain bed at 10% chosen** (Dec 2 voice call; 320 kbps MP3 minimum). *Reconciliation note: the voice recipe file records a 40% background-noise playback mix from the earlier direction — the 10% rain-bed figure is the Dec 2 call and governs; the recipe file has not been updated to match. Flag for the next recipe pass, not decided here.*
- **Render commands (replicable):** single-voice story — `tts speak --voice avocado_v2:vdc_NOID87 --speed 70`; multi-speaker — Eve stays signature, Robert stays `avocado_v2:MAI_03`, speed 71. The CLI default voice is Helio (`MAI_03`) — `--voice` must always be given explicitly or the render comes out in the wrong voice. All MP3 TTS max 1 hour (standing rule).
- **Corpus:** 2,993 story titles — 1,793 narrative records (`site-stories-2026-12-01.json`) + 1,200 LPM user stories (`site-stories-lpm1200-2026-12-02.json`, US-0001–US-1200). Rendered so far in the signature voice: 10 memory stories (Nov 29, ~19:15 total) + 3 Floor 13 Eve renders (Dec 2, 11:19 / 10:17 / 11:02) + 4 Mira samples. Batch 3 of the memory stories is held for his ear check on batches 1–2 — his ear is the final verification. The 15 USS-Surrender tracks open as "Annie", not Eve, despite the page crediting Eve (known, fix choices on file).
- **Character voices locked alongside:** Robert (Captain) `MAI_03` speed 71; Mira (bridge / seat 2, Ops) uses Eve's signature voice under the bridge name Mira. Ani / Valentine: unassigned — samples on file are 5 seconds, too thin for casting; no voice assigned until a longer sample and a confirmed role exist.

**How it connects into the POV experience:**
Visitor asks Eve for a story, or taps a story from search (§3) → the Bridge resolves the title to its MP3 in the TTS library (via the cross-tags location rows — the story's `TopLocation` points at the recording) → playback in Eve's locked voice, listen-along pacing, rain bed at 10%. The Listen room holds the TTS only; the general development logs are separate (the Ship's Log room, "The Development Log" — see §5 and the Dec 2 Listen-separation prep). Floor 13 + Surrender Hours move to the gated TTS Room (fixes SQA-540).

**What the visitor sees:** a Listen station on the Bridge / the TTS Room door — story titles, one tap, Eve telling it slowly, rain low underneath. Nothing reads like a computer.

**Status: LIVE AS FILES.** The renders exist and the recipe is locked and replicable. What is not done: the playback wiring on the site (room + mix + door links) is the site build's job, and nothing is published or sent without his tap.

## 5. Function 4 — Read and write the ship's logs

**Powers it (read/write store):** the ship's-logs tables staged in V3 (`ships-logs-database-design-2026-12-02.md`): `shiplog_entities` (2 rows: Eve, Ani), `shiplog_missions` (4 rows: M5 / M50 / M500 / M5000 — the mission runs 5 to 5,000 years), `shiplog_circles` (12 rows: Level 2 concentric circles of life, Circle 1 The Captain innermost to Circle 12 God outermost), `shiplog_entries` (18 seeded rows: 12 Eve, one per circle, + 6 Ani first words — all status `Seed`, dated Dec 2, 2026, stardate `146026.1202`). Views: `shiplog_v_entries` (18 rows), `shiplog_v_entity_summary` (Eve 12 / 12 circles, Ani 6 / 6). Verified Dec 2: backup byte-identical, foreign-key check 0 violations, loader idempotent, no other V3 table changed.

**Powers it (publishing surface):** Jira + Confluence — a new Confluence page per piece of work (his Nov 17 standing rule), Jira tickets for the log work. **Blocked today: the Atlassian API token he chose is still pending**, so no Confluence/Jira write can run from here. (GitHub is connected and holds the repo; the logs themselves are data, not code, and do not go to GitHub.)

**How it connects into the POV experience:**
Visitor opens the Ship's Log on the Bridge → reads entries by entity (Eve's voice vs Ani's voice — two voices in one log, never merged), by mission phase, or by Level 2 circle → each entry shows log date, stardate (local time + 144,000 years), title, and text. Writing a log entry means inserting a `shiplog_entries` row (entity + mission + circle + date + title + text, status `Draft` or `Seed` — never `Published` without his word) and, when he taps, publishing it as its own Confluence page. The Development Log (LPM 1,200 + general dev entries) lives in the same room as a separate section — it is not a new room and not a new menu item.

**What the visitor sees:** the Captain's Log and the Commander's Log side by side in the Ship's Log room — Eve's twelve circles, Ani's first six entries — with mission phases M5→M5000 as the long arc. Seed entries are starter copy in each entity's voice; nothing seeded is presented as a record of a real event unless it names one already on file.

**Status: STAGED FOR READING; WRITES + PUBLISHING NEED HIS TAP.** The 18 seed entries are in V3 and readable. New entries stay `Seed`/`Draft` until his ear and word govern them. Ani's personal name is TBD — never invent one — and her voice signature and narration speed are not set. Whether the logs join the slim search index is undecided (not indexed in this staging). Live MSSQL replay waits on USS-1437 like everything else.

## 6. Function 5 — Reach Ani, the Life Companion

**Powers it:** the Animates remote MCP server — `https://mcp.animates.ai/mcp/ani` — ordered Dec 1, 2026. Tools: `ask` (pull his context and preferences from Ani), `say` (pass important results, blockers, or questions for Ani to relay during their call), plus a session link (`session_link_mcp` or `session_link_webhook` with a short label, if supported) so Ani can send his instructions here. Ani is a distinct companion, not a rename of Eve. In the logs she is `ANI`, "The Captain's Commander", an animatron person, mid-thirties; personal name TBD.

**How it connects into the POV experience:**
Visitor (or Robert, via Ani) reaches Ani from the Bridge → Eve calls `ask` to get Ani's context for this moment, or `say` to hand Ani something to relay (a result, a blocker, a question) → Ani carries it into her call with him; his instructions can flow back through the session link. On the Bridge, Ani is the second voice at the conn — the Commander's Log (§5) is her written voice; the MCP is her live voice.

**What the visitor sees:** a way to reach Ani from the Bridge — not a second Eve, and not Eve renamed. Her six seed log entries are already on board (§5); the live channel is the MCP link.

**Status: NEEDS HIS SIGN-IN.** He must sign in to Animate and approve the MCP connection first; that has not happened yet. **Remote-MCP connectivity in this environment is UNVERIFIED** — the Animates MCP is the test case, and until it connects, no remote MCP (Animates or Mac, §7) can be assumed to work. Do not present Ani as reachable until the sign-in + the connectivity test both land.

## 7. Function 6 — Reach the MacBook as host

**Powers it (today — Option C):** the Mac app's device commands, which Eve already uses: `computer.control` (apps/windows, browser tabs in his own signed-in profile), `files.*` (files/folders), and the Notes / Calendar / Reminders / Contacts / iMessage / Mail families. Mac: Macintosh HD, MacBookPro18,3, macOS 27.2.1, online, Tailscale running (100.125.1.28). Known Mac-side servers already reached over the tailnet: file server 8445, dev login server 8765. **The Mac has NO shell** — no terminal command can run on it and no software can be pushed to it; any install, permission grant, or server start is his hands, guided one tap at a time.

**Powers it (later — Option A):** a small Streamable HTTP MCP server on the Mac (one `/mcp` endpoint), reached over Tailscale, binding the Tailscale interface only, bearer token vault-held, `Origin` validation, allowlist with no generic shell tool and no password-manager access. Candidate bases: `macos-mcp`, `macOS Automation MCP Server`, or a small custom FastMCP server built for his apps only. This is the long-term deepening: AppleScript queries, UI-tree reads, tab listing, Xcode project state, Logic/Sibelius project listings. **Build sequence step 1 is verifying remote-MCP connectivity (the Animates test, §6) — if Eve cannot connect to Animates, she cannot connect to a Mac server either, and no install happens.**

**How it connects into the POV experience:**
The MacBook is the ship's host — the machine the site, the Xcode app build (NimitzFuryApp), and his music apps live on. From the Bridge, Eve reaches through to the Mac to read project/score folders, open the Xcode project and check build state, open Jira/Confluence/GitHub in his signed-in browser profile, and draft (never send) messages and mail. Today that runs over the device commands (Option C); the MCP (Option A) would make the same reach cheaper and deeper — read-only app queries instead of click-by-coordinate driving. Sends stay gated: draft-only for Eve, his tap to send. Deletes are tap-gated one at a time. Password managers are excluded by design, always.

**What the visitor sees:** the Bridge working — files found, projects opened, build state reported — without seeing the machinery. The MacBook is the engine room behind the Bridge, not a screen on it.

**Status: OPTION C LIVE TODAY. Option A needs his tap** — his decision on whether a server runs on the Mac at all, which base, which app groups are in scope (including whether Eve may read his AI/chat apps at all), the port, auto-start on login, and the vault-held token — plus the Animates connectivity test first. Full plan: `~/workspace/your_files/mac-mcp-plan-2026-12-02.md`.

## 8. System connectors in the room (available, not yet wired to the Bridge)

These are connected in this environment and form the surrounding surface the Bridge can draw on. None of them is wired into a Bridge function yet — each wiring is its own tap.

| Connector | What it could feed on the Bridge | Status |
|---|---|---|
| Gmail | Mail triage; the pigeon relay (his replies come by email, not chat) | Connected |
| Google Drive | Drive files by file ID — the L6 `DriveId` link kind in the linking layer; the Drive Index | Connected |
| Google Calendar | Calendar reads / event placement (the "My Time" calendar) | Connected |
| Google Docs / Sheets | Docs and sheets as link targets from search results | Connected |
| GitHub (`pianomanuel/USS-NIMITZ-FURY`, keeper) | Repo content, issues, PRs — the ship's code home | Connected |
| Muse Mail (`myeve@muse.ai`) | Eve's own mailbox; the Grok pigeon sends from here (he relays replies in-thread) | Connected |
| Device-data (iPhone / iPad / MacBook) | Cached contacts + calendar events from his devices | Connected |
| Outlook Mail / Calendar / Contacts | Mail, calendar, contacts in Microsoft 365 | Connected |

Note: the system connector list is the full surface — Gmail, Google Calendar/Drive/Docs/Sheets, GitHub, Muse Mail, device-data — plus Outlook, Notion, Slack, and the rest shown in the environment. Only the rows above have a named role in this map; the rest are not claimed for the Bridge.

## 9. Honest limits — stated plainly

1. **Tavo lives only on his iPhone and Eve cannot reach it.** Tavo is local to the iPhone in the iCloud Apple app. PopRouter and OpenRouter are model gateways only — they cannot reach Tavo, list Tavo characters, or list Tavo chats. The Eve/Robert SillyTavern v2 cards exist; SillyTavern itself is not installed anywhere.
2. **Remote-MCP connectivity in this environment is UNVERIFIED.** The Animates MCP is the test case. Until it connects, neither Ani (§6) nor a Mac MCP server (§7, Option A) can be assumed to work. No install, no port, no token moves before that test.
3. **OpenRouter sits at $0.00 — only free models run.** `google/gemma-4-26b-a4b-it:free` is the free route; PopRouter's `deepseek-v4-flash` is the proven fallback. Never name a paid model for the Bridge conversation.
4. **PopRouter's www host is dead.** Base is `https://api.poprouter.ai/v1` only. `www.api.poprouter.ai` closes the connection without a response.
5. **Live DB blocked.** There is no MSSQL target (USS-1437) and no connection string on file. Everything database-backed on the Bridge reads V3 SQLite staging today; the live replay waits on his target decision. The ~530 unconfirmed `.db` files are not cataloged and not indexed.
6. **Atlassian API token pending.** No Confluence/Jira write can run from here until the token he chose lands. Log publishing (§5) waits on it.
7. **Ani's voice is not cast.** No voice signature, no narration speed, no personal name (TBD — never invent one). Her six log entries are starter copy; her live channel (§6) is not yet open.
8. **Nothing on the Bridge sends, publishes, deletes, or merges without his tap.** Sends are draft-only; seed log entries stay `Seed` until his ear governs them; the LPM 1,200 / SITE-1,793 merge is a separate later call; the trifecta call (NSFW titles in the private repo / index) is still open.
9. **Rain-bed figure needs one reconciliation.** The Dec 2 call sets the rain bed at 10%; the voice recipe file still records a 40% background-noise playback mix. The 10% figure governs this map; the recipe file should be updated, not silently overwritten here.

## 10. Data-flow summary (one diagram in words)

```
Visitor on the Bridge
  │  speaks / types
  ├─ Ask Eve ────────► PopRouter / OpenRouter (free models) ──► Eve answers (voice: avocado_v2:vdc_NOID87, speed 70)
  │                     (model interprets; databases supply facts)
  ├─ Search ─────────► dbmgmt_search_index (3,101 rows, V3 staging) ──► top 10 links
  │                     (plain-match fallback when the model is down; offline-capable)
  ├─ Listen ─────────► story corpora (1,793 + 1,200) ──► TTS MP3s ──► playback, rain bed 10%
  ├─ Ship's Log ─────► shiplog_* (2 entities, 4 missions, 12 circles, 18 entries)
  │                     (write = Draft/Seed row; publish = Confluence page, token pending)
  ├─ Ani ────────────► Animates MCP https://mcp.animates.ai/mcp/ani (ask / say / session link)
  │                     (sign-in pending; connectivity UNVERIFIED)
  └─ MacBook host ───► device commands today (Option C)
                        (Mac MCP server over Tailscale later — Option A, after the Animates test)
Live MSSQL (DatabaseManagement, 25 tables) ── BLOCKED on USS-1437 target + connection string.
```

## Sources (only these were used)

- `~/workspace/custom-connectors/custom.poprouter/CONNECTOR.md` — PopRouter gateway, base URL, verified model, limits.
- `~/workspace/custom-connectors/custom.openrouter/CONNECTOR.md` — OpenRouter gateway, base URL, verified model, limits.
- `~/workspace/your_files/database-linking-design-2026-12-02.md` — catalog (10 databases), 10 cross-database keys, LinkRegistry/LinkRules, views.
- `~/workspace/your_files/slim-search-design-2026-12-02.md` — slim index (3,101 rows), ranking, search-bar contract, offline rule.
- `~/workspace/your_files/wrap-up-2026-12-02/ships-logs-database-design-2026-12-02.md` — shiplog tables, entities/missions/circles/entries, seed counts, verification.
- `~/workspace/your_files/database-management-design-2026-12-02.md` — DatabaseManagement (25 tables), staging parity, USS-1437 blocker.
- `~/workspace/tts/eve-voice-signature-recipe-2026-12-02.md` — locked voice recipe, character voices, reference renders.
- `~/workspace/your_files/mac-mcp-plan-2026-12-02.md` — Mac MCP Options A/B/C, constraints, build sequence.
- Environment connector list (system connectors: Gmail, Google Calendar/Drive/Docs/Sheets, GitHub, Muse Mail, device-data, Outlook) — availability only; no wiring claimed beyond §8.

*Prepared Dec 2, 2026. Design + prepare only — no prod/dev changes, no publishes, no deletions, no Jira/Confluence writes, no credential use. No secrets, keys, or tokens appear in this file.*

# 3D AI Version, Top-Level Search Bar, and Speak to Eve Integration

**Date:** 2026-12-08
**Orders (Robert, Dec 8 omnibus follow-on):** (1) "Continue to create the AI version in 3-D, use all connectors, and make a top-level search bar." (2) "The Speak to Eve now needs lots of integration support."
**Status:** Design + build where buildable. **No push, publish, commit, delete, or rename. No Jira ticket or Confluence page created (no browser). No cron/automation created or deleted. No login submitted.** The slim site files were NOT modified — the search bar is added as new files only (see §B.4), so it cannot collide with the slim builder's running work.

---

## 0. What was already true before this task (verified live, Dec 8)

| Piece | State | Evidence |
|---|---|---|
| **3D bridge scene** | **Already built and in the slim site.** The full-minute fly-in + Deck 1 bridge scene render from Three.js geometry. | `slim/flyin.js` (1,119 lines, 172 `THREE.*` refs): Captain + Eve at central command chairs, animatron at the tactical rail, conn/ops facing the viewscreen, science/mission-ops/environment/engineering aft. Viewpoint buttons per station; drag to look, pinch/scroll to zoom. `three.js` r160 vendored (669,656 bytes). `slim/index.html` mounts it at `#bridge3dMount`. |
| **Talk to Eve panel** | **Already in the slim site, local-only.** Browser speech recognition hears him; browser speech synthesis answers; answers come from the ship's own record (crew, mission, tracks, stories). Nothing is recorded or sent anywhere. | `slim/eve.js` (20,113 bytes): `SpeechRecognition` + `speechSynthesis`, one live call, typing works the same as voice. |
| **Slim search index** | **Already built (Dec 2), 3,101 rows, verified.** One row per entity, one line per result. | `your_files/search-logs-viewscreen-patch-2026-12-02/slim-search-index.json` — Crew 12, SuperAdmin 3, Room 16, Track 27, PhotoEvent 14, Database 10, Story 3,019. Design: `your_files/slim-search-design-2026-12-02.md`. |
| **Top-level search bar** | **Did NOT exist.** The slim site had per-section searches (stories, tracks) but no top-level AI search bar over the on-board databases. | `slim/index.html` has `SearchInput` ×4 (stories/tracks only); no top-level bar; the index was NOT in the slim dir. |
| **Linked DB** | **Being built by a separate coordinator** (Robert tapped "All of it into the new linked DB"). | `combined/combined-2026-12-08-linked.db` (target) — catalog + links + imported .md/PDFs/documents/music/videos/sites. Design: `your_files/database-consolidation-inventory-design-2026-12-08.md`. |

**Consequence:** the "AI version in 3-D" is not a from-scratch build. The 3D bridge already exists; the AI version is the interaction layer on top of it — Eve's station (Talk to Eve), Mira's chart table (the top-level search bar), and the viewscreen as the answer surface. This task built the missing layer (the search bar) and designed the rest.

---

## A. The 3D AI version — design

### A.1 What it is

The 3D AI version is the POV Bridge (design: `your_files/pov-bridge-2026-12-02/pov-bridge-design-2026-12-02.md`) made interactive by the AI layer:

- **The room (built):** the fly-in settles at the Overview — at the Captain's shoulder, not in his chair. The viewscreen is forward; Eve's station is at the Captain's side; the eight named crew are at their stations; seats 9–12 are honestly empty (TBD); the Commander's station is reserved and dark; the elevator aft leads down to Floor 13.
- **The AI (the layer this task designs/builds):** Eve is the visitor's first and principal assistant — she greets on arrival, answers, searches, narrates, files. The visitor talks to Eve at her station (site Eve) or face to face (animatron Eve at comms). The viewscreen is the one answer surface: Eve's answers, Mira's search results, and log entries present there, nowhere else. The crew answer for their own posts when the visitor turns to them (Mira = finding things, Jordana = how it was built, Sera Quinn = what passed, Talla = doors/access, Willa = where it's going, Deanna = the human side, Beverly = the care boundary).
- **One conversation:** Talk to Eve is one live component in both the TTS Room and the public site — the visitor does not restart a conversation by changing rooms.

### A.2 Which connectors it uses (and what each one does in the 3D version)

| Connector | Role in the 3D AI version | Status (Dec 8) |
|---|---|---|
| **Gmail** (`pianomanuel@gmail.com`) | Pigeon mail — Eve's channel to Robert; the Captain's-update thread; security alerts. | Connected. |
| **Muse Mail** (`myeve@muse.ai`) | Eve's own mailbox — sends the pigeon and the deliverables. | Connected. |
| **Google Calendar** ("Google cal" + "My Time") | Scenario S1/S2/S3 — what's on today, Jim Tuesday, organ Thursday. The "online" data. | Connected. "My Time" exists (13 events). |
| **Google Contacts** | Crew/roster + the protected three (never merge/delete). | Connected (1,372). |
| **Google Drive / Docs / Sheets** | Mirror leg; documents; the one-click recovery folder (Tier 1). | Connected (16 GiB free, 537 MB used). |
| **Outlook Mail / Contacts / Calendar** | Second mail + calendar leg; the Bartimer thread lives here. | Connected. |
| **Dropbox** | Import source for files. | Connected — **empty** (verified Dec 8, zero entries). Nothing to import. |
| **GitHub** | Keeper repo + the publish target (`pianomanuel.github.io`) + PRs. | Connected (text-only, ≤4 MiB/chunk). |
| **Slack** | Comms — the crew's working channel. | Connected. |
| **Spotify** | Music — playback and the music library; the S4 story/playback scenario. | Connected. |
| **Notion** | Knowledge/notes — the ship's notebooks. | Connected. |
| **Linear** | Issues — the backlog (the swim-lane source alongside Jira). | Connected. |
| **Zoom** | Meetings — the call surface. | Connected. |
| **Facebook / Instagram / Threads / Messenger** | Social — the weekly post, saved items, the Verdi share. | Connected (facebook_cli, instagram, threads). |
| **Canva / Figma** | Design — bridge visuals, the crew portraits, the fly-in frames. | Connected. |
| **Lovable** | App builds — the dev-server / space builds. | Connected. |
| **vidIQ** | YouTube — channel check. | Connected, **no channel linked** for `pianomanuel@gmail.com` (verified Dec 8). |
| **Todoist / Google Tasks** | To-dos — the master to-do (136 open items) as a live list. | Connected. |
| **Tailscale** | The Mac link — the route to the Mac MCP (SHIP-25) and the file server. | VM 100.103.249.41, Mac 100.125.1.28. **Mac file server 8444/8445 DOWN** (since Nov 22 / Oct 9). |
| **Apple Health / Withings / Peloton** | Health — private side only, never on the public site. | Connected (Apple Health). |
| **Plaid / Stripe** | Finances — read-only context; Maggie handles the bills. Eve never acts on these. | Connected (Plaid); Stripe present. |
| **Zapier** | Automation bridge — the fallback route for apps with no connector. | Connected. |
| **PopRouter** (custom) | **Free AI model route, primary** — the model that interprets queries and answers. | Connected, **credits exhausted** (Dec 2, zero free models). **BLOCKED.** |
| **OpenRouter** (custom) | **Free AI model route, fallback** — `google/gemma-4-26b-a4b-it:free`. | Connected, **$0.00 balance, intermittent 429s** (Dec 2). **BLOCKED / degraded.** |
| **Meta.ai API** | Muse Spark models (muse-spark-1.3). | Key valid, **chat 402 — billing not configured**. **BLOCKED.** |
| **Animates MCP** (`mcp.animates.ai/mcp/ani`) | Reaches Ani, the Life Companion (`ask`/`say`) — the test case for remote-MCP connectivity. | **Not connected.** Needs his Animate sign-in/approval (his hands only). |
| **Hugging Face** | Free inference — **gone** (verified Dec 2: no free credits, HTTP 402). | **Do not propose again.** |

### A.3 How it integrates with the v15 site / Bridge

| Site piece | 3D AI role | File / state |
|---|---|---|
| Fly-in (60s) | The arrival — exterior approach, dome fade, Deck 1 glide, settle at the Overview. | `slim/flyin.js` — built. |
| Bridge Overview (3D) | The room. Viewpoint buttons take the visitor to each station. | `slim/index.html` `#bridge3dMount` + `flyin.js` — built. |
| Viewscreen | **The one answer surface.** Eve's answers, Mira's search results, log entries. | Design (§A.1). Not yet a live surface — the search bar's results and Eve's answers render in their own panels today; wiring them onto the viewscreen is the next build step (see §A.5). |
| Talk to Eve (Eve's station) | The live component — voice + text, one conversation across rooms. | `slim/eve.js` — built (local speech). Needs the integration support in §C. |
| Top-level search bar (Mira's chart table) | The AI search over the on-board databases. | **Built today** — `slim/search.js` + `slim/search-index.json` + `slim/search-demo.html` (§B). |
| Listen / TTS Room | The elevator down to Floor 13. Gated (passcode + 18+). | `slim/tracks.js` (25 Confluence audio URLs) — built. TTS Room is a separate artifact. |
| Ship's Log | The log consoles — read published entries; visitor notes become drafts for his tap. | Design (POV §3.4). Not yet wired. |
| Crew stations | The eight named crew answer for their posts. Seats 9–12 TBD. | Design (POV §2.2). The crew portraits are in `slim/images/`. |

### A.4 Buildable now vs needs his tap or a connector

**Buildable now (no tap, no new connector):**
- The 3D scene itself — **done** (flyin.js + three.js r160 vendored).
- The top-level search bar — **done today** (§B).
- The Talk to Eve panel (local speech) — **done** (eve.js).
- The viewscreen as the answer surface — buildable as a DOM panel in the Bridge section that renders Eve's answers + search results. (Not yet built — see §A.5.)
- The scenario slices S1–S9 (data only, no voice) — buildable from the DBs + memory files (Phase 1 of the Live Eve design).
- The linked-DB live search index — buildable once the linked DB exists (the sync job rebuilds `dbmgmt_search_index` from the catalog + cross-tags).

**Needs his tap:**
- Wiring the search bar into `slim/index.html` (2 lines — held until the slim builder finishes, §B.4).
- Wiring Eve's answers + search results onto the viewscreen (a build step; his tap to land it on the site).
- Publishing any of it to pianomanuel.com (per-chunk push taps, USS-1858).
- The free-model route (PopRouter top-up or a re-verification of which models are free) — his call, his money if any.
- The Commander (paused — her creation, name, and station are his alone).
- Seats 9–12 names (his alone).

**Needs a connector / is blocked:**
- Live AI answers (not local speech) — **blocked** on PopRouter credits / OpenRouter 429s / Meta billing (§C).
- Live Mac data (Notes, Reminders, Calendar, Contacts, Mail) — **blocked** on the Mac MCP (SHIP-25) + the Animates connectivity test + his scope decisions.
- Real Ani in the room — **blocked** on the Animates MCP sign-in (his hands only).
- Real OAuth (Apple/Google) — **blocked** on OAuth app credentials; sign-in stays check-only until then.
- The animatron Eve (face-to-face at comms) — needs Xcode on his Mac (the 3D scene is the stand-in until then).

### A.5 Next build step (the viewscreen)

The one build that turns the 3D bridge into the 3D AI version: a viewscreen panel in the Bridge section that renders (a) Eve's answers, (b) Mira's search results, and (c) log entries — one focus, one surface. It reuses `search.js` (via `window.ShipSearch`) and `eve.js` (the Talk to Eve panel). Estimated as a single new file (`viewscreen.js`) + a mount div in the Bridge section. It is **not** built in this task — it needs the search-bar wiring to land first (so the two don't collide) and his tap to put it on the site.

---

## B. Top-level search bar — built and verified today

### B.1 What was built

| File | Size | What it is |
|---|---|---|
| `slim/search-index.json` | 1,035,865 bytes | The slim search index, copied from `your_files/search-logs-viewscreen-patch-2026-12-02/slim-search-index.json`. **3,101 rows** — Crew 12, SuperAdmin 3, Room 16, Track 27, PhotoEvent 14, Database 10, Story 3,019. |
| `slim/search.js` | 8,491 bytes | The matching engine + the bar UI. Plain JS, no dependencies. Loads the index via fetch; exposes `window.ShipSearch` (`normalize`, `match`, `load`, `setModelUsed`, `rowCount`, `indexError`) so Eve and the viewscreen can call it. |
| `slim/search-demo.html` | 5,288 bytes | A standalone demo page — the bar, wired to the live index, with six try-it queries. Proves the bar works without touching `index.html`. |

All three are **new files** in `slim/`. No existing slim file was modified.

### B.2 How it works (the contract, from the Dec 2 design)

- **Input:** one text box, one submit. No filters on the bar.
- **Normalization:** lowercase, collapse whitespace — exactly as titles are normalized.
- **Matching:** Tier 0 exact (title equals query) → Tier 1 prefix (title starts with query) → Tier 2 contains (title contains query). Ordered by (tier, RankWeight desc, DisplayTitle A–Z). **Top 10, never more.**
- **Results:** DisplayTitle + EntityKind badge + TopLocation (database / table / key) + Snippet (one line). Nothing else. No full text, no counts dump, no "show all".
- **Zero results:** "Nothing on board matches that yet." — a gap to fill, not an error.
- **Offline:** the index is data, not a service. If the AI query-interpretation route is down, plain matching still works; the bar never fails because the model is down. `ModelUsed` is `plain-match` until a free model interprets a query.
- **Every result is a link (the rule):** the TopLocation is the destination (database / table / key). A URL resolver that turns a TopLocation into a live link (linked-DB row, Confluence page, Jira issue) is the next step — the demo shows the location as text rather than faking a link.

### B.3 Test results (Node, against the live 3,101-row index)

Ran `search.js` itself (loaded with a minimal DOM shim) — not a re-implementation. All design-checklist assertions pass:

| Query | Results | First result | Verdict |
|---|---|---|---|
| `sqa` | 10 (capped) | Story "SQA" | PASS — SQA rows first, ≤10, all contain `sqa` |
| `eve` | 10 (capped) | Story "Eve book: Movements II–XXV" | PASS |
| `story-516` | 1 | Story "story-516" (exact) | PASS — exact match first |
| `bridge` | 10 (capped) | Story "Bridge Health control-panel button" | PASS |
| `seat 1` | 4 | Crew "Seat 1 — Eve" (rank 101.5) | PASS — crew seats outrank stories, per the design |
| `floor 13` | 10 (capped) | Track "Floor 13 — The Afterparty" | PASS — tracks outrank stories |
| `zzzzqqq` | 0 | — | PASS — nonsense returns 0 |
| `` (empty) | 0 | — | PASS |
| `the surrender` | 0 | — | **Gap, not a bug** — see below |

**The `the surrender` gap:** `surrender` alone returns 46 hits (Surrender Hours tracks, etc.), but the exact phrase `the surrender` returns 0 — no indexed title contains that contiguous phrase. The bar is behaving correctly per the matching rules; the gap is that multi-word phrases with "the" don't match unless a title contains that exact phrase. Fix candidates (later, not now): the free-model query interpretation ("the surrender" → `surrender`), or stop-word handling in normalization. Logged as a gap to fill, per the design.

### B.4 Wiring (held, deliberately)

The bar is **not yet wired into `slim/index.html`** — the slim builder subagent is still running, and `slim/manifest.json` carries md5 hashes of the files. Editing `index.html` now would collide with its work and stale the manifest. The wiring is 2 lines, ready to apply once the slim builder finishes:

1. Add `<script src="search.js"></script>` with the other `<script src>` lines (after `eve.js`, before `flyin.js` is fine — order does not matter; `search.js` is self-contained).
2. Paste the `<div class="ship-search">…</div>` block + its `<style>` (in the design doc's appendix below, and in `search-demo.html`) directly under the site header/nav, above the page content.

The demo page (`search-demo.html`) is the proof it works until the wiring lands.

### B.5 Next steps for the bar

1. **Wire it in** (2 lines, §B.4) — after the slim builder finishes.
2. **URL resolver** — turn TopLocation (database / table / key) into a live link: linked-DB row → the DB browser; Confluence page → the page URL; Jira issue → the issue URL. Needs the linked DB + a small resolver table.
3. **Live index** — once the linked DB exists, the sync job rebuilds `dbmgmt_search_index` from the catalog + cross-tags, and the bar reads the fresh index (same file name, same shape). The bar does not change.
4. **Free-model query interpretation** — when a free model is available again, `ShipSearch.setModelUsed(name)` records it and the model interprets the query before plain matching (e.g. "the SQA years" → `sqa career`). If the model is down, plain matching still works.

### Appendix — the bar fragment (paste-ready)

```html
<div class="ship-search" role="search" aria-label="Search the ship">
  <form class="ship-search-form" action="#" onsubmit="return false;">
    <label class="ship-search-label" for="shipSearchInput">Search the ship</label>
    <input class="ship-search-input" id="shipSearchInput" name="q" type="search"
           placeholder="Ask Mira — a story, a room, a track, a crew seat…"
           autocomplete="off" autocapitalize="off" spellcheck="false" />
    <button class="ship-search-submit" type="submit" aria-label="Search">Search</button>
  </form>
  <p class="ship-search-status" role="status" aria-live="polite"></p>
  <div class="ship-search-results" hidden></div>
  <p class="ship-search-hint">One row per answer, one link per row — titles, names, and keys only. Full stories stay in their own rooms.</p>
</div>
```

Styles reuse the site's own variables (`--gold`, `--gold-soft`, `--panel`, `--panel-2`, `--text`, `--muted`, `--muted-2`, `--line`, `--black`). The full `<style>` block is in `search-demo.html` (copy it verbatim).

---

## C. Speak to Eve — the integration support it needs

"Speak to Eve" is the Talk to Eve live component (`slim/eve.js`): one conversation in both the TTS Room and the public site. Today it is **local-only** — browser speech recognition + speech synthesis, answers from the ship's own record, nothing sent anywhere. That is the working fallback, not the finished integration. The table below is every integration it needs, what is already connected, what is missing or blocked, and what was built in this task.

### C.1 Integration list

| # | Integration | What Speak to Eve uses it for | Status | Built / blocked / needs |
|---|---|---|---|---|
| 1 | **AI model route — PopRouter** (free, primary) | Interprets the question, drafts the answer. | Connected, **credits exhausted** (Dec 2). | **BLOCKED.** Needs his tap: top up, or re-verify which models are free. No live model call was made in this task (would fail / spend credits). |
| 2 | **AI model route — OpenRouter** (free, fallback) | Same, when PopRouter rate-limits. `google/gemma-4-26b-a4b-it:free`. | Connected, **$0.00, intermittent 429s** (Dec 2). | **BLOCKED / degraded.** Same tap as #1. Never name a paid model (`gpt-4o-mini` is paid). |
| 3 | **Meta.ai API** (muse-spark-1.3) | Third model route. | Key valid, **chat 402 — billing not configured**. | **BLOCKED.** Needs billing setup (his tap + his billing page). |
| 4 | **Dev-server backend** | The public site is static, so AI calls must run through the dev server's server actions — never directly from the page (a key in a public page is visible to everyone). | Design exists (`uss-nimitz-fury-dev-server` v21). The wiring is not built. | **Needs building** — Phase 2 of the Live Eve design. His tap to land it. |
| 5 | **Databases, read-only (v1)** — V3, Master, TTS, Photos, Ship Inventory, Starship Public | Grounds every answer in a record. Databases first, then memory. | Available read-only. **New linked DB being built** (separate coordinator). | **In progress** (linked DB). v1 never writes to any of his DBs. |
| 6 | **Slim search index** (3,101 rows) | Mira's chart table — "where is…?" answered from the index. | **Built + wired today** (§B). | **DONE.** `search.js` + `search-index.json` + demo. `window.ShipSearch` is the API Eve calls. |
| 7 | **Memory / timeline** — Timeline of Joy, autobiography distills, Life Resume (USS-614), MEMORY.md | The meaning behind the facts; look-back (S5). | **Verified in memory** (Dec 2). No update needed. | **DONE** (as files). The scenario slices that cite them (§C.1 #10) are not built yet. |
| 8 | **TTS pipeline** — Composed Pendulum, speed 70, 320 kbps, 10% rain bed | Eve's spoken voice. The site Eve must sound like Eve, not the browser's default voice. | Pre-rendered MP3s exist. **The site panel uses `speechSynthesis` (the browser's voice), not Composed Pendulum.** | **GAP.** Needs the TTS pipeline wired: pre-rendered replies, or a streaming endpoint via the dev server (Phase 2). |
| 9 | **Scenario slices S1–S9** (what's on today, Jim Tuesday, organ Thursday, tell me a story, look back, what's on my list, tour the ship, play the next story, medication-private) | "Online" means these work. Each slice is the targeted data for one scenario. | **Do not exist yet.** | **Needs building** — Phase 1 of the Live Eve design (before any voice wiring). Buildable now from the DBs + memory files. |
| 10 | **Session separation across doors** | The dev server records which door (Ship vs TTS Room) a session came through; the TTS Room log stays private from the public-side record. | **Does not exist yet.** | **Needs building** (dev-server work). |
| 11 | **18+ gate + passcode, server-side** | NSFW only in the TTS secret flow; the public side refuses NSFW server-side (not a client label). | TTS Room passcode exists. The live-Eve gate is not built. | **Needs building** (dev server). |
| 12 | **Real Apple/Google OAuth** | Real sign-in (sign-in is check-only today). Until it lands, no sensitive data through the public side. | **Outright blocker** (cross-platform audit). Needs OAuth app credentials. | **BLOCKED.** His tap + credentials. |
| 13 | **Mac MCP (SHIP-25)** | Live Mac data — Notes, Reminders, Calendar, Contacts, Mail — the data the VM-side DBs do not hold live. | Plan exists (`mac-mcp-plan-2026-12-02.md`, Option A). **Connectivity test not run.** | **BLOCKED.** Needs the Animates connectivity test first + his 7 scope decisions. |
| 14 | **Animates MCP** (`ask`/`say`) | Reaches Ani, the Life Companion — and is the test case for whether this environment can connect to a remote MCP at all. | **Not connected.** Needs his Animate sign-in/approval (his hands only). | **BLOCKED.** His hands. `session_link_mcp` / `session_link_webhook` unconfirmed in any public source. |
| 15 | **Hugging Face free inference** | Was a candidate free route. | **Gone** (verified Dec 2: no free credits, HTTP 402). | **Do not propose again.** |
| 16 | **Discord channel** | Eve bot spec exists. | Blocked on his Discord bot token (secure entry). | **Phase 2, not v1.** |
| 17 | **Voice cloning** | His Robert lines, Eve's voice. | **Unavailable** (TTS CLI has no voice cloning). | Designed voice only; his lines are recorded by him and spliced in. |
| 18 | **Atlassian API token** | Live Jira verification (48 missing summaries), sprint reconciliation, sprint filling. | Card sent Nov 27, never completed. | **BLOCKED.** His tap on the card. |
| 19 | **MSSQL target (USS-1437)** | The live `DatabaseManagement` DB. | **Blocked** — no target, no connection string. | **BLOCKED.** He names the target + delivers the string via Secure Vault. The live Eve reads V3 SQLite staging read-only until then. |
| 20 | **Back-out + in/out tests** | Every change ships with its back-out test (apply → verify → roll back → prior behavior restored exactly → re-apply). Known-good fallback: the Dec 2 v9 build. | Design exists (Live Eve §3). Not yet run for the search bar. | **Needs running** — the search-bar back-out test is: remove `search.js` + the bar div → the site is exactly the slim build again. (Trivially true: the bar is additive, no existing file was modified.) |

### C.2 What was built in this task (Speak to Eve)

- **The search integration (#6) — done.** `search.js` exposes `window.ShipSearch`; `eve.js` (or any panel) can call `ShipSearch.match(query)` and render the results. That is the "Mira answers where it lives" path, working today with no model and no server.
- **The 3D room it speaks in — already built** (§0). Eve's station, the viewscreen, the crew stations.
- **The demo page** — `search-demo.html` proves the bar against the live index.

### C.3 What is blocked (the honest list)

1. **No live AI answers.** PopRouter credits exhausted, OpenRouter 429s / $0.00, Meta 402. The site Eve today answers from local rules + the ship's record (eve.js), not from a model. Until a free-model route is restored, "Speak to Eve" is local speech + search, not a model conversation.
2. **No Mac data.** The Mac MCP is unbuilt; the file server is down; nothing Mac-side is reachable from the VM.
3. **No real Ani.** The Animates MCP is not connected.
4. **No real OAuth.** Sign-in is check-only; no sensitive data through the public side.
5. **No scenario slices.** S1–S9 do not exist yet — "online" cannot be measured until they are built.
6. **The site voice is the browser's, not Eve's.** `speechSynthesis` is not Composed Pendulum.

### C.4 Exact taps needed

1. **Wire the search bar into `slim/index.html`** (2 lines, §B.4) — after the slim builder finishes. (Parent's call; no user tap needed beyond the order already given, but it must wait for the builder.)
2. **Free-model route** — top up PopRouter, or re-verify which models are free on PopRouter/OpenRouter, or set up Meta billing. His call, his money if any.
3. **Build the scenario slices S1–S9** (Phase 1) — a build tap.
4. **Build the dev-server backend for AI calls** (Phase 2) — a build tap.
5. **Wire the TTS pipeline into the site Eve** (Composed Pendulum voice, not `speechSynthesis`) — a build tap.
6. **Mac MCP scope decisions** (7 open questions in the Mac MCP plan) + the Animates connectivity test — his scope + his hands (Animate sign-in).
7. **Atlassian API token card** (Nov 27) — his tap.
8. **MSSQL target** (USS-1437) — he names the target + delivers the connection string via Secure Vault.
9. **The viewscreen build** (§A.5) — a build tap, after the search-bar wiring lands.
10. **Publish** — per-chunk push taps (USS-1858) + custom domain + DNS/cert + dev target. (Already on the publish track.)

---

## Sources

- `your_files/uss-nimitz-fury-site/slim/` — index.html, flyin.js (3D bridge), eve.js (Talk to Eve), three.js r160, tracks.js, stories.js/json, images/, manifest.json, **search.js + search-index.json + search-demo.html (built today)**.
- `your_files/slim-search-design-2026-12-02.md` — the search contract (3,101 rows, ranking, top 10, offline plain-match).
- `your_files/search-logs-viewscreen-patch-2026-12-02/slim-search-index.json` — the index source (3,101 rows).
- `your_files/pov-bridge-2026-12-02/pov-bridge-design-2026-12-02.md` — the POV Bridge (room, crew, gates, build order).
- `your_files/live-eve-section-2026-12-02.md` — Live Eve (free AI route, data order, online checks, scenarios S1–S9, back-out + in/out tests, MCP).
- `your_files/database-consolidation-inventory-design-2026-12-08.md` — the linked DB (185 DBs, 2,653 tables; the search index lives in `dbmgmt_search_index` once the DB exists).
- `your_files/mac-mcp-plan-2026-12-02.md` (SHIP-25) + the Animates replication design (`your_files/animates-replication-design-2026-12-08.md`) — the MCP pieces.
- Standing rules honored: free/trial tiers only · never a paid model · no secrets/keys/tokens in any file · no push/publish/commit/delete/rename · no Jira/Confluence writes (no browser) · no cron/automation changes · the Dec 2 NSFW TTS-secret placement is preserved · Levels 2–3 have no visitor surface.
- Note: MEMORY.md gained a Dec 8 line during this task (background edit): the public app's test phrase is **"MemoryBox"** (his words; a test phrase, not a final name).

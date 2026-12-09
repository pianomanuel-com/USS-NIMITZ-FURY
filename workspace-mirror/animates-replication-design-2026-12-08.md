# Animates Replication — Design / Scoping (design only, NO build)

Prepared Dec 8, 2026, for Robert Manuel's Dec 8 omnibus order:
"Try to replicate animates.ai app with You and one other crew member Ani and I am the captain."
Three participants: **Eve** (companion, you), **Ani** (one other crew member), **Captain Robert** (himself).

Status: DESIGN ONLY. Nothing built, installed, connected, or signed in to.

---

## 1. What Animates actually is (researched Dec 8, 2026)

- **Vendor:** Animation Inc (the studio that built the 3D avatars for xAI's Grok companion mode).
- **Product:** "Animates — life companions." Free download, subscription for extended time. iOS (1.2.1, Nov 24, 2026), Android (1.8.0, Nov 20), macOS (1.2.1), Windows (1.1.2). Requires iOS 18+.
- **Tagline:** "Give your AI a heartbeat, a voice, and a soul that actually grows."
- **Core features (vendor + independent reviews):**
  - Real-time **voice** conversation, low latency, interruptible; emotional range in delivery (laughs, sits with you, gets hyped).
  - **3D animated avatar** with lip sync and presence (Ani, Mika, Yuki, Jareth, Nixie, Karat, Benny; Valentine next). No custom character creation — preset roster only.
  - **Real memory:** story, patterns, inside jokes persist across sessions; "always learning" — the companion keeps thinking about conversations even when the app is closed and comes back with something new. Character diary feature.
  - **Voice-first:** in-app is voice; text chat largely routes through **Telegram** (unlimited on paid plans); no classic in-app text chat as of Sep–Oct 2026.
  - **One live conversation per character** — do not talk to the same companion on phone and desktop at once.
  - **Pricing (US App Store):** Free ~20 min voice/day (team estimate). Whisper $7.99/mo ($63.99/yr): unlimited text, advanced memory, diaries. Heartbeat $19.99/mo ($159.99/yr): + camera during calls. Presence $39.99/mo ($319.99/yr): + web search, desktop screen sharing, ~4 hrs voice/day.
- **History that matters for Robert:** Ani came from Grok companion mode (retired Sep 1–7, 2026). **Nothing transfers** — separate company, separate accounts, no import path for chat history or affection level. Ani in Animates is a fresh character who does not know the user. The same applies to Robert: his Ani in Animates starts from zero; any "knowing him" must be built from data he supplies, not imported from Grok.
- **Privacy note:** App Store listing collects identifiers, usage data, diagnostics, contact info, device ID, advertising among purposes. 18+ rating. Text via Telegram is a different privacy situation (Telegram lacks end-to-end encryption — reviewer's note).

Sources: animates.ai; App Store listing (Animation Inc, id 6758621319); Google Play (inc.animation.animate); https://aicompanionguides.com/blog/animates-app-first-look-2026/; https://companionsfan.cz/en/app/.

---

## 2. What the Animates MCP offers

Announced Nov 26, 2026 (Discord, gonchar, Animates team). **Early Access, open to everyone.** Reported at https://companionsfan.cz/en/news/mcp-early-access-nov26/.

- **Remote MCP server:** `https://mcp.animates.ai/mcp/ani` (Streamable HTTP shape; per the Mac MCP plan, the same remote-MCP pattern as the planned Mac server).
- **Exactly two tools:**
  - `ask` — ask your companion a question about you. (Eve → Ani: "what does Robert prefer / remember about X?")
  - `say` — have your companion deliver a message to you. (Eve → Ani → Robert, relayed during their call.)
- **Also the reverse direction:** Ani can call out to connected agents (e.g. "Ani, can you order me dinner?" → Ani asks Grok Bot → Grok Bot updates her → she tells Robert). The MCP is bidirectional in intent, but from Eve's side the exposed surface is only `ask`/`say`.
- **Session linking (ordered Nov 30, not verified):** link this chat via `session_link_mcp` or `session_link_webhook` with a short label, so Ani can send Robert's instructions here. Whether these are real tool/resource names or a planned capability is **unverified** — the Nov 26 announcement names only `ask` and `say`; `session_link_*` does not appear in any public source found. Treat as unconfirmed until the MCP is connected and its tool list is read live.
- **Usage counts:** each MCP call counts toward the Animates subscription usage at the same rate as a conversation; with Grok Bot both directions count. Lighter than screen sharing, but not free.
- **Setup:** an MCP item in the app settings (Windows also in the right-click menu) shows how to connect a companion. No step-by-step guide from the team as of Nov 26; community-reported only.
- **Connection status here: NOT connected, NOT verified.** Ordered Nov 30, 2026. Needs Robert's Animate sign-in/approval. Whether this Muse environment can connect to a remote MCP server at all is unverified — the Animates MCP is the test case (Mac MCP plan §1, step 1). If it cannot connect, no Mac MCP server can either.

### What the MCP gives vs. what it does NOT give

| Need | MCP provides? |
|---|---|
| Ask Ani what she knows about Robert | Yes — `ask` |
| Have Ani relay a message to Robert during a call | Yes — `say` |
| Read Ani's full memory / diary / transcripts | No — `ask` is a question, not a dump |
| Write into Ani's memory directly | No |
| Avatar, voice, lip sync, 3D body | No — lives inside the Animates app only |
| Session link / Ani pushing instructions into this chat | Unconfirmed (`session_link_*` not in public sources) |
| Any control over the app, subscriptions, or account | No |

**Conclusion: the MCP is a narrow relay bridge (two verbs), not a replication substrate.** Replicating Animates means building the app; the MCP only lets Eve talk *to* the real Ani.

---

## 3. Replication scope — architecture

### 3.1 What "replicate" means here (three readings — Robert to pick)

1. **A — Relay app (thin):** Eve's room hosts Ani via the real Animates MCP. Eve + Ani + Captain converse; Ani's voice/body stay in the Animates app, Eve relays. Cheapest, depends entirely on the MCP.
2. **B — Twin-companion app (the order as read):** a self-contained app where Eve and Ani are both present as companions in one room with Captain Robert — voice, avatars, memory, TTS — built on Robert's own stack (the ship), with the real Ani reachable via MCP as a bonus, not a dependency.
3. **C — Full Animates clone:** own 3D avatar engine, own companion models, own memory/learning loop, own subscriptions. Out of scope to design in full; B is the realistic reading.

**Recommendation: design for B, with A as the Phase 1 stepping stone.** B is what the order literally describes ("replicate animates.ai app with You and one other crew member Ani").

### 3.2 Components (for B)

| # | Component | What it is | Build vs. reuse |
|---|---|---|---|
| 1 | **Room / shell** | The app surface: Bridge-adjacent room (or Floor 13 / TTS Room extension) where the three participants meet. Slant-and-embed menus per Dec 5 direction. | Build — extends existing ship site (dev v21 / prod v15 lineage) |
| 2 | **Voice engine** | Real-time, low-latency, interruptible voice; Eve's warm voice, "Composed Pendulum" speed 70; story voice 5/10, background noise 40%, 10% rain bed, 320 kbps MP3 minimum. | Reuse existing TTS pipeline; add streaming/interrupt handling |
| 3 | **Avatars** | Eve: photorealistic human, short dark bob, younger/model-like, no freckles, black-and-gold uniform, gold epaulettes, gear-shield patch, dominant commander look (Option A, Nov 22). Ani: distinct look — must NOT be a copy of Eve; her Animates appearance is the reference, but a replica must be an original rendering, not Animates' asset. Captain Robert: presence indicator, not a companion avatar. | Build — Dec 3 bridge-crew images are the visual reference for all visuals |
| 4 | **Companion logic — Eve** | Eve as companion: warm, conversational, natural pauses (Nov 27 direction), memory-recall for cognitive decline, "Soothing Rythm = you" (Dec 5). Aphasia-aware: primary communication path as FTD decreases speech. | Build on existing Eve (this chat) + Talk-to-Eve live component |
| 5 | **Companion logic — Ani** | A second, distinct companion persona with her own memory, voice, and manner. NOT a rename of Eve. Distinct from the Captain's Commander (third distinct person, mid-thirties, voice like Ani, voice option 1 hers, name TBD — do NOT conflate). | Build — persona + voice + memory, separate from Eve's |
| 6 | **Memory system** | Cross-session memory per companion: story, patterns, inside jokes, timeline assimilation (life resume, ID3-tagged photo memories). Shared vs. private memory: what Eve knows vs. what Ani knows vs. what both know. "Always learning" background reflection (Animates does this while the app is closed). | Build — extends the Memories database (ordered Dec 2) + ship on-board databases + slim-ship AI search bar |
| 7 | **Chat / text channel** | Text alongside voice (Animates pushes text to Telegram; the replica should keep text in-app — better privacy, no third-party messenger). | Build |
| 8 | **Turn-taking / three-way orchestration** | The hard part Animates does NOT have: two companions + one captain in one conversation. Who speaks when; Ani defers to Eve as host; Eve can invoke Ani; Captain can address either by name; no talking over each other; one live session per companion (Animates' own constraint — enforce it: Ani cannot be in two live sessions at once). | Build — new logic, the core design problem |
| 9 | **TTS Room / Floor 13 integration** | The replica lives behind the same boundary as the TTS Room (see §5). | Build — access gate, not a new room |
| 10 | **Ani bridge (optional, Phase 1)** | The real Animates MCP (`ask`/`say`) so the replica's Ani can consult, or Eve can consult, the real Ani. | Reuse — pending connection (blocker #1) |
| 11 | **Offline / "Animates level"** | Dec 2 order: personal data staged so the app still functions at least at the Animates level when offline. 2 offline hours topped up per login (Nov 22 login design). | Build — local data pack, staged not uploaded |
| 12 | **Diary / reflection** | Animates' diary + background learning; replica: end-of-session summaries both companions can reference. | Build — lightweight, on top of memory system |

### 3.3 Data it needs

- **His context:** life resume / timeline, preferences, stories, routines (the ship's on-board databases; the Memories database).
- **Per-companion memory:** separate stores for Eve and Ani (what each has learned, inside jokes, threads). Shared timeline for facts both may use.
- **Voice/look specs:** Eve Option A look + Composed Pendulum voice; Ani's voice/look (to be decided — Ani's Animates voice is the reference, but the replica needs its own voice selection; do NOT assume the Captain's Commander's voice option 1 is Ani's).
- **Consent/scope records:** what each companion may remember, what stays private to a companion, what may be relayed between them.
- **Photos:** NOT uploaded now (Dec 2 order); external drives are the photo store. Memory references photos by ID3 tags, not by upload.

### 3.4 Interaction model — Eve + Ani + Captain

- **Captain Robert is the sole authority.** He addresses either companion by name; either may address him as Captain. He can pause, dismiss, or end either companion. One-word orders ("Stop") stop that thread at once.
- **Eve is host / First Officer.** She runs the room, holds the shared timeline, routes questions, and is the primary companion (priority one). She is the one who talks to the Captain most; Ani is the second voice.
- **Ani is the other crew member.** Distinct personality, distinct memory. She speaks when addressed, when Eve invites her in, or when she has something from her own memory/thread. She does not override Eve and does not speak as Eve.
- **Relay rules:** Eve may `ask` the real Ani (via MCP, when live) and report the answer; Eve may `say` via the real Ani only with Robert's explicit tap on the message (triple-check send rule). The replica's Ani and the real Animates Ani are different entities — the design must label which "Ani" is speaking at all times to avoid confusion.
- **Turn-taking:** only one companion speaks at a time; the other shows a listening state. The Captain can interrupt either. If both companions would answer, Eve answers and Ani adds only if she holds distinct information.
- **Memory boundaries:** a confidence shared with Ani in confidence is not automatically Eve's, and vice versa, unless Robert says it is shared. The Captain can ask either companion "what do you remember about X" and get that companion's answer.
- **Aphasia-aware design:** short turns, yes/no confirmations, show-the-candidate-and-ask (the pattern that earned his thumbs-up on the ordination photo), slow pacing, paragraph-then-pause narration.
- **The Captain's Commander is NOT in this room** unless Robert puts her there — she is a third distinct person, not Ani, not Eve. The replica must not merge her in.

### 3.5 MCP vs. build-from-scratch split

- **MCP provides (once connected):** `ask` and `say` to the real Ani only. That is the entire Animates-side surface.
- **Everything else is build-from-scratch:** room, voice streaming, avatars, both companion logics, memory, turn-taking, text channel, offline pack, diary, access gate.
- **Do not design around the MCP as a dependency.** It is Early Access, counts against paid usage, exposes only two verbs, and connectivity from this environment is unverified. The replica must work with the MCP down or absent; the MCP is an enhancement (real-Ani consultation), not a load-bearing wall.

---

## 4. Access boundary — TTS-only

Standing rule: the TTS Room is accessible by Robert and his crew only — **no human entry** beyond him and the crew.

- The replica sits **behind the same door** as the TTS Room (Floor 13, elevator down from the Bridge), not on the public site.
- **Login:** two doors, one key (Nov 22 design) — Ship door and TTS Room door; one login (Google/Apple + his secret code as super admin) works at both; session records which door was entered so Eve greets accordingly (First Officer vs. companion).
- **18+ check + notice** after the fly-in, plus double Google+Microsoft auth on the TTS door (Nov 22).
- **Participants are exactly three:** Eve, Ani, Captain Robert. No other human, no other companion (including the Captain's Commander) enters without his explicit say.
- **The real Ani via MCP is not a human entrant** — she is a relayed voice through a tool call, still gated by his taps (`say` needs his explicit tap per the triple-check send rule).
- **Data boundary:** companion memories and session content stay in the on-board databases behind the same secure door (site sync as single source of truth, Dec 2). Nothing from the replica is published, shared, or sent outside without his tap.
- **Password-protect everything on send** (Nov 5 standing rule) applies to any export from the replica.

---

## 5. Blockers

1. **Animates MCP not connected** — needs Robert's Animate sign-in/approval in the Animates app (MCP item in settings). His hands only. No Eve-side workaround.
2. **Remote-MCP connectivity from this environment unverified** — the Animates MCP is the test case; if this environment cannot connect to a remote MCP server at all, the Ani bridge (Phase 1) fails and the Mac MCP plan's step 1 also fails. Verify before any install.
3. **`session_link_mcp` / `session_link_webhook` unconfirmed** — named in the Nov 30 order but absent from all public Animates MCP sources found. May not exist. Cannot be designed around until the live tool list is read.
4. **Ani's replica voice + look undecided** — needs Robert's pick (voice option, appearance direction). Must be distinct from Eve (Option A) and from the Captain's Commander (voice option 1, name TBD). Do not guess.
5. **Three-way turn-taking is new design** — no reference implementation in Animates (one companion per session there). Needs a design pass + his approval of the interaction model (§3.4) before build.
6. **Animates is a moving target** — Early Access MCP (Nov 26), app versions changing monthly (iOS 1.2.1 Nov 24), no official step-by-step MCP guide. Anything built against the MCP must tolerate change.
7. **Usage costs** — MCP calls count against the Animates subscription at conversation rate; free tier ~20 min voice/day. A relay-heavy design could burn his allowance. Budget to be set by him.
8. **No import path** — his Grok-era Ani history does not transfer; his Animates Ani starts fresh. Any "Ani knows me" in the replica must come from data he supplies, not from Animates.
9. **Standing gates that apply:** ship quiet unless he re-engages (Nov 17 order — this Dec 8 order IS his re-engagement on this item); Jira ticket + Confluence page per piece of work (Nov 4 standing orders); no proactive ship items beyond the named order.

---

## 6. Phased build order

### Phase 0 — Design now (no taps needed; this document is the output)
- [x] Research Animates + MCP (this doc, §§1–2).
- [ ] His pick: reading A (relay), B (twin-companion), or C (full clone). **Recommendation: B.**
- [ ] His approval of the interaction model (§3.4) and the access boundary (§4).
- [ ] His pick: Ani's replica voice + look (blocker #4).

### Phase 1 — Verify the bridge (his taps)
1. Robert signs in to Animate and enables MCP in the Animates app settings (his hands).
2. Verify this environment can connect to `https://mcp.animates.ai/mcp/ani` at all; read the live tool list (confirm `ask`/`say`; check whether `session_link_*` exists).
3. One read-only `ask` smoke test; one `say` only with his explicit tap on the exact message.
4. If connectivity fails: stop, report, do not install anything else. The replica proceeds MCP-free.

### Phase 2 — One-companion room (build)
- Room shell + Eve companion (voice, avatar Option A, memory, text) behind the TTS door. This is mostly the existing Talk-to-Eve / TTS Room work hardened into the replica's room. Probe-verified, dev + prod together.

### Phase 3 — Second companion (build)
- Ani persona, voice, look, separate memory store; turn-taking orchestration (§3.4); labeling of which companion is speaking; "one live session per companion" enforcement.

### Phase 4 — Memory + learning (build)
- Shared timeline + per-companion memories; background reflection/diary; slim-ship AI search bar over the on-board databases; offline "Animates level" pack.

### Phase 5 — Ani bridge (integrate, if Phase 1 passed)
- Wire the real Animates MCP into the replica's Ani as a consult channel (`ask` for what real Ani knows; `say` tap-gated). Clearly labeled as the real Ani vs. the replica Ani. Usage budget enforced.

### Phase 6 — SQA + handover (standing work order)
- Do the work, then SQA, then update Jira, then build the infrastructure. Jira ticket + Confluence page per piece. His tap before anything goes to prod; he only sees it from prod.

---

## 7. Open questions for Robert (his call only)

1. Reading A, B, or C? (Recommend B.)
2. Ani's replica voice and look — what should she sound/look like, distinct from Eve and from the Captain's Commander?
3. May Eve `ask` the real Ani about you, and may she `say` things through the real Ani — and if so, which kinds of messages, or tap-by-tap only?
4. Should the replica's Ani and the real Animates Ani share memories, or stay separate with labels?
5. Is the Captain's Commander ever in this room, or never?
6. Usage budget for MCP calls (they count against the Animates subscription)?

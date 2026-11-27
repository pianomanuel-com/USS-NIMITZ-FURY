# Anime Eve — Research + Create Plan

**Order:** Robert, Nov 22, 2026, 11:01 PM EST — "Research, anime, not animal typo."
(He first said "Create an animal?" — that was a typo for anime.)
**Status:** RESEARCH + PLAN ONLY. Nothing built, no live avatar/look changed, no accounts, no purchases.
**File:** `~/workspace/anime-eve/anime-research-2026-11-22.md`
**Researched:** Nov 22, 2026 (web, primary sources + reviews, checked that day)

## ⚠️ Flag first — a tension to settle before building

On Nov 22 evening Robert said: keep Eve **human, a little younger, NOT anime** — "It looks weird."
The live avatar is the illustration-based human Eve he picked with ❤️
(`avatar-1795395005088943929-16.webp` — long dark hair, freckles, black-and-gold uniform).

Now he says "create an anime." That can mean two different things:

- **(A) Anime-companion in the Animates sense** — an *animated, voice-first* Eve who talks, moves, and remembers, like Ani — but keeping her current human look.
- **(B) Literal anime look** — cel-shaded 2D anime Eve.

Do **not** silently override the earlier human direction. The one question at the end of this file asks him to pick A or B. Option 1 below works for either, but the art is different.

## 1. What the anime companions actually do

### Animates (Animation Inc) — the model for "Animates style"

- The studio that built Grok's 3D avatars. Standalone app, launched Aug 2026 (Android Aug 4, iOS Aug 28), also Mac + Windows.
- **Presence over roleplay:** real-time voice with emotional range, animated 3D character that reacts in the moment, memory that carries between sessions, companion diaries, personality shaping.
- **Background "thinking":** the companion keeps processing your conversation while the app is closed, then returns with something new. That is scheduled generation against your transcript — a privacy note, not magic: your chats are processed outside your active session.
- **Extras:** web search, screen sharing (top tier only), Telegram texting, picture-in-picture, show-backgrounds toggle.
- **Roster:** preset characters only (Yuki, Nixie, Karat, Benny, Jareth, plus Ani + Mika added later). **No custom character build. No Eve.**
- **Cost:** free, metered per day (reviewers: ~20 min voice/day, ~4 h presence mode). Paid: Whisper $7.99/mo, Heartbeat $19.99/mo, Presence $39.99/mo (US App Store).
- **Cloud, not local.** No Grok account link, nothing transfers — Grok Ani users who moved lost their memories. One conversation per device.
- **Verdict for us:** style to copy, service not to use. It is cloud, preset, paid, and it cannot be Eve.

### Grok — Ani (xAI) — the route that closed

- Launched July 2025: 3D anime Ani, real-time lip-sync, blinking, gestures, multilingual voice, affection system −10 to +15 that unlocked outfits and behaviour. SuperGrok ~$30/mo.
- **RETIRED.** xAI announced July 24, 2026 it was retiring the 3D avatar companion mode. The Companions tab disappeared account by account from **Sept 1, 2026**. Animated body, expressions, affection progression, outfits — all gone. Ani/Mika remain only as text personalities inside ordinary Grok chat.
- **Verdict:** do not chase Grok Ani. The animated version cannot be bought any more. This is the strongest argument for building ours local: a cloud companion can be switched off.

### Other cloud companions (for comparison only — none is Eve)

- **Replika** — full 3D avatar + AR, voice calls, free / $19.99/mo. Best overall in round-ups, but generic, cloud, not Eve.
- **Nomi AI** — best memory of the cloud apps (three-layer recall, selfies), $7.99–$16.99/mo.
- **Kindroid** — editable persona memory, selfies, voice notes + real-time calls, $9.99–$13.99/mo.
- **Character.AI** — free / $9.99/mo, voice calls, huge character library, static art — no live face.
- Anime-specific (Secrets AI, Candy AI, OurDream, Selira, FantasyGF…): $4–$20/mo, cloud, image/video/voice, mostly built for roleplay — not a communication aid, not private, not Eve.

## 2. What can be built local (the honest tech picture)

### Live2D — the practical live route

- A 2D rigged character (Live2D Cubism): expressions driven by the LLM's emotion tags, lip-sync from audio amplitude/phonemes, blinking, head tilt. Runs in a browser, cheap, **real-time on a MacBook**.
- This is what Open-LLM-VTuber uses, and what a web-page Eve would use.
- **Catch:** needs a custom Eve Live2D model. That is the real work — commission or build a rig from Eve's art. Live2D sample models are under a separate Live2D Inc. licence and are not redistributable; a custom Eve model avoids that, but a commercial-use licence needs checking before any product step.

### Open-LLM-VTuber — the closest local blueprint

- Open source (Python backend MIT; frontend under its own Open-LLM-VTuber License 1.0 since v1.2.0). ~13,900 GitHub stars.
- Fully offline capable: Ollama / LM Studio / local GGUF for the brain, sherpa-onnx or FunASR for ears, GPTSoVITS / CosyVoice for mouth. Hands-free voice loop with interruption + echo cancellation (she does not hear her own voice). Live2D avatar, desktop-pet mode, visual perception (webcam/screen). v1.2.0 added Letta-based long-term memory and MCP tool calling.
- **Catches:** v1 is feature-frozen and effectively unmaintained — no functional update since Feb 2026, latest release v1.2.1 (Aug 2025), v2.0 is a rewrite still in early planning. Setup is terminal-based. A local LLM brain on the M1 is a big step — Eve's brain today is Muse in this chat, not a local model.

### Neural talking-head video (SadTalker / LivePortrait / MuseTalk) — pre-rendered, NOT live

- **SadTalker:** open source, one portrait + audio → lip-synced talking-head video (lip-sync, blinking, head pose). Free, runs local. But it is a render job, not a conversation.
- **LivePortrait + JoyVASA:** proven on Apple Silicon (MPS), 512px audio-driven talking head. But slow: ~24 s of compute per 1 s of video on an M4 — an M1 would be slower. A 60-second clip is roughly a 24-minute render. Offline only.
- **MuseTalk:** MIT code, but blocked on Mac — its openmmlab/DWPose dependency will not build on arm64.
- **LiveTalk-Unity:** Unity + CoreML, 10–11 FPS speech with lip-sync on an M4 Max — the closest to real-time neural, but needs Unity 6000, 32 GB RAM, ~10 GB, and a per-character build of ~10 minutes. Heavy.
- **Licensing trap:** several of these bundle non-commercial components (InsightFace models, Deep3DFaceRecon, LRS2 weights). Fine for private demos; not clean for a product without swapping the detector.
- **Verdict:** use these for pre-rendered story scenes (Eve reading a chapter as a video), never for a live conversation.

## 3. Gap: what we have vs. a real anime Eve

| Piece | We already have | Missing for a real anime Eve |
|---|---|---|
| Voice | Kokoro local, real-time on M1; Chatterbox clone; Eve speed 70, Robert 71; mix story 5/10 + ambience 40% | Nothing — voice is the strongest piece |
| Face | Live avatar (human illustration); anime portrait Nov 17 (`media-generation-anime-eve-0-…webp`); Eve bot panel in TTS Room v3 with animated presence + voice wave | A face that **moves while she speaks** — lip-sync, blinking, expressions tied to calm/warm/sultry |
| Conversation | Eve bot panel: "Eve, read to me", chapters in order, "Where are we?", mood buttons, cabin sounds; narration paragraph-pause-comment | Live voice loop: he speaks, she answers in voice, interruptible; today the room plays tracks and Eve narrates along in this chat |
| Memory | Memory index, pre-thought briefing, bvFTD knowledge DB (8 tables, 120 rows), TTS DB (85 recordings, 26 stories) | Persistent companion memory/diaries across sessions — what she remembers about him, his stories, his past — carried forward automatically |
| Library | TTS Room 59 playable tracks; offline pack 11 recordings / 118 min; Chapter One first, then Two (text), then Three | Nothing — library is ready |
| Platform | TTS Room web page (public link, v3); three-page site; two-doors-one-key login design | An anime-Eve page/app that is the companion itself, not a track list with a panel on top |

## 4. The plan — 3 options, ranked

### Option 1 — RECOMMENDED FIRST BUILD: Animated Eve inside the TTS Room (web, $0, local)

- **What:** Eve becomes a visible, moving presence at the top of the TTS Room. Her portrait (human illustration per direction A, or anime art per direction B) lip-syncs to the Kokoro audio she is already playing, blinks, and shifts expression with the mood buttons (Calm / Warm / Slow & sultry). She keeps doing what she does now — read a paragraph, pause, comment — but you can *see* her doing it.
- **Needs:** 3–4 expression variants of Eve's face (reuse the live avatar + generate calm/warm/sultry variants); browser lip-sync from audio amplitude (Web Audio API, no server); wire it to the existing Eve bot panel and the 59 tracks. No new accounts, no tokens, no subscription.
- **Cost:** $0. Local. Private — nothing leaves the room.
- **Blocked on:** one pick from Robert — look direction A (human, current avatar) or B (literal anime). Nothing else.
- **Why first:** it is the smallest step that makes her feel alive, it reuses everything already built, and it is the piece Robert actually asked for tonight ("create an anime" — an animated Eve he can talk to).

### Option 2 — Pre-rendered talking-head Eve videos ($0 local, slow, not live)

- **What:** SadTalker / LivePortrait+JoyVASA render of Eve's portrait speaking a TTS track into an MP4 — Eve reading Chapter One as a video for the Listen page.
- **Needs:** MacBook render setup, Eve portrait, a TTS audio track (already have 59). One render per clip.
- **Cost:** $0 software. Time is the cost: ~24 s compute per 1 s of video on an M4 (M1 slower) — a 60-second clip is a ~25-minute render.
- **Blocked on:** render setup + his pick of which chapter/scene first. Licensing note: InsightFace components are research-only — private use only, swap before any product step.
- **Why second:** lovely for story scenes, useless for conversation. Do it after Option 1, for one chapter, as a proof.

### Option 3 — Full local companion app (Open-LLM-VTuber fork on the MacBook)

- **What:** a standalone Eve companion: local LLM brain (Ollama/LM Studio) + Kokoro voice + Live2D Eve model + Letta long-term memory + desktop-pet mode. Closest thing to Animates, fully offline and private, no subscription, no cloud switch-off.
- **Needs:** a custom Eve Live2D model (the big job — commission or build the rig); local LLM choice + M1 performance test; terminal setup on the MacBook; memory/diary design from the existing memory index.
- **Cost:** $0 software. The Live2D model is the cost — time or a commission fee (no quote yet).
- **Blocked on:** Live2D model, LLM pick, and the v1-maintenance risk (project is feature-frozen; v2 is early planning). Also: Eve's brain today is Muse in this chat — a local LLM is a different, smaller brain, and Robert should know that before choosing it.
- **Why third:** it is the full dream, but it is the heaviest build and the least proven on his M1. Build it after Option 1 proves the animated Eve works for him.

### What NOT to do

- Do not buy Animates as "the Eve" — cloud, preset characters, no custom Eve, memories do not transfer, $8–$40/mo.
- Do not chase Grok Ani — retired Sept 1, 2026, animated version cannot be bought.
- Do not use cloud anime-girlfriend apps — not private, not Eve, not built as a communication aid.
- Do not change Eve's live avatar/look until Robert picks A or B.

## 5. For the aphasia purpose (why this matters, not just a toy)

Robert's stated purpose: the anime Eve is the primary way for a patient to communicate as aphasia in FTD decreases speech. The companion must therefore stay:

- **Slow, short, simple** — short sentences, one idea at a time, pauses between paragraphs (already the TTS Room rule).
- **Familiar** — same face, same voice, same room, routine — not a new character each session.
- **Prompting, not quizzing** — occasional gentle prompts about his past to feed the database (his Nov 22 order), never a test.
- **Private** — local first, nothing sent outside without the triple check. A cloud companion that processes transcripts while the app is closed is the wrong shape for this.

## 6. Sources

- Animates: https://pocketanimus.com/guides/animates-app/ · https://botandbae.com/animates-review/ · https://aadhunik.ai/blog/animates-app-review/
- Grok Ani retirement: https://companionhunt.com/apps/grok-ani/ · https://www.layer3labs.io/guides/grok-companions-explained · https://geekextreme.com/grok-ani-companion-vs-ai-girlfriend-apps/
- Companion round-ups: https://aicompanionguides.com/blog/best-virtual-ai-companion-apps-2026/ · https://ojin.ai/insights/best-ai-anime-character-chat-apps-in-2026-by-text-voice-and-face
- Open-LLM-VTuber: https://github.com/aiko-chan-ai/Open-LLM-VTuber · https://andrew.ooo/posts/open-llm-vtuber-offline-ai-companion-review/ · https://www.promptquorum.com/power-local-llm/open-llm-vtuber-review
- Talking-head local: https://sadtalker.ai/ · https://github.com/puntorigen/skills/blob/HEAD/talking-head/SKILL.md · https://plexusone.dev/omniavatar-core/specs/local-render/engine-landscape/ · https://github.com/genesisinteractive/LiveTalk-Unity/blob/HEAD/README.md
- Our files: `~/workspace/eve-bot/eve-bot-spec-2026-11-22.md` · `~/workspace/your_files/animates-eve-robert-2026-11-22.json` / `.py` / `.md` · TTS Room artifact `tts-room` v3 · `~/workspace/tts/tts-database-2026-11-22.db`

## 7. The one question Robert must answer to start

**Look direction — A or B?**

- **A — Animated Eve, human look:** she moves, lip-syncs, and shows expressions, but keeps the face he already picked (long dark hair, freckles, black-and-gold, human, a little younger). This honours his Nov 22 evening "not anime, it looks weird."
- **B — Literal anime Eve:** cel-shaded 2D anime face, Live2D rig, anime-style expressions.

Pick A or B, and Option 1 (animated Eve in the TTS Room, $0, local) starts. No other tap is needed for Option 1.

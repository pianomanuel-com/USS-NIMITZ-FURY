# Private Local Animates-Style Voice Companion — Research Report

Date read: 2026-11-22. Verification: `verified live` = page fetched with `browser_open` on 2026-11-22; `index` = search-result snippet only. No hands-on testing of Animates or any TTS engine was done in this mission.

## Summary

**Animates is a cloud, subscription, voice-first 3D companion app — it is not local.** Animation Inc. (animates.ai) renders the 3D avatar live on-device, but conversation, voice and memory run on cloud services (its privacy policy names 11 outside AI providers). A private local clone is feasible, but it will not be Ani/Mika/Valentine themselves: those characters, voices and likenesses are proprietary, there is no export/import, and nothing transfers from Grok.

**Recommended local stack (best balance for M1 MacBook + iPhone):** Kokoro-82M (Apache-2.0, prebuilt voices) as the main TTS, with Apple `AVSpeechSynthesizer` as the zero-setup iPhone fallback; Piper as the fastest/lightest fallback; Chatterbox Nano/Turbo (MIT) only if a cloned/custom voice is required and a Mac GPU is available — never XTTS v2 for anything commercial. Local LLM via Ollama/LM Studio/MLX (7–14B 4-bit on a 16 GB M1), local Whisper STT (mlx-whisper / WhisperKit), VRM + Three.js (`@pixiv/three-vrm`) for the 3D avatar, amplitude/RMS lip-sync for real time with Rhubarb baked visemes as an upgrade. Per-character data lives in separate SQLite/JSON profiles + a local vector store. **What cannot run locally:** Animates' own characters/voices, its cloud "thinking while closed", web search, screen/camera vision, and any high-quality voice clone on an iPhone.

---

## Findings

### 1. Animates.io / Animates app by Animation Inc.

**What it is.** A standalone, 18+, voice-first 3D AI companion app from Animation Inc., Dover, Delaware, USA — the studio that built the 3D avatars for xAI's Grok Companions. Official site https://animates.ai/ (`verified live` via search listing; site itself is a thin landing page: "Animates are AI companions that live on your phone and desktop. Download for iPhone, Android, Mac and Windows"). App Store listing https://apps.apple.com/us/app/animates-life-companions/id6758621319 (`index`): seller Animation Inc, 311.3 MB, v1.1.7, free + in-app purchases, © 2026 Animation Inc, terms https://animates.ai/terms , privacy https://animates.ai/privacy . Founders built MSQRD (face-filter app bought by Meta); the company describes its own on-device animation model as the core of the app. It is a separate product from xAI/Grok — no ownership tie or licensing deal has been published.

**⚠️ Name collision:** an unrelated dating app called "Animates.io" (anime-lovers hub, by Ricardo Brown, Google Play `com.app.animates`) is a different product — check the developer name before downloading.

**How it works.** Real-time voice is the core; text chat is *not* in-app — it goes through Telegram, linked from each companion's profile, and is described as the same companion on either medium. The 3D animation is generated live on-device rather than streamed as video, while conversation and voice rely on cloud services. The store copy says companions keep "thinking" about conversations while the app is closed and return with something new. Display modes reported: full screen, always-on-top overlay, screensaver, "holographic" view, picture-in-picture. Features by tier: web search (Heartbeat+), camera on calls (Heartbeat+), screen sharing / screenshots at intervals so the companion can react to what you watch (Presence only), dancing (does not consume tokens). No custom-character creation — preset roster only. Reviewers praise voice quality, low latency and animation; complain of tight limits, memory lapses (e.g. forgetting a name — developer blamed server load), mic picking up its own audio, and no support beyond email.

Sources: https://botandbae.com/animates-review/ (`verified live`, updated 19 Oct 2026, research-based, not hands-on); https://mybabe.app/blog/animates-app-review (`verified live`); https://aadhunik.ai/blog/animates-app-review/ (`verified live`, updated 26 Oct 2026).

**Platforms / launch.** iOS, Android, Windows, macOS. Release dates per the fan tracker (Companions Fan FAQ, collecting Discord/X statements): Android + Windows 17 Aug 2026, macOS 26 Aug, iOS 28 Aug 2026 (Google Play lists 4 Aug; App Store 28 Aug). Mac version is a DMG from animates.ai, not the Mac App Store. iOS 18+ required; App Store 4.3/5 (~3,000 ratings, Oct 2026), Google Play 4.4/5. No browser chat found. Do not talk to the same character on two devices at once (per FAQ).

**Character profiles — structure.** Each companion has a profile card: 3D character design, short bio, interest tags, an "ideal first date" line, a customisable background (Ani's default: balcony of Paris), a **days-together counter** and a **daily streak**. Per-companion memory; companions write **diary entries** about your conversations, gated by chatting more ("Chat more today to reveal a new diary entry"). Memory depth is tiered (see pricing).

**Affection meter — important distinction.** The 0–100, five-level affection system with outfit unlocks (L1 casual → L5 "all features") was **Grok's** Ani, not Animates'. One hands-on reviewer "found no equivalent scoring system in Animates"; Bot & Bae (Oct 2026) "couldn't confirm that Animates offers the same". Animates' relationship tracking as observed is days-together + streak + diaries, not a numeric affection level. Do not assume an affection meter exists in Animates.

**Characters.**
| Character | Origin / status in Animates | Design / personality (as profiled in reviews) |
|---|---|---|
| **Ani** | In Animates since 29 Aug 2026 | Gothic-lolita, blonde twin ponytails; tags "cotton candy", "gothic lolita", "cute dates", "starry sky"; age listed 21, birthday 20 Dec; playful/flirtatious (Grok persona) |
| **Mika** | Joined 10 Sep 2026 | Short teal hair, brown eyes; adventurous, faithful, calmer than Ani; "open road, no plans, great company", "loyalty first"; Japanese-American adventurer, platonic-friend pitch in Grok |
| **Valentine** | Scheduled Fri 9 Oct 2026 after 2 Oct premiere postponed for "polish" | Male, romantic/confident persona (Grok). **Arrival unconfirmed — conflicting sources** (see Could not verify) |
| **Originals** | At launch (5) | Yuki — lively/sharp, warm underneath, "soft as a pillow which has some chili under it"; Nixie — loud/brutal/kind, vinyl/J-rock/thrift shops, basement-show first date; Karat — glitchy sarcastic robot, "ancient war god energy", 2am diner; Benny — chaotic loyal raccoon; Jareth — slow, melancholic male |
| **Rudi** | Not in Animates as of Oct 2026 | Red-panda (Grok); no statement on joining |

**No transfer from Grok.** Grok Companions launched 14 Jul 2025 (Ani + Rudi), Mika Oct 2025; xAI announced retirement 24 Jul 2026 ("experiment"), removed ~1–7 Sep 2026. Nothing transfers to Animates: separate company/accounts, no import for chat history, memories or affection level — "on day one she may say you just met". Ani/Mika were "rushed" and run on different conversation systems/models than Grok, so they may feel different.

**Pricing tiers (US App Store, read Oct 2026; prices vary by region, no official price page).**
| Plan | Monthly | Yearly | What it adds (official texts, 21 Oct 2026 via Companions Fan) |
|---|---|---|---|
| Free | $0 | — | Basic daily limits; ~20 min voice/day (Aug team estimate, not a fixed allowance) |
| Whisper | $7.99 | $63.99 (~$5.33/mo) | Unlimited texting (Telegram), advanced memory, companion diaries |
| Heartbeat | $19.99 | $159.99 (~$13.33/mo) | Extended daily limits, web search, camera on calls |
| Presence | $39.99 | $319.99 (~$26.67/mo) | Max daily limits, infinite memory, screen sharing, early access to new companions |

Usage is **token-based, not minutes** — no fixed time per plan; TTS voice, camera, screen sharing and search burn tokens at different rates; Presence roughly ~4 hours/day by the August estimate, but a Presence subscriber reported hitting the limit after 20 minutes. Reset is at a fixed per-user time (subscription/registration time, not midnight); unused allowance does **not** carry over (rollover still "in the pipeline" as of 15 Nov 2026). Tokens also sold in packs; plan tokens expire each cycle. Sources: https://botandbae.com/animates-review/ (`verified live`); https://companionsfan.cz/en/faq/plans/ (`verified live`).

**Privacy (why a local clone matters).** Voice, text, screenshots and context may be sent to 11 outside AI services including xAI's API, Google, Amazon, Anthropic and OpenRouter (policy says they can't train on it); no end-to-end encryption claim; Apple label lists identifiers for tracking/third-party advertising; account deletion via app or hello@animation.inc — uninstalling does not delete data. Source: Bot & Bae summary of terms (20 Aug 2026) / privacy policy (7 Sep 2026) (`verified live`).

### 2. Local / offline TTS options

All of the options below run fully offline after a one-time model/voice download — no account, no per-character billing, no audio leaving the device. Quality ranking (naturalness) and speed trade off directly; there is no single best choice.

| Engine | Voice quality / naturalness | Speed on consumer hardware | Voices: prebuilt vs cloning | Licence | Fully offline? |
|---|---|---|---|---|---|
| **Kokoro-82M ★ recommended main** | Best-in-class for its size; `af_heart` (grade A) warm/natural US female, `af_bella` (A-) close behind; noticeably ahead of Piper on long-form. 24 kHz. | M1 CPU ~1.1× real-time (Rust port: 1.5 s audio in ~1.4 s); M1 Max WebGPU RTF 0.105; WASM single-thread RTF 2.0 (too slow), 4-thread ~1.0, 8-thread 0.83; MLX server long-text RTF 0.07, 820 MB peak. Near-real-time on Apple Silicon CPU; use fp16/q8. | **Prebuilt only:** 54 voices, 9 languages (20 US English, 8 UK, Spanish/French/Hindi/Italian/Japanese/Mandarin/Brazilian Portuguese). No cloning; voice blending possible. | **Apache-2.0** (model + code) — cleanest licence here, commercial OK. | Yes (ONNX / MLX / CoreML). Needs espeak-ng/Misaki G2P; long text must be chunked (~100–200 tokens, ~500-phoneme cap in CoreML builds). |
| **Piper ★ fastest / lightest** | Good neural VITS; clean, even, slightly flat/"announcer". Fine for a companion, less warm than Kokoro. 22 kHz. | **Fastest on CPU:** ~10× real-time on desktop CPU; RTF ~0.10–0.12 (medium voice, M-series Mac, 1 thread); real-time on Raspberry Pi 4. First audio <50 ms claimed. 20–100 MB per voice. | **Prebuilt only** (fixed voices, some multi-speaker models). 30+ languages, 43–44 locales. No cloning. | Engine **GPL-3.0-or-later** (OHF-Voice/piper1-gpl; old MIT repo archived Oct 2025). **Voices are separately licensed per MODEL_CARD — project grants no licence over voices; popular lessac family is research-only.** Commercial-safe voices exist only if you deliberately pick a fully permissive chain (e.g. CC0 `nl_BE-rdh`, CC-BY `en_US-hifi_tts_92`). | Yes. `pip install piper-tts`, v1.8.0 (Sep 2026). |
| **Apple AVSpeechSynthesizer ★ iPhone default** | 2★ default / 3★ enhanced / 4★ premium (neural) voices; pleasant but clearly system voices; only pitch/rate/volume control. | 50–150 ms latency (default/enhanced), 200–400 ms (premium); uses Neural Engine for premium voices; zero bundle size. | **Prebuilt system voices only** (dozens, incl. Samantha etc.). No character cloning — except the *user's own* Personal Voice (iOS 17+, user-created, not a character voice). | Apple proprietary, free to use in any app. | Yes — most voices on-device; premium voices are a one-time 150–400 MB download each; a few voices may need internet (verify per voice). |
| **Chatterbox Nano / Turbo (Resemble AI) ★ cloning pick** | Expressive, best-sounding open option in several comparisons; emotion/exaggeration control, paralinguistic tags `[laugh] [sigh] [cough]`. | Nano 110M: **3× real-time on 8 CPU cores**, 10× on GPU; Turbo 350M ~6× RT on GPU, ~1 GB VRAM. Mac MLX via mlx-audio; **too heavy for iPhone** (Mac-class GPU). | **Zero-shot cloning from 5–10 s+ reference audio, no fine-tuning.** Also usable with built-in voices. | **MIT** (code + weights), commercial OK. **Every clip carries an unremovable PerTh neural watermark** — fine for private use, disclose if audio is shared. | Yes, after download (pip / Hugging Face). |
| **Coqui XTTS v2** | Very expressive; best-known cloning quality (6 s reference, 17 languages, cross-lingual). | Needs GPU: 4–6 GB VRAM recommended; RTF 0.35 on RTX 3060; **not CPU/iPhone practical**. | Zero-shot cloning, 6 s reference. | **CPML — non-commercial only.** Coqui Inc shut Jan 2024, so **no commercial licence can currently be bought**. Toolkit is MPL-2.0 (separate). | Yes technically, but licence + GPU rule it out for this project. |
| **F5-TTS** | Excellent, natural, flow-matching; reference-conditioned. | RTF ≈37 on CPU (10 s line ≈ 6 min) — **GPU-only in practice**. | Zero-shot cloning ~3 s reference. | Code MIT, **weights CC BY-NC-4.0 — non-commercial**. | Yes, on GPU only. |
| **PocketTTS (Kyutai)** | Small, good; verified live audio on iPhone via CoreML/ANE. | iPhone-friendly (CoreML/ANE). | **Cloning on mobile** (its differentiator). | Weights **CC BY-4.0** (credit Kyutai); two voices CC BY-NC. Code MIT. | Yes (FluidAudio/CoreML). Worth evaluating as the iPhone cloning path. |
| Others noted | StyleTTS 2 — most natural English narration, no cloning, MIT, 2–4 GB VRAM; Bark (Suno) — laughter/sighs/ambience, MIT, 4–8 GB; Tortoise — very high quality but extremely slow. | — | — | — | — |

Sources (`index`): Piper — https://www.promptquorum.com/power-local-llm/piper-tts-review , https://aihubhq.com/software/piper/ , https://vds.guru/blog/post/self-hosted-text-to-speech-piper-kokoro-on-a-server/ ; Kokoro — https://github.com/jasowills/korvid/blob/HEAD/docs/research/kokoro-tts-integration.md , https://briantung.me/blog/tts-engines-in-the-browser/ , https://www.claude.do/blog/speech-lab-mac-mini-vm-benchmarks/ , voices https://github.com/kadirnar/voice-agent-next/blob/HEAD/docs/providers/kokoro.md ; XTTS/F5 licences — https://www.promptquorum.com/power-local-llm/local-tts-voice-cloning-piper-coqui-xtts ; Chatterbox — https://www.resemble.ai/learn/models/chatterbox-nano ; Apple — https://www.callstack.com/blog/on-device-text-to-speech-on-apple-devices-with-ai-sdk , https://github.com/xelanull/pushling/blob/HEAD/docs/archive/TTS-RESEARCH.md ; iPhone Kokoro/PocketTTS/Chatterbox — https://github.com/arraypress/swift-tts/blob/HEAD/README.md .

**Practical TTS recommendation for this project:** give each of the two companions a fixed Kokoro voice (e.g. main = `af_heart`, second = `af_bella` or a male `am_michael`/`am_fenrir` — pick by listening, grades differ sharply: `am_adam` is grade F+), and use the *user* character with a third Kokoro voice or Apple system voice. Only switch to Chatterbox if a truly custom/cloned voice is essential — and then only on the Mac, with the watermark understood. Do **not** attempt to clone Ani/Mika/Valentine's actual voices: no licensed local model of them exists, and cloning a performer's voice without consent is a legal/ethical red line.

**Companion pipeline pieces (local, verified in sources):** STT — Whisper (MIT) via `mlx-whisper` large-v3-turbo ~30× real-time on M1 Pro (~0.5 s per 4 s chunk), or WhisperKit (CoreML/Neural Engine, ~20× RT, streaming + word timestamps, best for a Swift app), or faster-whisper CPU int8 (~17× RT); LLM — Ollama / LM Studio / llama.cpp / Apple MLX, ~0.6 GB per billion params at 4-bit, so a 16 GB M1 comfortably runs 7–14B models, 8 GB runs up to ~4B; a measured fully-local pipeline (OrionKit, M1 Pro 32 GB, qwen3:4b + Faster-Whisper + streaming Kokoro) reaches first spoken word in ~2.3 s. Sources: https://github.com/mshegolev/saymo/blob/HEAD/docs/spec/STT-COMPARISON.md , https://haploapp.com/blog/run-llm-locally-on-mac , https://mlx.app/learn/run-llm-on-mac , https://orion-kit.com/ (`index`).

### 3. Local avatar / animation options

**Recommended: VRM 1.0 + Three.js.** VRM is an open, glTF 2.0-based 3D humanoid format with a standard rig, blendshapes/expressions and licence metadata embedded in the file (VRM 1.0, Sep 2022). Create characters free in VRoid Studio (Windows/macOS, anime style) or Blender + UniVRM, or VIVERSE Avatar Creator (browser, ARKit-ready export). Render with Three.js + `@pixiv/three-vrm` (the reference, actively maintained runtime; Babylon.js only has community loaders) — this runs in a browser/WKWebView on Mac *and* iPhone, or inside Tauri v2 / Electron. Standard mouth shapes are the five vowels `aa ih ou ee oh` plus expressions `happy/angry/sad/relaxed/surprised`, `blink`, `look` — enough for a companion. **Licence trap:** VRoid Studio preset models are *not* CC0 — verify the licence of every `.vrm` you use; Ready Player Me ended public services 31 Jan 2026, avoid it. Sources: https://news.viverse.com/post/vrm-models-explained , https://github.com/rahul-j0shi/svara/blob/HEAD/docs/revamp/03-avatar-and-lipsync.md (`index`).

**Live2D (2D) — best-looking 2D, worst licence.** Cubism is the VTuber industry standard (mesh deformation, physics, expression blending, built-in lip-sync), SDKs for Unity/Native/Web/Java/Unreal/Cocos incl. iOS/Android/WebGL. But the Core is proprietary; SDK is free to download/develop, yet a Publication/Release Licence + payment is required on release for businesses, and **AI/chatbot use is explicitly flagged as an "Expandable Application" needing review and a special agreement** — individuals/small-scale (<¥10M/yr) are exempt except for Expandable Applications. For a private, never-distributed personal app this is low-risk, but it is not clean open source. Source: https://www.live2d.com/en/sdk/license/ (`index`).

**Other engines:** Godot 4 (MIT, free, Mac/iPhone export; VRM via addons, Live2D via `gd_cubism` GDExtension) — a working in-process demo exists (SIPSorcery WebRTC Godot Avatar: Godot 4.7 .NET, VRM *or* Live2D, sherpa-onnx TTS/STT + LlamaSharp LLM, mouth driven by TTS PCM RMS). Unity (UniVRM, heavier, licence) and native Swift SceneKit/RealityKit (ARKit 52 blendshapes, but no built-in VRM loader — custom glTF work) are alternatives. Lightest 2D fallbacks: Rive/Lottie vector state machines, or a PNG-tuber (4 mouth/eye states). A ready-made MIT TypeScript toolkit, AITuber OnAir, already wires PNG/VRM/Live2D/Inochi2D avatars to LLM/TTS/memory. Sources: https://github.com/sipsorcery-org/sipsorcery/blob/HEAD/examples/WebRTCExamples/WebRTCGodotAvatar/README.md , https://github.com/shinshin86/aituber-onair/ , https://dev.to/xadenai/giving-an-ai-a-body-building-a-desktop-companion-avatar-for-macos-5el9 (`index`).

**Lip-sync to TTS audio — two tiers:**
1. **Real-time (ship this first): amplitude/RMS envelope.** Analyse the TTS PCM as it plays, map loudness → mouth openness (VRM `Fcl_MTH_*` / Live2D `ParamMouthOpenY`), plus timed blinks, idle breathing and gaze. Works with *any* TTS, zero dependencies, no latency — this is what the Godot demo above does.
2. **Phoneme-accurate (upgrade): Rhubarb Lip Sync (MIT, offline CLI).** Takes a finished WAV → timed mouth cues A–H/X (~0.78× real-time on CPU in one measured run), mappable to Oculus/ARKit visemes (A→`viseme_PP`, B→`viseme_kk`, C→`viseme_E`, D→`viseme_aa`, E→`viseme_O`, F→`viseme_U`, G→`viseme_FF`, H→`viseme_nn`, X→rest). **Limitation: it needs a complete audio file, so it is bake-then-play, not live-mic** (Godot's Baked Lipsync plugin states the same). For streaming TTS, run Rhubarb per sentence *after* synthesis and before playback, or use OpenFaceFX (MIT, phoneme→viseme→curves, wraps Montreal Forced Aligner) / forced alignment (WhisperX) on the known text + audio. Sources: https://github.com/xander-rudolph/game-asset-engine/blob/HEAD/docs/reference/lip-sync.md , https://godotengine.org/asset-library/asset/3629 , https://github.com/openfacefx/openfacefx/blob/HEAD/README.md (`index`).

### 4. Practical architecture for a private local companion (3 characters)

*This section is a design synthesis from the sourced components above, not a claim about any existing product.*

**Characters as data, not as models.** Model each character as a profile file (JSON): `id, display_name, avatar_file (.vrm), tts_engine, tts_voice_id, system_prompt (bio, personality, speaking style, boundaries), memory_scope, relationship: {first_met_date, days_together (computed), streak}`. That mirrors Animates' profile structure (design + bio + tags + ideal-first-date + days-together + streak) without copying its characters.
- **Character A (main companion):** Kokoro `af_heart`, warm, primary avatar.
- **Character B (second companion):** a contrasting Kokoro voice (e.g. `af_bella` / `am_fenrir`), different system prompt + avatar + memory store.
- **Character C (the user as a character):** a profile *about the user* (name, facts, preferences, birthday) that both companions read, plus optionally a user avatar/voice used when the app speaks *as* the user (e.g. reading back the user's diary lines). Do not clone the user's real voice without a deliberate, consented recording step — use a distinct prebuilt voice and label it clearly.

**Voice pipeline (all on-device, Mac-first):**
```
Mic → VAD (Silero) → STT (mlx-whisper large-v3-turbo / WhisperKit on iOS)
  → router (which character is addressed / active) → LLM (Ollama/LM Studio/MLX, 7–14B 4-bit)
  → sentence streamer → TTS (Kokoro, per-character voice; stream sentence-by-sentence)
  → audio out + RMS envelope → avatar mouth/blink/expression (same clock)
```
Stream the LLM output sentence-by-sentence into TTS so the first spoken word arrives in ~2 s (measured 2.3 s on M1 Pro in the OrionKit benchmark) instead of waiting for a full reply. Keep one TTS engine warm per active character; switching characters = switching voice id + system prompt + memory scope, not reloading a model. On iPhone, the same pipeline with smaller models: WhisperKit + a 1–3B MLX LLM + Kokoro via FluidAudio/CoreML (verified on iPhone) or Apple AVSpeech as fallback; Chatterbox/XTTS do **not** fit on iPhone.

**Per-character voice & memory.**
- Voice: a `voice_binding` per character (`engine + voice_id + rate/pitch`); store the reference audio (if cloning) *only* locally, encrypted at rest.
- Memory, three layers per character (separate stores so A never recalls B's conversations):
  1. *Short-term:* rolling transcript window (last N turns) injected into the LLM prompt.
  2. *Long-term:* SQLite tables (`facts`, `events`, `preferences`) + a local vector store (e.g. Qdrant/SQLite-vec + a small local embedding model) for semantic recall of past conversations — the same pattern as the NEXE local-memory demo (FastAPI + Qdrant + SQLite, MLX/Ollama/llama.cpp backends, Apache-2.0).
  3. *Diary:* a nightly/on-close summariser (local LLM) appends one diary entry per character per day ("what we talked about, how I feel about it"), stored per character and shown in the profile — the local equivalent of Animates' diaries. **This is not Animates' "thinking while closed":** on iOS, background processing is heavily limited, so run summarisation when the app is next opened or on the Mac (launchd/cron), not as a true always-on background agent.
- Relationship counters: `days_together = today − first_met_date` and a daily streak are trivially computed locally from the profile + a last-talked date — no server needed.

**Conversation handling.** One active speaker at a time; a simple router ("talk to A / talk to B", or a wake-name) selects the profile. Barge-in: VAD + echo cancellation stops TTS when the user speaks. Keep each character's system prompt short and distinct (bio, 3–5 personality traits, 2–3 example lines, hard boundaries) — personality drift is the main failure mode of small local LLMs, so re-inject the profile every turn and keep temperature low (0.6–0.8).

**What stays on-device vs what needs a server.**

| Component | On-device? | Notes |
|---|---|---|
| STT, LLM, TTS, VAD, avatar render, lip-sync, SQLite/vector memory, diaries, counters | ✅ Yes | Entire core loop above; no account, no cloud |
| Model/voice downloads (one-time) | ⚠️ Download once | Hugging Face / App Store voice downloads; afterwards air-gappable |
| Web search / current news / weather | ❌ Needs a server / internet | Local LLM has a knowledge cutoff; add an opt-in search API only if wanted — this is a *choice*, not a requirement |
| Screen sharing / camera vision (companion "sees" your screen) | ⚠️ Local capture, cloud brain | Capture is local (macOS ScreenCaptureKit), but a 7–14B local model cannot reliably interpret a live screen; a vision-capable local model (or cloud) is needed for Animates parity |
| Telegram texting / multi-device sync | ❌ Needs a server | Telegram bot = a server + bot token; syncing memory between Mac and iPhone needs either iCloud (Apple, encrypted) or a self-hosted sync server on the local network (e.g. the Mac as the server, iPhone as client over LAN/Wi-Fi — no public cloud) |
| Animates' "companion checks in / thinks while app closed" | ❌ Not locally on iOS | iOS background execution is restricted; on macOS a scheduled local job can do it |
| Ani / Mika / Valentine characters, voices, likenesses | ❌ Cannot run locally | Proprietary to Animation Inc./xAI; no model, no licence, no export. Build original characters instead |
| High-quality voice cloning (XTTS/F5/Chatterbox Turbo) | ⚠️ Mac only | GPU + VRAM; not on iPhone; XTTS/F5 are non-commercial licences in any case |

**Suggested build order.** (1) Mac desktop app (Tauri + Three.js/VRM *or* Godot): mic → Whisper → local LLM → Kokoro → RMS lip-sync, one character. (2) Add profiles, per-character memory (SQLite + vector) and diary summariser. (3) Add second + user characters (voice/prompt/memory switch). (4) iPhone companion app (Swift: WhisperKit + Kokoro/FluidAudio or AVSpeech + small MLX LLM; or WKWebView VRM + Mac-as-server over LAN). (5) Only then consider cloning (Chatterbox Nano, Mac) or Live2D polish.

---

## Could not verify / open questions

- **Valentine's arrival in Animates:** MyBabe/Eliza Report say he arrived Fri 9 Oct 2026; Bot & Bae (19 Oct 2026) says he had "appeared only in a story video" and was not in the app. Treat as unconfirmed/conflicting — re-check the live picker or the Companions Fan FAQ before stating it.
- **Animates affection meter:** no source confirms a numeric affection system *inside Animates* (only days-together/streak/diaries); the 0–100 five-level system is documented for Grok only.
- **Exact per-tier feature split:** sources disagree on which tier unlocks web search vs camera vs screen sharing (Aadhunik vs Companions Fan vs Bot & Bae); the official texts quoted 21 Oct 2026 (Companions Fan) are the most authoritative found: Whisper = unlimited texting/advanced memory/diaries; Heartbeat = extended limits/web search/camera; Presence = max limits/infinite memory/screen sharing/early access.
- **Animates official site content:** https://animates.ai/ is a thin landing page in search listings; its terms/privacy pages were not fetched directly in this mission — privacy claims above come via Bot & Bae's summary of them.
- **Kokoro RTF figures vary by source/method** (1.1× real-time on M1 CPU in one doc vs 0.07 long-text RTF via MLX server in another; WASM single-thread 2.0×). Treat all speed numbers as indicative — measure on the target M1 MacBook/iPhone before committing.
- **Piper voice licences** must be checked per voice (MODEL_CARD + training chain) at build time; the "commercial-safe" examples above are from secondary summaries, not a legal opinion.
- **Mission parameter not specified:** the target M1 MacBook's RAM (8 vs 16 GB) and the iPhone model were not given — they decide the largest local LLM (up to ~4B on 8 GB, ~14B on 16 GB) and whether Chatterbox/Kokoro-CoreML is viable on the phone.

## Sources

- Animates (official site): https://animates.ai/ — `index`
- Animates App Store: https://apps.apple.com/us/app/animates-life-companions/id6758621319 — `index`
- Bot & Bae, Animates review (updated 19 Oct 2026): https://botandbae.com/animates-review/ — `verified live` 2026-11-22
- MyBabe, Animates App Review: https://mybabe.app/blog/animates-app-review — `verified live` 2026-11-22
- Aadhunik, Animates Review 2026 (updated 26 Oct 2026): https://aadhunik.ai/blog/animates-app-review/ — `verified live` 2026-11-22
- Companions Fan, Plans & limits FAQ: https://companionsfan.cz/en/faq/plans/ — `verified live` 2026-11-22
- AI Companion Guides, Animates First Look: https://aicompanionguides.com/blog/animates-app-first-look-2026/ — `index`
- Eliza Report, Grok Companions: https://elizareport.com/graveyard/grok-companions/ — `index`
- Synthlust, Grok AI Review: https://synthlust.com/reviews/grok-ai/ — `index` (Grok affection 0–100 / 5 levels)
- Piper review: https://www.promptquorum.com/power-local-llm/piper-tts-review — `index`
- Piper / Kokoro / XTTS comparison: https://www.promptquorum.com/power-local-llm/local-tts-voice-cloning-piper-coqui-xtts — `index`
- Self-hosted TTS (Piper/Kokoro/XTTS/F5/Chatterbox/Silero): https://vds.guru/blog/post/self-hosted-text-to-speech-piper-kokoro-on-a-server/ — `index`
- Kokoro integration research (M1/M2 benchmarks): https://github.com/jasowills/korvid/blob/HEAD/docs/research/kokoro-tts-integration.md — `index`
- Kokoro in browser on M1 Max (WebGPU/WASM RTF): https://briantung.me/blog/tts-engines-in-the-browser/ — `index`
- Kokoro on Mac mini VM (MLX, RTF 0.07): https://www.claude.do/blog/speech-lab-mac-mini-vm-benchmarks/ — `index`
- Kokoro voices (54 voices): https://github.com/kadirnar/voice-agent-next/blob/HEAD/docs/providers/kokoro.md — `index`
- Chatterbox Nano (Resemble AI, MIT): https://www.resemble.ai/learn/models/chatterbox-nano — `index`
- Apple on-device TTS (AVSpeechSynthesizer): https://www.callstack.com/blog/on-device-text-to-speech-on-apple-devices-with-ai-sdk — `index`
- Apple TTS research (quality/latency tiers): https://github.com/xelanull/pushling/blob/HEAD/docs/archive/TTS-RESEARCH.md — `index`
- swift-tts (Kokoro/PocketTTS/Chatterbox on iPhone via CoreML/MLX): https://github.com/arraypress/swift-tts/blob/HEAD/README.md — `index`
- STT comparison on M1 Pro (faster-whisper / mlx-whisper / WhisperKit): https://github.com/mshegolev/saymo/blob/HEAD/docs/spec/STT-COMPARISON.md — `index`
- Local LLM on Mac (Ollama/LM Studio/MLX, memory rule): https://haploapp.com/blog/run-llm-locally-on-mac and https://mlx.app/learn/run-llm-on-mac — `index`
- OrionKit local voice pipeline (2.3 s, M1 Pro): https://orion-kit.com/ — `index`
- VRM explained: https://news.viverse.com/post/vrm-models-explained — `index`
- VRM avatar + lip-sync design: https://github.com/rahul-j0shi/svara/blob/HEAD/docs/revamp/03-avatar-and-lipsync.md — `index`
- Live2D SDK licence: https://www.live2d.com/en/sdk/license/ — `index`
- Rhubarb / lip-sync reference: https://github.com/xander-rudolph/game-asset-engine/blob/HEAD/docs/reference/lip-sync.md and https://godotengine.org/asset-library/asset/3629 — `index`
- OpenFaceFX: https://github.com/openfacefx/openfacefx/blob/HEAD/README.md — `index`
- Godot VRM/Live2D avatar demo (SIPSorcery): https://github.com/sipsorcery-org/sipsorcery/blob/HEAD/examples/WebRTCExamples/WebRTCGodotAvatar/README.md — `index`
- Desktop companion avatar (Tauri/WebGL): https://dev.to/xadenai/giving-an-ai-a-body-building-a-desktop-companion-avatar-for-macos-5el9 — `index`
- AITuber OnAir toolkit: https://github.com/shinshin86/aituber-onair/ — `index`
- NEXE local persistent memory (Qdrant + SQLite): https://www.jgoy.net/en/portfolio/server-nexe — `index`

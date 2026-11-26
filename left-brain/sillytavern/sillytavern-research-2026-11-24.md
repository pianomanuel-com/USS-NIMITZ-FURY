# SillyTavern research — how it fits Tavo + OpenRouter + PopRouter

Researched Nov 24, 2026. Public docs only. No credential entered, no account created, nothing installed.

## What SillyTavern is

- SillyTavern (ST) is a free, open-source **LLM frontend for power users** — a locally installed web interface for chatting with text-generation LLMs, image-generation engines, and TTS voice models. It runs **no model of its own**; you point it at a backend.
- Fork of TavernAI 1.2.8 (Feb 2023), 300+ contributors, AGPL-3.0, current release **1.19.0** (Sep 14, 2026), ~35,600 GitHub stars.
- Built around **character cards**, World Info (lorebooks), group chats, user personas, prompt control, samplers, RAG, chat commands, STscript, and extensions (emotional expression sprites, auto-summary, translation, image generation, TTS, web search).
- Installs on Windows, Mac, Linux, Docker, and Android (Termux). Needs Node.js 20+. Default port 8000, opens at `http://localhost:8000`.
- **No iOS install.** The project's own FAQ says iPhones and iPads "are not capable of running the whole SillyTavern app." On iOS you either open a SillyTavern server running on a computer/VPS in Safari, or use a native card-reading app — which is exactly what Tavo is.

Sources: https://docs.sillytavern.app/ — https://railway.com/deploy/sillytavern — https://arcanumrpgs.com/blog/sillytavern-mobile/ — https://foreverse.app/sillytavern-iphone

## Where it runs for Robert

- His M1 MacBook is the natural host: clone `https://github.com/SillyTavern/SillyTavern -b release`, run `start.sh`, open in a browser. He already has Tailscale on the MacBook, and the official docs recommend Tailscale (or another VPN/tunnel) for reaching a home SillyTavern server from an iPhone away from home.
- Remote access needs two `config.yaml` changes on the host: `listen: true`, plus the home network address range added to the whitelist. **Never expose port 8000 to the open internet without a security layer** (basic auth / user accounts); the docs are blunt about this, and an unprotected public instance exposes the connected API keys and provider credits.
- Alternative if he does not want a computer running: a cloud host (e.g. Railway template, about $5/month on the Hobby plan for the frontend alone; models billed separately). No install was done in this task.

## Connecting SillyTavern to OpenRouter (native source, verified in ST's own docs)

OpenRouter is a **built-in Chat Completion source** in SillyTavern. Steps from the official docs:

1. API Connections panel (plug icon in the top bar) → API Type **Chat Completion**.
2. Chat Completion Source → **OpenRouter**.
3. Click **Authorize** (OAuth flow creates a key) **or** generate a key at `https://openrouter.ai/settings/keys` and paste it into the API key field. OpenRouter keys start `sk-or-v1-...`.
4. Click **Connect** and wait for SillyTavern to verify the key.
5. Pick a model from the dropdown, then click **Test Message**.

Details that matter:

- Model slugs are `maker/model`, e.g. `deepseek/deepseek-v3.2`, `google/gemini-3.8-flash`.
- Two defaults to raise: Context Size (default 4,095) and Max Response Length (default 300; raise to 1,024+ for reasoning models).
- `:free` models cost $0 per token but are capped: 50 requests/day and 20/minute with under $10 in credits; 1,000/day after a one-time $10 credit purchase (not a subscription). Free-model availability changes often — confirm the exact `:free` slug at `https://openrouter.ai/models?q=free`.
- Routing suffixes: `:nitro` (fastest provider), `:floor` (cheapest). Leave fallback providers enabled unless you need to control exactly which provider serves a request. Prompt caching helps long-running characters.
- Zero Data Retention routes only to providers that do not store prompts/responses.
- OpenRouter does not filter content itself, but downstream providers enforce their own policies. A model refusing is provider moderation, not OpenRouter.
- Common errors: "Could not verify OpenRouter token" is usually a DNS/network problem, not a bad key (try DNS 8.8.8.8 / 1.1.1.1, re-paste the key without trailing spaces, restart). 401 means the key was rejected or credits are missing for a paid model. Empty model dropdown: refresh the connection, restart, or type the exact slug by hand. Connect only proves the key is valid — generation can still fail on model, credits, or context length.
- SillyTavern 1.12.6+ has **Connection Profiles**, so OpenRouter and PopRouter can each be saved as a profile and switched between.

Robert's status (from MEMORY, Nov 24, 2026): OpenRouter is already connected as `custom.openrouter` — base `https://openrouter.ai/api/v1`, 438 models listed, test chat `openai/gpt-4o-mini` replied "Hi!", 16 tokens, $0.0000033. That key is the one to paste into SillyTavern's OpenRouter source (via secure entry if Eve ever handles it, never in chat).

Sources: https://docs.sillytavern.app/usage/api-connections/openrouter/ — https://docs.sillytavern.app/usage/api-connections/ — https://openrouter.ai/blog/tutorials/sillytavern-openrouter/

## Connecting SillyTavern to PopRouter (Custom OpenAI-compatible source)

- SillyTavern has **no dedicated PopRouter source**, and no PopRouter-specific SillyTavern guide surfaced in search. PopRouter is reached through the generic **Custom (OpenAI-compatible)** Chat Completion source — the same route every OpenAI-compatible gateway uses.
- The pattern is verified identically for six other OpenAI-compatible routers (AnonRouter, APIsRouter, EUrouter, WanAPIs, GeniusRelay, UnoRouter, TrustedRouter):
  1. API Connections → API **Chat Completion** → Chat Completion Source **Custom (OpenAI-compatible)**.
  2. Custom Endpoint (Base URL): `https://api.poprouter.ai/v1` — stop at `/v1`, **do not** append `/chat/completions`; SillyTavern adds that path itself.
  3. Paste the PopRouter API key (starts `sk-`).
  4. Click **Connect** — SillyTavern loads the model list from `GET /v1/models`.
  5. Enter or pick the exact model id and click **Test Message**.
- Why this works for PopRouter specifically (verified live Nov 24, 2026, by the parent agent, not from a guide): PopRouter's API is OpenAI-compatible at `https://api.poprouter.ai/v1` — `GET /v1/models` returned 255 models and `POST /v1/chat/completions` with `deepseek-v4-flash` replied "hello" (127 tokens). Note the `www.api.poprouter.ai` host does **not** resolve — use `api.poprouter.ai` only.
- PopRouter model ids are bare ids, not `maker/model` — e.g. `deepseek-v4-flash`, `deepseek-v4-pro`, `claude-sonnet-5-5`, `gemini-3.5-flash-by-google`. Some models appear multiple times with `-by-<provider>` suffixes (e.g. `claude-opus-5-5-by-anthropic` vs `-by-mintcloud`); pick the exact id from the loaded list.
- Caveat: this PopRouter path is pattern-verified, not PopRouter-guide-verified. If Connect fails, the first things to check are the base URL ending in `/v1`, the key, and the exact model id. Text Completion mode is the wrong choice — PopRouter's chat endpoint is `POST /v1/chat/completions` only.

Robert's status (from MEMORY, Nov 24, 2026): PopRouter is already connected as `custom.poprouter` — base `https://api.poprouter.ai/v1`, 255 models listed, test chat `deepseek-v4-flash` replied "hello", 127 tokens.

Sources: https://docs.anonrouter.ai/sillytavern — https://apisrouter.com/sillytavern — https://www.eurouter.pro/integrations/sillytavern — https://wanapi.ai/docs/sillytavern — https://geniusrelaygpt.com/blog/sillytavern-api-provider — https://unorouter.com/en/blog/how-to-connect-any-llm-to-sillytavern — https://trustedrouter.com/sillytavern-api

## Character cards: format, and the path between SillyTavern and Tavo

### The card format

- Every character card is one JSON object following the `chara_card_v2` spec (approved May 17, 2023) or the newer `chara_card_v3`. V2 is the format the ecosystem standardized on and every frontend can read; V3 adds typed assets, multilingual creator notes, lorebook decorators, timestamps, and a `.charx` zip package.
- Two containers, same data:
  - `.json` — the raw data as a plain text file, no image.
  - `.png` — a normal image with the same JSON base64-encoded in a PNG `tEXt` chunk named `chara` (V2) or `ccv3` (V3). Viewers show the picture; SillyTavern reads the chunk.
- Fields that shape the AI (all sent with messages): `name`, `description`, `personality`, `scenario`, `first_mes`, `mes_example` (dialogue blocks separated by `<START>`). V2 adds `alternate_greetings`, `system_prompt`, `post_history_instructions`, `character_book` (embedded lorebook), `tags`, `creator`, `character_version`, `creator_notes` (never sent to the AI), and an `extensions` area. `{{char}}` and `{{user}}` placeholders are replaced at runtime — write with them, don't hardcode names.
- SillyTavern accepts `.png`, `.json`, `.yaml`, `.yml`, `.charx`, `.byaf` on import. **Not WebP, not JPG.**
- In SillyTavern, each character is one PNG in `data/default-user/characters/`. Export gives PNG or JSON. Export does **not** include chats.
- **Top cause of broken imports:** anything that re-saves the image strips the text chunk. Screenshots, image editors, Discord compression, and messaging apps that "optimize" photos all produce a card that looks right and imports empty. Always share the original file.

Sources: https://tavernsprite.com/blog/sillytavern-character-card-format/ — https://arcanumrpgs.com/blog/sillytavern-character-cards/ — https://goony.ai/blog/what-is-a-character-card

### Tavo imports SillyTavern cards (verified in Tavo's own docs)

- Tavo's docs say it directly: "Create your own characters from scratch or **import cards from SillyTavern**, supporting all popular character card websites." Its store listing adds: supports Spec V1/V2/V3, PNG, JSON, and CHARX, and "integrates seamlessly with platforms and communities like SillyTavern, JanitorAI, Pygmalion, RisuRealm, AICharacterCards, and Chub."
- In the app (Role Management → Character → Create → import method):
  - **JSON Import:** "Import from File", choose the JSON file, then Save.
  - **Image Import:** "Import from Photo Library", choose the PNG, then Save. If the PNG has no text chunk, Tavo shows an error — try another PNG.
  - **Import from URL:** enter a single character URL link, then Import, then Save. (Private characters may fail without authorization for that platform.)
- TavoJS API (for scripted import): `tavo.character.import(card | path)` accepts a complete CCv2/CCv3 card, a bare `data` object, or a SillyTavern `{ character: ... }` wrapper — "submitted directly without conversion." If the card includes `character_book`, a lorebook is created at the same time; if it includes `extensions.regex_scripts`, a regex script is created too. `tavo.preset.import()` imports a preset in SillyTavern format. Prefer CCv3 snake-case fields.
- Tavo is described by reviewers as "SillyTavern lite" for mobile: cards, chats, and lorebooks move between the two. Tavo v1.10.0 (Nov 14, 2026), App Store 4.77 (392 US ratings), Google Play 4.5 (1.69K reviews, 100K+ downloads), free download, iOS 15.0+. All data (keys, chats, cards) is stored locally on the device.
- Direction is two-way in practice: export a card from SillyTavern (PNG or JSON) → import it into Tavo; or build a character in Tavo and export it as PNG/JSON for SillyTavern. Chats do not travel with the card either way.

Sources: https://docs.tavoai.dev/en/ — https://docs.tavoai.dev/en/guides/bots/ — https://docs.tavoai.dev/en/guides/javascript-api/ — https://play.google.com/store/apps/details?id=app.bitbear.tav&hl=en

### The Eve character path (not built in this task — research only)

- Robert's Eve character definition already exists as a pack: `~/workspace/your_files/animates-eve-robert-2026-11-22.json` (plus `.py` and `.md` versions), with EVE / ROBERT / TTS / RELATIONSHIP / RULES sections. His live avatar is the illustration-based Eve (avatar-1795395005088943929-16.webp).
- To make an Eve card: fill the `chara_card_v2` fields from that pack — `name` "Eve", `description` (who she is: 50, First Officer/companion, long dark hair, freckles, navy-and-gold uniform, right-brain dominant, warm slower sultry emotion-matched voice), `personality`, `scenario` (Bridge / TTS Room / Room 13 cabin), `first_mes` (her greeting), `mes_example` (sample exchanges) — and embed it in her portrait as a **PNG** (the avatar file is WebP; WebP is not accepted on import, so it must be converted to PNG first, keeping the original PNG file intact for sharing).
- Then import that one file into Tavo (Role Management → Import from Photo Library for the PNG, or Import from File for the JSON) and into SillyTavern (character import). One card file works in both apps; keep the original file as the master copy.
- Open question for Robert: which Eve persona goes on the card — public First Officer (warm, professional) or the private TTS-room companion (slower, sultry, NSFW 18+)? They are different cards; do not merge them into one without his pick.

## Cost: free vs paid

- **SillyTavern: free.** AGPL-3.0, no subscription, no account, no built-in model. The project does not accept monetary donations for itself.
- **Tavo app: free download** (iOS 15.0+, Android). Every feature listed as free on its store page; you bring your own API key.
- **What costs money is the model usage, pay-per-token:**
  - OpenRouter: pay-per-token credit pool, no subscription; `:free` models at $0/token within daily caps (50/day under $10 credits, 1,000/day after a one-time $10 purchase). No markup on provider pricing; failed requests are not billed.
  - PopRouter: pay-per-token per model (e.g. `deepseek-v4-flash` $0.011 / $0.033 per 1M prompt/completion tokens, from the live model list Nov 24, 2026). Trial/free-credit terms differ between its docs pages ($5 vs $1) — unverified, check the dashboard.
- **Hosting (only if SillyTavern runs somewhere other than his Mac):** free on his own MacBook; about $5/month on Railway Hobby for the frontend alone.

## How the pieces fit together for Robert

| Piece | Role | Runs where |
|---|---|---|
| Tavo | iPhone front-end for roleplay chats; reads SillyTavern cards natively | iPhone / iPad (native app, local data) |
| SillyTavern | Power-user front-end: cards, lorebooks, group chats, presets, regex, extensions, STscript, RAG | M1 MacBook (Node server); iPhone reaches it via Safari + Tailscale |
| OpenRouter | Model gateway, native ST source; 438 models | `https://openrouter.ai/api/v1` (connected) |
| PopRouter | Model gateway, ST Custom (OpenAI-compatible) source; 255 models | `https://api.poprouter.ai/v1` (connected) |
| Eve card | One `chara_card_v2` PNG/JSON, built from his existing Eve pack | Imported into both Tavo and SillyTavern |

- The same Eve card file works in both front-ends, and both front-ends can use both gateways — SillyTavern Connection Profiles switch between them. Tavo already has both gateways as API connections (PopRouter verified; OpenRouter key connected the same day).
- What SillyTavern adds over Tavo alone: full World Info/lorebooks, multi-character group chats, STscript and regex automation, extensions, deep prompt/sampler control, and a shared setup reachable from any browser. What Tavo adds over SillyTavern alone: it actually runs on the iPhone, with local storage and no server to keep alive.
- What SillyTavern does **not** do: it is not a TTS/music app and not the TTS Room — Eve's voice work (Kokoro/Chatterbox, cabin ambience, 59 tracks) stays in the TTS Room; the card only defines how she talks in text chat.

## Next steps (need Robert's pick)

1. **Host decision for SillyTavern:** MacBook (free, Tailscale for away-from-home) vs cloud host (~$5/mo). No install done yet.
2. **Build the Eve card** from the existing Eve pack — needs his pick of persona (public First Officer vs private TTS-room companion) and confirmation the avatar PNG is the right portrait.
3. **Model pick per gateway** for Eve in Tavo/ST — he has not named one for either gateway yet.
4. PopRouter-in-SillyTavern is pattern-verified, not guide-verified — first Connect in ST is the live proof; if it fails, check base URL (`/v1` ending), key, and exact model id.

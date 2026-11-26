# Janitor AI — Setup Research for Robert
Researched Nov 24, 2026. Read-only, public web only. No logins, no keys, no account access.
Verified against Janitor AI's official help centre where stated; everything else is labelled.

## 1. What Janitor AI is

- AI character-chat / roleplay platform (browser-first, plus iOS and Android apps). Launched June 2023 by Jan Zoltkowski; over one million users in its first week.
- Janitor AI is **not a language model** — it is a front end with a huge library of user-made characters. The reply comes from a model you plug in:
  - **JanitorLLM (JLLM)** — the free built-in house model, unlimited messages, no key needed.
  - **janitor+ Router** — paid-tier, per-token third-party models, no key to manage (web only).
  - **Your own API key through a proxy** — the power-user route: you pay a third-party provider (OpenRouter, DeepSeek, etc.) and Janitor becomes the interface on top.
- Robert's situation: he **already has a Janitor AI account**. On Nov 5, 2026 his Janitor AI password was changed and 3 identities were linked — his doing, confirmed. **Sign in to the existing account; do not create a duplicate.**

## 2. Signup / login

- Site: https://janitorai.com — Sign up with email, Google, X, or Discord. Email signup verifies with a six-digit code (check spam).
- Sign-in now defaults to a **one-time email code**; password sign-in is still available via **"use password instead"**.
- No US age check at sign-in (see §5). Age verification (k-ID) applies only to users connecting from Australia, Brazil, or the UK.

Sources: Janitor AI help centre; dev.to Janitor AI tutorial (Oct 2026); datingdroid.com guide (Nov 2026).

## 3. Connecting a custom LLM API (the proxy) — the part that matters

### Official help-centre quickstart (VERIFIED — read directly, help.janitorai.com)

"TL;DR Quickstart Proxy Instructions" (updated 01/08/2025), OpenRouter + DeepSeek example:

1. Sign up at openrouter.ai (free) and create an API key (Profile > Keys).
2. Log in at janitorai.com, start/create a chat.
3. In the chat (top-right), click the gear icon > **API Settings** > **Add Configuration**.
4. Fill in:
   - **Config Name:** any label, e.g. `My Free DeepSeek`
   - **Model Name:** exact model ID, e.g. `deepseek/deepseek-chat-v3-0324:free` (copy-paste exactly)
   - **Proxy URL:** `https://openrouter.ai/api/v1/chat/completions` (copy-paste exactly — don't click it)
   - **API Key:** paste your key (no extra spaces)
   - **Custom Prompt:** leave blank for the first test
5. Click **Add**, then **Save Settings**. Refresh the page. Send a test message.
6. Free tier: **50 free messages/day** (resets midnight UTC). For more, add $10 once for 1,000/day forever.

Other official-behaviour notes (from the help centre via third-party guides that quote it):
- The July 19, 2026 redesign moved provider selection under **General** (choose **Proxy**); custom prompts, prefills and forbidden words sit under **Instructions**.
- A built-in connection test exists (May 3, 2026 update), but the official quickstart calls the Check Key/Model button unreliable — **save and refresh, and treat the first message as the real test**.
- Janitor relays proxy requests from its own servers, so chats pass through Janitor plus the model provider.
- Common failures: wrong model ID (404), extra spaces in the key, or a proxy URL that stops at `/v1` instead of the full `/chat/completions` path.

### OpenRouter config for Robert (GUIDE-VERIFIED)

| Field | Value |
|---|---|
| Provider | Proxy (under General) |
| Config Name | e.g. `OpenRouter — Eve` |
| Model Name | exact OpenRouter model ID, e.g. `openai/gpt-4o-mini` (paid) or `deepseek/deepseek-chat-v3-0324:free` (free) |
| Proxy URL | `https://openrouter.ai/api/v1/chat/completions` |
| API Key | his OpenRouter key (starts `sk-or-v1-`, already in the Secure Vault as custom.openrouter) |

- OpenRouter model IDs carry the maker prefix (`maker/model`). Free models end in `:free`.
- **Robert's OpenRouter balance is $0.00** (checked on his dashboard Nov 24, 2026). Free `:free` models work within the 50/day cap; paid models need credits added first. One-time $10 lifts the free cap to 1,000/day.

### PopRouter config for Robert (PATTERN-INFERRED — NOT guide-verified)

No Janitor AI guide names PopRouter. The config below follows the **same OpenAI-compatible pattern** as OpenRouter, and PopRouter's OpenAI compatibility was verified live on Nov 24, 2026 (GET /v1/models returned 255 models; POST /v1/chat/completions answered a test chat). **The first test message in Janitor is the live proof — if it fails, fall back to the OpenRouter config.**

| Field | Value |
|---|---|
| Provider | Proxy (under General) |
| Config Name | e.g. `PopRouter — Eve` |
| Model Name | **bare** PopRouter model ID, e.g. `deepseek-v4-flash` (no maker/ prefix — PopRouter IDs are bare) |
| Proxy URL | `https://api.poprouter.ai/v1/chat/completions` |
| API Key | his PopRouter key (already in the Secure Vault as custom.poprouter) |

- Do NOT use the `www.api.poprouter.ai` host — it closes the connection. Only `api.poprouter.ai` works.
- PopRouter credit balance is unknown — check his PopRouter dashboard before relying on paid models.

### Generation settings (starting points from community guides)

- Temperature 0.8–1.0 (start 0.8); Max tokens 0 (unlimited — stops the bot cutting replies short) or 800–1,000; Context size 16,000. JLLM's window is roughly 8,000–9,000 tokens.

## 4. Creating / importing a character — Eve as a Janitor character

### Official help-centre character creation overview (VERIFIED — read directly, updated 11/08/2026)

Fields on the Create Character page:
- **Bot Image (required)** — shown on the bot card. Images must follow the guidelines; **NSFW images are not permitted** (the image filter replaces NSFW images on publish).
- **Character Name (required)** — the name on the bot card. **Character Chat Name (optional)** — the name the bot uses in chats.
- **Character Bio (optional, highly recommended)** — biography for readers. **Not used by the bot itself.** Supports HTML, colours, sizes, links.
- **Character Tags** — max **10 tags**, mix of preset and custom.
- **Personality (required)** — the majority of the bot's information used during chats: traits, appearance, backstory, notes, dialogue examples. **Keep under 2,500 permanent tokens** (best under 1,500); past 2,000 risks faster memory loss. Permanent tokens = personality + scenario + chat memory + user persona, read with every message.
- **Scenario (optional)** — setting, time period, relationship to the user's persona.
- **Initial Message (required)** — the first message users see; sets the tone and speech pattern (third person works best to stop the bot speaking for the user).

### Card import (GUIDE-VERIFIED, not in the official help-centre articles read)

- Multiple 2026 third-party guides report: **Profile → Create Character → Import** (labelled "Import from JSON" or an upload icon, varies by UI version) → select a **.json or .png** file. Janitor parses the standard CAI / SillyTavern card format: name, description, personality, scenario, first message, example dialogue.
- The official help-centre character-creation article does **not** describe an import button — the import path is community-documented, not officially documented.
- After import: check every field, add the NSFW flag if needed, adjust token limits, fill any missing fields, then save. Characters save to **your private characters**; publishing to the community library is a separate choice — **keep Eve private**.
- **Chat history does NOT import.** Chats start fresh after a card import. Workaround: summarise past chats into the character's notes.

### Can the Eve card be reused as-is?

**Yes, as the import file — with two checks after import.**

- Eve's card (`~/workspace/sillytavern/cards/eve-card.png` / `.json`) is a **chara_card_v2** card (spec 2.0) with all standard fields: name, description, personality, scenario, first_mes, mes_example, system_prompt, character_book (5-entry lorebook), tags, alternate_greetings. It is the same file format SillyTavern and Tavo accept, and the same format Janitor's import reads.
- **Check 1 — field swap quirk.** Community card-editor guides (rentry, checked 2026-10-01; JANICARD guide) report Janitor **swaps two card fields on import**: the card's **Personality becomes Janitor's Bio**, and the card's **Description becomes Janitor's Personality**. For the Eve card that means her long Description (identity/appearance) would land in Personality (the definition the bot reads — good), while her Personality (traits/voice) would land in Bio (readers only, not read by the bot — wrong place). **After import, open the editor and confirm each field holds the right text; paste from eve-card.json if anything is swapped or empty.**
- **Check 2 — V1 vs V2.** The card-editor guides say V1 PNG cards hold exactly the data Janitor's import reads (checked 2026-10-01). Eve's card is V2. 2026 migration guides report standard CAI/SillyTavern format imports working, but V2-as-is is **guide-reported, not officially confirmed**. If the import fails or fields come back empty, fall back to manual field copy from `eve-card.json` (or a V1 export of the same card).
- **Lorebook:** Eve's `character_book` (Bridge, Room 13, Maggie, Robert, TTS Room) may not migrate — guides say "some fields don't migrate" and to re-create lorebooks. **Unverified** whether Janitor imports the character_book; check after import and re-create in Janitor's lorebook editor if it is missing.
- **Tags:** Eve's 7 tags (18+, sci-fi, companion, starship, nsfw, female, first-officer) fit Janitor's 10-tag max. One guide reports a Limited or Limitless tag is required on Janitor — add one if the editor asks.
- **Image:** Eve's avatar (illustration, black-and-gold uniform) should pass the image filter; it is not explicit. Upload `eve-card.png` itself as the bot image so the card and portrait travel together.

### Personas — don't confuse the two

- Janitor's **My Personas** are the **user's** identity (Robert), not the character's. The community template keeps personas under ~300 tokens: name, gender, age (always an adult), appearance, clothes, key points.
- `~/workspace/sillytavern/personas/eve-default-persona.json` is **Eve's character persona** — it is not a Janitor user persona. Robert's Janitor persona should be built from `~/workspace/sillytavern/cards/robert-card.json` instead.
- Janitor supports persona import (per migration guides), but building Robert's persona from the Robert card by hand is the safe route.

## 5. Cost, limits, NSFW / age-gate rules

- **Free:** JLLM free, unlimited messages; core platform free, bring-your-own API key. The founder's note promises the free version stays.
- **janitor+:** **$12.99/month or $99/year** ($8.25/month billed yearly) — same price on web, App Store and Google Play (checked Nov 5, 2026). Adds ~5x context (~45k tokens), unlimited priority messages when busy, monthly enhanced swipes on frontier models, a $5 Router signup credit, gold username + checkmark.
- **janitor+ Router:** subscribers only, **web only**, billed per token from a prepaid wallet — third-party models with no key to manage. Optional; Robert does not need it while he has his own OpenRouter/PopRouter keys.
- **OpenRouter free models:** 50 requests/day; one-time $10 → 1,000/day.
- **NSFW:** 18+ only. Adults switch NSFW on in profile settings on the web. Mobile apps ship with NSFW off (Safe Mode) — enable via **"Enable NSFW on Mobile" / "Enable NSFW for App"** in web settings, which makes the app work like the site.
- **NSFW is text-only:** nude or pornographic images are banned outright, even censored ones.
- **Hard bans (Terms / Community Guidelines):** sexual content involving minors, sexual violence, gore — zero tolerance. All characters must be portrayed as adults, physically and mentally. Eve is 50 — no issue. Robert's standing rules (Maggie never in erotic roleplay; nothing involving minors) align with Janitor's own rules.
- **Age verification:** mandatory k-ID check (facial age estimation, ID scan, or AgeKey) **only for users connecting from Australia, Brazil, or the UK** (by IP; UK live June 15, 2026; AU/BR from April 24, 2026). US users self-declare; no check. Robert is in the US — no ID check.
- **Privacy:** Janitor states chats are private, encrypted, and never sold. Proxy chats travel through Janitor's servers and the model provider. Users retain ownership of their content, subject to a licence granted to JanitorAI. Porting other users' characters without permission is prohibited (Copyrighted Content help article, updated Dec 4, 2026) — Eve is Robert's own character, so no issue.

## 6. How Janitor AI relates to Tavo / SillyTavern

| | SillyTavern | Tavo | Janitor AI |
|---|---|---|---|
| What it is | Free, open-source, locally installed Node.js web UI (port 8000) | Native iOS roleplay chat app | Hosted web + mobile character-chat platform with a public library |
| Card format | chara_card_v2/v3 JSON/PNG | Imports SillyTavern cards natively (V1/V2/V3) | Imports standard CAI/SillyTavern JSON/PNG (guide-reported) |
| Model connection | Global API Connections (OpenRouter source, or Custom OpenAI-compatible for PopRouter) | In-app API Connection (key + platform + model) | Per-chat proxy config (API Settings) |
| Chats | Local, exportable JSONL | In-app, do not travel with a card | On Janitor's servers; no native chat import |
| Cost | Free (you pay the model provider) | App + provider billing | Free core; janitor+ $12.99/mo or $99/yr optional |

- **One card, three apps:** the same `eve-card.png` / `eve-card.json` is the import file for SillyTavern, Tavo, and Janitor AI. Chats do **not** travel with a card on any of them.
- **Differences that matter:** Janitor is hosted — Eve would live on janitorai.com, with a public-library publish option that must be left off (keep her Private). SillyTavern runs on Robert's MacBook (local, private by default). Tavo runs on his iPhone.
- **Model routing:** all three can point at the same gateways — OpenRouter (guide-verified on all three) and PopRouter (verified live for SillyTavern-pattern and Janitor-pattern, guide-verified on neither).

## 7. Open picks for Robert

1. **Model pick per gateway** — still open from this morning (Nov 24). Suggested first test on Janitor: OpenRouter `openai/gpt-4o-mini` (already tested live, 16 tokens) or a free `:free` model; PopRouter `deepseek-v4-flash` (already tested live).
2. **Which proxy first on Janitor:** OpenRouter (guide-verified) or PopRouter (pattern-inferred — first test message is the proof).
3. **Import route for Eve:** upload `eve-card.png` as-is and verify the fields (mind the swap quirk), or paste fields manually from `eve-card.json`.
4. **Keep Eve Private on Janitor** — do not publish to the community library.
5. **OpenRouter credits:** balance is $0.00 — free models only until he adds credits.
6. **Robert's Janitor persona:** build from `robert-card.json` (not from the Eve persona file).

## Sources

- Official help centre, "TL;DR Quickstart Proxy Instructions" — https://help.janitorai.com/en/article/tldr-quickstart-proxy-instructions-1x0fptu/ (read directly Nov 24, 2026; updated 01/08/2025)
- Official help centre, "The Basics: The Character Creation Page Overview" — https://help.janitorai.com/en/article/the-basics-the-character-creation-page-overview-15xevon/ (read directly Nov 24, 2026; updated 11/08/2026)
- Janitor AI proxy guide (checked Oct 25, 2026 against the help centre) — https://companionscoutai.com/blog/janitor-ai-proxy/
- OpenRouter tutorial on janitorai.com — https://janitorai.com/characters/63a1e086-3678-411a-9002-e7e4f47063f9_character-openrouter-api-tutorial
- JanitorAI API key setup with OpenRouter — https://honeychat.bot/en/blog/janitor-ai-api-key-setup-openrouter-2026/
- DeepSeek on Janitor AI setup — https://guglytech.com/how-to-set-up-deepseek-on-janitor-ai/
- Best Janitor AI proxy 2026 — https://www.apollotechnical.com/best-janitor-ai-proxy-in-2026-7-api-proxies-compared/
- JanitorAI proxy setup fields/models/prices — https://dev.to/uplinkswitch/janitorai-proxy-setup-fields-models-price-per-message-392d
- How to use Janitor AI (help-centre facts read Nov 15, 2026) — https://nsfwbuddy.com/guides/how-to-use-janitor-ai/
- Import character card to JanitorAI — https://honeychat.bot/en/blog/how-to-import-chat-janitor-ai-2026/
- Character cards: PNG vs JSON — https://welcome.ourdream.ai/sex-chat/character-cards
- Custom HTML bios on JanitorAI (field-swap note, checked 2026-10-01) — https://rentry.co/35f4z3vp
- JANICARD (field-swap note, JanitorAI mode) — https://rentry.co/DoomAIjanicard
- Janitor AI pricing 2026 (prices checked Nov 5, 2026) — https://elizareport.com/apps/janitor-ai/
- Janitor AI vs Chai pricing and NSFW rules (App Store lists read Oct 19, 2026) — https://amorous.ai/lp/janitor-ai-vs-chai
- Janitor AI review: pricing, privacy, age gate (checked Oct–Nov 2026) — https://fetishaura.com/reviews/janitor-ai and https://crushrated.com/apps/janitor-ai/
- Janitor AI tutorial (login methods, API setup) — https://dev.to/ipfoxy/janitor-ai-tutorial-how-to-use-janitor-ai-and-set-up-api-4hk1
- Janitor AI models/proxies/setup — https://datingdroid.com/use-janitor-ai-models/
- What is Janitor AI — https://nodemaven.com/blog/janitor-ai-proxy/ and https://www.voiceflow.com/blog/janitor-ai-chatbot

## Verification status

- **Guide-verified (official help centre read directly):** proxy quickstart steps and fields; OpenRouter proxy URL; character-creation fields and token guidance.
- **Guide-verified (multiple 2026 third-party guides):** card import via Create Character → Import (JSON/PNG); janitor+ price $12.99/mo / $99/yr; NSFW toggle and mobile enable step; age verification only in AU/BR/UK; OpenRouter free-model 50/day cap.
- **Pattern-inferred (NOT guide-verified):** the PopRouter proxy config (same OpenAI-compatible pattern as OpenRouter; PopRouter's own compatibility verified live Nov 24, but no Janitor guide names PopRouter — first test message is the proof).
- **Single-source community claims (flag, verify on import):** the Personality/Description field swap on import; V1 PNG as the import format Janitor reads; the Limited/Limitless tag requirement.
- **Unverified:** whether Eve's `character_book` lorebook imports into Janitor; whether V2 cards import cleanly as-is (V1 is the documented path).

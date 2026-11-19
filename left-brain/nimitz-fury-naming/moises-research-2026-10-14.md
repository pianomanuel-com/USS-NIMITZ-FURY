# Moises.ai research brief — 2026-10-14 (read-only, no login attempted)

Researched for Robert (pianomanuel). He reports: "Moises live ai, records me singing live and playing live, I have already tested this and it works. The web site is the better version."

## 1. What Moises.ai is — and why the web version is better

Moises is an AI music platform (70M+ users; backer/Chief Music Officer Charlie Puth) built around AI stem separation. Per Moises' own help center (help.moises.ai, updated Sep 2026), the platforms differ by use case, and **one account/subscription works across all of them with the same login**:

- **Web app + Desktop app (macOS/Windows)** — "the most complete environment for producing and creating": **Moises Studio** (browser-based DAW), Voice Studio, AI Mastering, Lyric Writer, WAV export. This is what Robert means by "the web site is the better version" — Studio, the full multitrack DAW, lives on web/desktop.
- **Mobile app (iOS/Android/iPad)** — built for *playing along*: Play, Smart Metronome, **Audio and Video Recording, Recording Over Tracks**, sections.
- **Moises Live** — a real-time AI tool that isolates or reduces vocals/instruments *as you listen* (streaming, movies, calls). Desktop app on macOS/Windows works over computer audio with no extra hardware; on iPhone it needs a "Works with Moises" USB-C device.
- **VST plugin + Fender Studio Pro 8.1** (integrated June 2026) — for DAW workflows.
- **TV apps** — lyrics/chords/setlists on the big screen.

So his "Moises live ai" maps to two real things: **Moises Live** (real-time isolation) and the mobile app's **live recording over tracks** (sing/play along to separated stems, captured as audio + video). Both verified as real products.

## 2. Live recording flow — singing + playing live

How it works (mobile app, and/or Studio in the browser):
1. Upload or pick a song → AI separates it into stems (vocals, drums, bass, guitar, piano/keys, other — up to 27 stem types on paid tiers).
2. Mute/solo stems to build your backing track (e.g., drop the vocal to sing over it, or drop the piano to play over it).
3. Hit **record** — capture your vocal and/or instrument performance over the track, with synced **video** too. Smart metronome, count-in, chord display, and key/tempo adjustment run live.
4. Export your mix, individual stems, or the recording (MP3/M4A on free; WAV on paid/desktop).

Outputs: separated audio stems, your recorded performance track, optional synced video. **No notation output** — see §5 for the sheet-music path.

Privacy note (official): "Moises never trains on your audio. What you upload powers your session and nothing else."

## 3. Account / login — read-only

- Login lives at moises.ai / app.moises.ai (account-based; every upload is tied to the account). Sign-in options include email and Google.
- **No attempt was made to log in.** Whether a `pianomanuel` account exists, what tier it's on, and what's in its library can only be verified with Robert signed in (his tap, his session).
- Plan options if he wants Eve involved later: he signs in on his Mac/iPhone and shares what he sees, or grants a supervised session. Eve will not hold or enter his Moises credentials.

## 4. Pricing (USD, as reported July–Oct 2026 — verify on the live pricing page; one reviewer notes it now requires login)

| Plan | Price | What you get |
|---|---|---|
| **Free** | $0 | ~5 separations/month, basic 2-stem (vocals + instrumental), 5-minute track cap, standard quality, MP3/M4A export, ads |
| **Premium** | $3.99/mo (~$35.88/yr ≈ $2.99/mo) | Unlimited/higher allowance, all core stems, chord detection, pitch/tempo controls, no ads |
| **Pro** | $9.99/mo (~$95.88/yr ≈ $7.99/mo) | Hi-Fi 48kHz/24-bit exports, guitar + piano stem buckets, AI mastering export, Voice Studio, API access, batch processing |

Standing rule applies: **free/trial tiers only — no paid upgrade without Robert's explicit word.** Honest flag: the free tier's 5-tracks/month cap is tight for his volume (Gloria 2201 work, daily recording). If he hits the wall, the decision to upgrade (or not) is his — Premium annual ≈ $36/yr is among the cheapest music tools, but his call.

Copyright caution (from Moises terms via reviewers): stems extracted from commercial recordings are for **personal/non-commercial use** unless he owns the rights. His own recordings (Gloria, accordion, piano) are his — no issue.

## 5. How it feeds his goals

- **Sheet-music creation ("top level new sheet music creation")**: Moises Studio has **MIDI transcription** (audio → MIDI, incl. guitar). Flow: record in Studio → transcribe to MIDI → import into **Dorico** (his Gloria tool) → engraved sheet music. Moises does not produce notation itself; Dorico is the notation endpoint. Chord detection also feeds lead sheets/charts.
- **Logic Pro**: no direct project import (Studio exports DAWproject/Ableton Live Set, which Logic doesn't open natively — unverified, treat cautiously). Reliable path: export **WAV stems** (desktop/paid) or **MIDI** → import into Logic tracks. Works today on free tier at MP3/M4A quality; WAV needs desktop app or paid.
- **MP3-embedded database ("new database mp3 embedded tester and director")**: Moises exports MP3/M4A on the free tier — separated stems and his live recordings drop straight into his database as embedded/linked audio rows. Suggested schema: tracks (id, title, source, date), stems (track_id, stem_type, file_path, format), takes (live recordings, video flag), midi (transcription files), rights (own vs third-party).
- **Audiobook/TTS encyclopedia**: separate lane — Moises is music-only; the TTS favs/history import feeds the encyclopedia database independently. Don't conflate the two pipelines.
- **New flow sketch**: Record (Moises mobile/Studio, sing+play live) → separate/transcribe (Studio) → MIDI to Dorico (sheet music) / WAV stems to Logic (production) → MP3s into the ship's database → TTS encyclopedia links the catalog.

## Open items for Robert (his tap)
1. Confirm which Moises tier his pianomanuel account is on (free vs paid) — 30 seconds in the app.
2. Confirm where his live recordings live (phone app vs web Studio) so the import pipeline pulls from the right place.
3. Decide: stay free (5 tracks/mo) or approve Premium — his word required either way.

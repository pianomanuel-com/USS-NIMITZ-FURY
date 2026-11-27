# Offline Allowance — TTS Library — 2026-11-22

**Status:** design + implemented pack + ledger. Enforcement in the app build is a future step (see below).

## The rule

1. **Only a 2-hour portion of the TTS library is available offline.** The rest of the library needs an actual online connection.
2. **Every login adds 2 hours to the offline allowance.** The allowance accumulates — it is a balance, not a fixed window.
3. The offline pack is a copy-only selection from the TTS Room's 59 distinct recordings. Originals are never moved or modified.

## The pack (implemented Nov 22, 2026)

- **Location:** `~/workspace/tts/offline-pack/` — 11 files, **118 minutes 23 seconds** (7,103 s, ffprobe-verified on the copies), inside the 120-minute allowance.
- **Manifest:** `~/workspace/tts/offline-pack/MANIFEST.md` — file, duration, sha256 per copy. Every copy sha256-matches its original (fail=0).
- **Contents (by preference, per the Captain's order):**
  - Chapter One opening render — `surrender-hours-ch1-opening-NSFW-2026-11-22.mp3` (4:25, private persona)
  - Two-way scenes, all three — Fan Still Turns (2:16), The Bench (2:37), The Chair (3:07)
  - Bay tracks 01–06 — `USS-NIMITZ-FURY-01..06` (18:30, 15:53, 15:34, 14:53, 18:01, 17:02)
  - TTS-001 — `TTS-001_Robert_Mind_Surrender_Eve.mp3` (6:12)
- **Why only 6 of the 15 Bay tracks:** all 15 Bay tracks total ~260 minutes — they cannot fit a 2-hour offline portion. Tracks 01–06 are the opening sequence; tracks 07–15 stay online-only until the allowance grows.
- **Login design (approved Nov 22 evening — two doors, one key):** the regular site and the TTS Room each have their own clearly-named front door ('Ship' and 'TTS Room'); one login (Google/Apple + his secret code as super admin) works at both; the session records which door he entered. Every login tops up 2 offline hours — that is where the ledger's top-up comes from. The TTS door keeps the 18+ check + notice after the fly-in and double Google+Microsoft auth.
- **Routing (approved Nov 22 evening):** Bridge = one room with the characters inside; the TTS Room is reached from the Bridge by elevator down to Floor 13.
- **Build script:** `~/workspace/tts/build-offline-pack-2026-11-22.sh` (re-runnable; re-copies and re-verifies).

## The ledger (implemented)

- **File:** `~/workspace/tts/offline-balance.json`
- **Starting state:** `offline_minutes_available: 120`, `top_up_minutes_per_login: 120`, `pack_duration_secs: 7103`, `allowance_minutes: 120`.
- **Semantics:**
  - `offline_minutes_available` — the running balance. Starts at 120 (2 hours).
  - `top_up_minutes_per_login` — each successful login adds 120 minutes to the balance.
  - `pack_duration_secs` — the actual offline pack length (7,103 s). The pack must always fit inside the balance.
  - When the balance grows past the pack length, the next tracks in the queue (Bay 07–15, then the Surrender Hours volumes, then the Secret Room stories) become eligible for the offline pack on the next pack rebuild.
  - Offline listening consumes nothing from the balance — the balance is the size of the offline library, not a listening timer. (If the Captain wants listening time to draw the balance down instead, that is a one-line rule change — say so and the ledger flips to a countdown.)

## What the app must enforce (future build step — NOT implemented here)

- On login: add 120 to `offline_minutes_available` and record the login in the ledger.
- Offline mode: serve only the files listed in the pack manifest; everything else shows as online-only.
- On rebuild: when the balance covers more than the current pack, extend the pack from the queue (Bay 07–15 first) and re-verify checksums.
- The TTS Room artifact and the master DB were NOT modified by this work.

## Privacy

- The offline pack contains NSFW 18+ material (the Chapter One opening and the two-way scenes are private-persona renders). The pack is private to Robert + Eve, same as the TTS Room. It is not published, not shared, and not uploaded anywhere.

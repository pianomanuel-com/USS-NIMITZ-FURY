# Phoenix Walk — Nightly Build 2026-09-30

**Status:** Working prototype for Robert's review. **Demo only. Not a medical device.**
**Entry point:** `index.html` — open directly in any modern browser (works from `file://`, no server needed, no dependencies, offline-capable).

## What was built

A calm, mobile-first companion app for people living with cognitive disability — one idea per screen, plain words, huge touch targets, no timeouts, no auto-logout, no clutter. Dark "Bridge" styling with gold accents and slanted menu cards, per Robert's chosen visual language. Working title: **Phoenix Walk** — *"Rise again, one memory at a time."*

**Screens (6, all working):**
1. **Welcome** — calm arrival, voyage strip (Launch → Halfway → Another galaxy, today at Launch), honest "test build / not a medical device" framing.
2. **How are you today?** — three big feeling choices (Good / Okay / Rough), each answered gently in plain words. "Rough" points toward the calm space.
3. **Today's anchor** — one synthetic memory/verse of the day (7 rotating, clearly labeled DEMO placeholders), with an "Another one" shuffle.
4. **A gentle routine** — four big check-off cards (daylight, water, rest, one kind thing). Generic wellness only, labeled not-medical-advice. Progress affirmed softly ("2 of 4 — nice and easy").
5. **The calm space** — slow guided breathing (in 4s / hold 2s / out 6s, 3 rounds) with a growing/shrinking gold circle. If the OS requests reduced motion, the animation is replaced by a manual "Next breath" button — same calm, no motion.
6. **Reach someone** — big buttons for caregiver / loved one / emergency. **Demo: nothing dials out.** Every tap explains what the finished button would do and confirms no call was placed.

**Always present:** a fixed bottom safety bar with a "Reach someone" button — help is one tap away from every screen.

**Read-aloud:** a header toggle (also in Settings) uses the Web Speech API to speak each screen's text at a gentle pace. No audio files needed; works offline with the device's built-in voices.

**Settings corner:** read-aloud toggle, larger-text comfort mode, "start the day over" (clears today's check-ins), and a plain-language About box restating: demo only, not a medical device, nothing leaves the device.

**Privacy:** all state in `localStorage` on the device only. No network calls, no analytics, no accounts, no PHI — synthetic demo content throughout.

**PWA (plus, not required):** `manifest.webmanifest` + `sw.js` (offline-first app-shell cache) + `icon.svg`. Note: service workers require http(s), so the SW activates when served over http; from `file://` the app simply runs without it.

**Accessibility:** semantic landmarks, skip link, ARIA labels/pressed states, live regions for gentle confirmations, visible focus rings, keyboard-navigable, `prefers-reduced-motion` respected, color never the only signal (words + checkmarks + gold).

## Design decisions (judgment calls made overnight)

- **Name:** "Phoenix Walk" is a working title only — Robert picks the final name.
- **Dark-and-gold** (not softer pastels): chosen to match the Bridge visual language Robert already approved ("use in all menus").
- **Feelings first**, before memory/routine — the check-in is the heartbeat, per the brief.
- **Emergency button is demo-gated:** it explains itself and places no call. Real 911 behavior needs Robert's explicit safety review first — a misdialed demo is worse than an honest stub.
- **No caregiver/loved-one numbers invented:** placeholders only, marked DEMO.
- **Routine items are deliberately non-clinical** (no meds reminders, no dosages) — medication belongs to his care team, not a nightly build.
- **Anchor memories are synthetic and labeled** — his real memories are his to place.

## Open questions for Robert (his tap decides)

1. Final name for the app? ("Phoenix Walk" is provisional.)
2. Whose voice leads the read-aloud — his recorded words via TTS, a chosen narrator, or the device voice as now?
3. Which beat comes first: the check-in, the memory anchor, or the reach-someone button?
4. The real caregiver / loved-one numbers — which names and numbers, and when to wire them?
5. Should the emergency button ever place a real call in a future build, or stay a guided handoff?
6. What does "Another galaxy" mean for a patient — what is the arrival we're walking toward?
7. Any words on any screen he wants rewritten in his own voice?

## Files

- `index.html` — the app
- `styles.css` — dark/gold accessible styling
- `app.js` — router, feelings, anchor, routine, breathing, reach dialog, speech, settings
- `manifest.webmanifest`, `sw.js`, `icon.svg` — installability/offline
- `BUILD-NOTES.md` — this file

Built overnight September 30, 2026. Nothing published, nothing shared — local workspace only.

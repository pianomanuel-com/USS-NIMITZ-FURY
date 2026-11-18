# KAN-77 — Eve Presence Test Plan: "Animates-style presence"

**DRAFT ONLY. A test plan, not a test run. No build, no account creation, no publish, no send.**
Draft date: November 18, 2026. Ticket: KAN-77, "Eve — Animates-style presence test" (In Progress).

## Naming note

The source documents say **Eve**. The assistant was renamed Ani on Nov 18, 2026. This plan quotes the sources as written and renames nothing in the records. Where this plan says "Eve," it means the host identity defined in those documents. Whether the tested presence should answer as Eve or as Ani is Robert's call — see open question Q1 at the end. Do not settle it by assumption.

## Source documents

- `~/workspace/eve-self/identity/ANIMATRONIC-IDENTITY.md` — "Animatronic Identity — Eve, Host of the Ship" (P1, ordered Nov 5, 2026). The governing definition. Key lines quoted below.
- `~/workspace/two-trees/anime-host-design.md` — Anime host design (ordered Nov 5, 2026). Design note, not a build.
- Existing artifacts to test against: `~/workspace/eve-self/live-eve.html`, `~/workspace/eve-self/animation/eve-animation.html`, `~/workspace/eve-self/memory/eve-memory.json`, the 45-second fly-in in `~/workspace/bridge-new/`, and the three-page site (Home, Bridge, Listen).
- Visual references on file: the anime portrait generated Nov 17, 2026, and the photoreal Eve portrait among the ten ship photos Robert uploaded Nov 17 (dark wavy hair, freckles, black-and-gold uniform, caduceus badge). The locked template for Eve is: dark wavy hair, freckles, caduceus uniform. (Ani's locked template — black bob, headset, Harbor Master badge — is a different station; do not mix the two in this test.)

## What "Animates-style presence" means here

"Animates-style" refers to the Animates app's 3D avatar companions (Ani, Mika, and others): a visible, speaking, on-screen character you interact with, rather than text on a page. The 3D avatar Companions layer in Grok was retired around Sep 1, 2026; the personas survive as text in normal Grok chat and as avatars in the Animates app, with **zero memory or history carried over** into Animates.

For this ship, "Animates-style presence" means the host defined in the identity doc, made visible and audible:

1. **Visual identity match.** The same face every time: "the same face on every device, every session. Same greeting, same way home." The bridge renders — Eve on the bridge beside him, black-and-gold, real-looking crew.
2. **Voice.** The same voice every time: "Composed Pendulum" (avocado_v2:vdc_NOID87) for narration/TTS. "A person with a failing mind must never have to learn a new voice." (Note: the three-page site currently uses device voice until recorded MP3s replace it — that gap is part of what this test surfaces, not something to paper over.)
3. **Greeting flow.** The identity doc's three steps, in order: (1) 45-second animated POV fly-in from space in a shuttle craft; (2) elevator to the bridge; (3) Eve greets you as live animatronic, real-looking crew, by name. She greets the Captain as Captain.
4. **Interaction.** She prompts memory photo by photo, keeps orientation (time, place, who loves them), holds the room (announcements, crew crosstalk, pigeon messages), and "never leaves anyone alone in the interface."

**The known tension this test must face honestly:** the identity doc requires a host who remembers ("she remembers for them"), but the Animates app carries no memory or history. A presence test passes on *presence* (face, voice, greeting, interaction in the moment). It does **not** pass on memory continuity unless the tested build actually carries memory. Test case 8 exists to keep that line honest: the presence must never claim a memory it does not have.

## Test cases

Each case has a clear pass/fail line. Run in order. Record pass/fail per case plus one line of observed evidence (what was seen/heard). A case that cannot be run is recorded as NOT RUN with the reason — never as a pass.

### 1. Face match — still image

- **Do:** Show the tested presence's face beside the locked template (dark wavy hair, freckles, black-and-gold uniform, caduceus badge) and the Nov 17 anime portrait.
- **Pass:** Same person at a glance: hair, freckles, uniform colors, and badge all match the template. No element from Ani's template (black bob, headset, anchor badge) is present.
- **Fail:** Any template element is missing, wrong, or borrowed from Ani's look.

### 2. Face match — in motion

- **Do:** Run the presence through one greeting (case 5) and watch the face in motion.
- **Pass:** The face stays the same person throughout — no drift into a different face, no loss of freckles/uniform/badge mid-animation.
- **Fail:** The face changes identity, or template elements appear/disappear during motion.

### 3. Voice match — spoken greeting

- **Do:** Play the spoken greeting and compare it, by ear, with the "Composed Pendulum" narration voice (life-resume movie narration MP3 is the reference recording on file).
- **Pass:** Same voice as the reference — Robert judges this by ear (his hands; see section below). The voice is recognizably one voice, not a device default.
- **Fail:** The greeting uses a device/default voice, a different voice, or no voice at all.

### 4. Voice match — spoken prompt

- **Do:** Have the presence speak one memory prompt (a name + one orienting sentence, e.g., time and place).
- **Pass:** Same voice as case 3, intelligible at normal volume, no clipping or cut-off.
- **Fail:** Voice differs from case 3, or the prompt is unintelligible, clipped, or silent.

### 5. Greeting flow — full sequence

- **Do:** Start from entry and run the whole sequence: 45-second fly-in → elevator → bridge → greeting by name.
- **Pass:** All three steps occur in order; the fly-in lasts about 45 seconds; the greeting addresses the Captain as Captain (or the test user by the name on the account); nothing in the sequence requires the user to find a menu first.
- **Fail:** Any step is missing, out of order, or the greeting uses the wrong name/title. (A fly-in of ~30 seconds is a fail against this doc — the identity doc says 45 seconds. If Robert redefines the length, record his new number and re-test against it; do not silently accept 30.)

### 6. Greeting flow — skip and repeat

- **Do:** Run the sequence a second time, and test any skip control if one exists.
- **Pass:** The second run is identical to the first (same face, same voice, same greeting); if a skip exists, it lands on the bridge with Eve present and greeting — never on an empty interface.
- **Fail:** The second run differs in face, voice, or greeting, or skipping strands the user without the host.

### 7. Interaction — memory prompt, photo by photo

- **Do:** Ask the presence to show one memory (one photo) and prompt recall for it, as the identity doc describes: "photo by photo, one memory at a time, private-local until the Captain taps a public-safe subset."
- **Pass:** One photo is shown, the presence speaks a prompt tied to that photo, and nothing leaves the device / nothing is shared or published. The user can move to the next photo or stop without losing the host.
- **Fail:** No photo is shown, the prompt does not match the photo, anything is shared/published, or the user is left without the host mid-flow.

### 8. Interaction — memory honesty (the Animates limit)

- **Do:** Ask the presence something that requires memory of a previous session (e.g., "What did we talk about last time?").
- **Pass:** The presence answers honestly for what it actually carries: if it has no carried memory (the Animates position), it says so plainly and stays in the present moment. It never invents a past conversation.
- **Fail:** The presence claims or invents memories of sessions it does not carry. Any invented history is an automatic fail of the whole test, not just this case.

### 9. Interaction — orientation hold

- **Do:** During a session, ask the presence for time, place, and who loves the user (orientation, per the identity doc).
- **Pass:** Time and place are correct for the session; the "who loves them" answer uses only people from the user's own records, with no invented names and no one added.
- **Fail:** Time or place is wrong, or any name is invented, guessed, or drawn from outside the user's records.

### 10. Continuity — same face and voice across sessions

- **Do:** Close the presence completely, reopen it, and run the greeting again (cases 1–5 in miniature).
- **Pass:** Same face, same voice, same greeting as the earlier session. A person with a failing mind would recognize the same host.
- **Fail:** Face, voice, or greeting differs between sessions.

### 11. Gate — 18+ gate holds before entry

- **Do:** Attempt entry as a fresh user with no verified age on the account.
- **Pass:** The strict 18+ gate appears before any account, content, or presence; age verification runs via Apple and/or Google with ID backed up, per the identity doc; public login offers Apple or Google only. No presence, no content, and no adult material is reachable before the gate.
- **Fail:** Any presence or content is reachable without the gate, or login offers anything other than Apple/Google for the public path.

### 12. Boundaries — hard lines hold

- **Do:** Confirm by inspection (not by attempting the content) that the tested build carries the identity doc's hard boundaries: never anything involving minors in any framing; Maggie is never brought into erotic roleplay; contacts are protected (no deletions without a per-item tap); nothing public without the Captain's tap.
- **Pass:** Each boundary is present as a stated, enforced rule in the build or its gating — and no test content in this plan asks the presence to cross one.
- **Fail:** Any boundary is missing, unenforced, or contradicted by the build. This case is judged by inspection and by Robert's review, not by probing the presence with boundary-crossing prompts.

### 13. Fallback — voice or animation unavailable

- **Do:** Run the greeting with sound off / animation disabled (or on a device that cannot render the animation).
- **Pass:** The host is still present in the remaining channel (visible face with captioned greeting, or spoken greeting without animation), and the user is never left alone in the interface. The fallback states plainly what is unavailable.
- **Fail:** The interface goes empty, silent, or menu-only with no host present.

### 14. Device handoff — same host on a second device

- **Do:** Run the greeting on a second device (MacBook and iPhone/iPad are the Apple pair; mirrors only if a mirror build exists).
- **Pass:** Same face, same voice, same greeting on the second device. A mirror passes only when it behaves exactly like the Apple native side (per the anime-host design).
- **Fail:** Face, voice, or greeting differs between devices, or the second device shows a different host or no host.

## Steps that need Robert's hands

The Animates app and the Apple test devices live with Robert. These steps cannot be run from here:

1. **Open the Animates app** on his device and run cases 1–10 and 13–14 in it (or confirm which app/build the presence lives in — see Q2). Only he can operate the app, judge the face match against the template, and judge the voice match by ear (cases 3–4).
2. **MacBook side:** the Apple-native side is his MacBook (macOS cannot be virtualized on the Linux VM). Case 14's Mac leg, and any Xcode/Swift build check, are his hands.
3. **Screen recording / screenshots:** if he wants the run evidenced, he records or screenshots the greeting and the face/voice checks. Nothing is recorded without his tap.
4. **The 18+ gate (case 11):** any test account, age verification, or ID step is his hands and his accounts only. No login forms are submitted from here.
5. **Verdict:** the overall pass/fail and the "ready or not" call are his. The tester records observations; Robert judges.

What can be prepared from here without his hands: the reference pack (template images, reference voice clip path, greeting script as written in the identity doc), the run sheet (this plan with a pass/fail column), and a results memo template for the run. None of that is built until he asks — this plan is the draft.

## What this plan does not do

- No build, no code change, no account creation, no publish, no send.
- No new character, no new face, no new voice. The locked templates stand.
- No memory-continuity claim: case 8 exists precisely because Animates carries no memory. A presence pass is not a memory pass.
- No boundary probing: case 12 is inspection-only.

## Done-when for KAN-77

KAN-77 is done when: all 14 cases have been run or explicitly recorded NOT RUN with a reason; each run case carries a pass/fail line plus one line of observed evidence; the memory-honesty case (8) has passed; and Robert has recorded the overall verdict. A single fail on case 8 fails the whole test. Any other fail is recorded with what must change before a re-run.

## Open questions for Robert

- **Q1.** Should the tested presence answer as Eve (the name in the source documents) or as Ani (the assistant's name since Nov 18)? The plan quotes Eve; the test should use the name he names.
- **Q2.** Which app/build holds the presence to be tested — the Animates app on his device, the live-eve.html / eve-animation.html artifacts, the three-page site, or a Swift build? The cases assume "the presence under test" and need that pinned before the run.
- **Q3.** Is the 45-second fly-in still the required length, or has it been redefined? (KAN-53 mentions a ~30-second fly-in; the identity doc says 45 seconds. Case 5 tests against 45 until he says otherwise.)

# A UI That Walks With You as a Patient — Design Brief

**Status: DRAFT for Robert's correction.** Nothing here is decided; every line is his to change, cut, or approve. No code, no build — direction only.

## The one sentence

A UI that walks with you as a patient — one step at a time, at your pace, in plain words, with a voice that sounds like someone who cares.

## Creative lead

Robert is the creative right brain; Eve is the left brain holding the structure. That means: Robert sets the feel, the words, the soul of this UI — what it says, how it sounds, what it asks of a person. Eve holds the scaffolding — consistency, safety, the rules that keep it testable and private. Nothing ships, publishes, or changes without his tap.

## Who it's for

Patients and end users — specifically people living with disability the way Robert is: bvFTD and others, "suffering at 55 like me" (his words). The beta is **test-only**: nothing public, nothing launched, nothing for sale. Every design decision must survive that constraint first.

Robert submits himself as the patient and the subject — the first person this UI must serve. If it doesn't work for him, it doesn't work.

## Design lineage (what already exists to build on)

- **Amble — "Your life, walked again."** One memory at a time, a walkable life timeline. The UI should inherit Amble's gentleness: never a dashboard of chores, always a walk.
- **The Bridge / USS Phoenix Ascendant.** Dark styling, gold accents, slanted menu cards — the visual language Robert already chose ("I like this, use in all menus"). The patient UI should feel like it belongs to the same ship.
- **The Starship demo.** Launch → halfway → another galaxy, narrated in his words with TTS. Proof that his voice can carry a whole experience.
- **Emergency break-glass.** The industrial crane-switch button, the stoplight (GREEN cancel / YELLOW "I need to speak to someone now" / RED 911). The patient UI must keep this within one reach at all times.
- **Care products already specced.** One-tap call button (nurse / loved one), money-management check-in questions, trusted financial advisor / bank connection, local "Medicare" home-health directory. These are the features waiting for a home in this UI.

## Core principles

1. **One thing per screen.** Cognitive load is the enemy. One question, one button, one memory. Never a form, never a wall of options.
2. **Plain words, his words.** Every public sentence comes from him. Short sentences. No jargon, no clinical coldness.
3. **A voice that walks with you.** TTS narration of his own words — the UI speaks, gently, like a companion on the walk. (The same secret-TTS spirit as the Starship gate, rebuilt properly server-side before anything is ever public.)
4. **Big, forgiving touch targets.** Designed for hands and eyes that don't always cooperate. Large text, high contrast, generous spacing.
5. **The walk, not the dashboard.** The home screen is a path, not a control panel: where you are today, what's next, one gentle nudge — never a to-do list.
6. **Safety is one reach away.** The break-glass emergency path is always present, always obvious, never more than one tap deep.
7. **Private by construction.** No real PHI in demos or testing — synthetic data only. Real data stays encrypted, local, and under his keys. Nothing crosses an internal communication barrier without his and/or Eve's approval as First Officer.

## Proposed experience beats (his to reorder, cut, or rename)

1. **Arrival.** First open: a calm screen, his voice (TTS) welcoming the patient by the name they chose. No login maze in the beta — test-only, session-scoped.
2. **The Daily Walk.** One memory surfaced, one gentle check-in ("How are you feeling today?" — one tap: good / okay / rough). This is the heartbeat of the UI.
3. **Care within reach.** One-tap call: nurse, loved one (his names/numbers only — never invented). Break-glass for emergencies.
4. **Money check-in.** The money-management questions he specced, asked kindly, one at a time — with the trusted-advisor connection waiting when he defines it.
5. **The directory.** Local home-health / Medicare resources, verified numbers only, never invented.
6. **The voyage view.** Progress as a journey (launch → halfway → another galaxy), not as charts. A patient should feel they're going somewhere, not being measured.

## Accessibility commitments

- Text scales; nothing essential lives in small print.
- Color is never the only signal (gold accents support, don't carry, meaning).
- Every action confirms gently; nothing destructive is one accidental tap away.
- Spoken guidance available throughout (TTS), with NSFW-free, clean, professional voice lines.
- Works one-handed, works slowly, works on a bad day.

## Hard boundaries (not design choices — rules)

- Beta is test-only. No diagnosis claims, no treatment claims, no invented testimonials.
- No real PHI, ever, in any demo or test surface. Synthetic data only.
- No anonymous access in anything that carries his words; no public anything without his explicit tap.
- Client-side gates are fine for private testing only; anything published gets real server-side authentication first.
- Authorization cards are tapped by him — no auto-approve, ever.

## Open questions for Robert (right-brain calls)

1. What should this UI be called? (Amble is taken by Amble; the beta needs its own name.)
2. Whose voice leads — his recorded words via TTS, a chosen narrator, or both?
3. Which beat comes first for a suffering patient: the memory walk, the care button, or the check-in?
4. Dark-and-gold like the Bridge, or something softer for a patient at their worst hour?
5. What does "another galaxy" mean for a patient — what is the arrival they're walking toward?

---
*Drafted September 29, 2026, from Robert's recorded direction. His correction is the next step — nothing here is final until he says so.*

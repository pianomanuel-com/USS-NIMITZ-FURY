# User Story — Ani: Portable Animatron Companion (LLM + Animation)
Created Oct 20, 2026 at the Captain's order: "Ani - Animatron like Grok Companions, llm and animations use the best portable."
Filed in Jira project PMC (key reported in chat when the create lands). Cross-reference: hierarchy draft, Epic D addendum.

## Story
As Captain of the USS-NIMITZ-FURY, I want an Ani-class animatron companion — an animated character in the spirit of the Grok Companions, driven by an LLM and brought to life with real-time animation — built on the best portable technology available, so the companion is not locked inside anyone else's app: she runs from the mission's own site, in a single click, and travels with the portable archive.

## Why
- The ship already has a companion presence (Eve — whose character reference in IDENTITY.md is Ani-class). This story gives that presence an animated, embodied form on the Bridge.
- Grok Companions prove the shape; the mission's version must be portable and his: his data, his gates, his archive.

## Acceptance criteria
1. **Character**: an original adult animatron companion (Ani-class), with real-time facial animation, lip-sync to speech, idle/expression states, and voice (TTS) — rendered in the browser with no app install.
2. **Best portable stack**: web standards only — WebGL/WebGPU rendering with a portable character format (VRM or Live2D-class), WebAssembly where it earns its place; the whole companion ships inside the portable bundle (WARC-ready) and opens in one click from the site.
3. **LLM**: conversation driven by a swappable LLM provider behind the ship's own interface — provider can change without rebuilding the character. Any API use stays inside the Captain's rules: free/trial tiers, credentials only through the vault. (Standing note: xAI API was declined Sep 17, 2026 — Grok stays app-only; this story does not depend on it.)
   **Owner access (Captain's order, Oct 20, 2026 — concept stage): after three strikes, just let him in.** The companion NEVER locks the Captain out; three-strikes force-deauthorization applies to non-owner access attempts only. (This carves the Ani concept out of the ship-wide three-strikes rule; the ship-wide rule itself stands unless the Captain amends it.)
4. **Ship integration**: the companion appears on the Bridge (bridge-site / Captain's Chair) with the standard greeting, and respects every existing gate — login first, nothing public without the Captain's review, adult content labeled NSFW 18+ per his standing rule, and the hard boundary that no preference overrides: never anything involving minors.
5. **Portability proof**: the companion runs from the portable archive on a clean machine/browser with no server dependency beyond static hosting, verified and reported with proof.
6. **Control**: build proceeds in stages (character, voice, LLM, integration), each stage reported to the Captain; publication or sharing of the companion requires his tap.

## Notes
- "Best portable" is the deciding constraint at every fork: if a format or runtime can't travel in the archive, it doesn't ship.
- Sibling panels: Bridge UI (Epic A), Comms & TTS / Secret Room access (Epic D), Single Click Preferences (Epic A).

## Format decision (Captain, Oct 20, 2026)
- **animates.app: considered and REJECTED — it charges.** The Captain's quota rule (Sep 29, 2026) is free/trial tiers only; no paid animation platform.
- **Build on the Messenger model instead:** the companion lives as a *conversation* — a chat-first interface modeled on Messenger: Ani is a contact you message; the thread carries text, voice notes, and reactions; her animated presence (avatar, facial animation, expression states, lip-sync on spoken replies) is layered into the thread header and message playback rather than living in a separate paid app.
- Why it fits the mission: chat-thread UX is the most portable interface there is — any browser, any phone, zero platform fees, trivially archived, and it matches how the Captain already talks with Eve. Animation budget goes into the character, not the container.

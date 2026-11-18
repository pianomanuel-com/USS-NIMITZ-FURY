# USS-NIMITZ-FURY — Unified Ship Site Build

**Status:** Draft — not published. Awaiting the Captain's review and tap.
**Built:** October 10–11, 2026
**Design:** Minimal black and gold

## What it is

One website combining the ship's public-facing pieces: hero, about, photo gallery, and the 3D links mind map. Supersedes the earlier plan for separate app/site builds.

## Sections

1. **Hero** — USS-NIMITZ-FURY with the mission line: "My mission is to help others."
2. **About** — Joseph Robert Manuel, IV. Organist, pianist, composer, teacher. Lead SQA Overseer.
3. **Gallery** — The ship's log: 1,273 thumbnails, lazy-loaded grid. Photos are marked as awaiting the Captain's review before any public release.
4. **Links** — 3D mind map (draggable force graph): 15 public links under 21 domains. Internal bridge links excluded.
5. **Footer** — © 2026 Joseph Robert Manuel, IV. All rights reserved.

## Naming

Ship renamed from USS Surrender to USS-NIMITZ-FURY on October 10, 2026, per the Captain's order. "Surrender" now names the TTS room on Deck 13 (Floor 13).

## Technical notes

- Static HTML/CSS/JS — no backend, no build step.
- Gallery: `photos/thumbs/` (1,273 JPEG thumbnails, ~15 MB).
- Mind map: `links.html`, uses the public `3d-force-graph` library (unpkg CDN).
- Local draft only. Publication stays blocked until the backlog is complete and the Captain approves the exact build.

## Files

- `~/workspace/ship-site/index.html` — main page
- `~/workspace/ship-site/links.html` — 3D mind map
- `~/workspace/ship-site/photos/thumbs/` — gallery thumbnails

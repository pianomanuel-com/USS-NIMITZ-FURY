# Fly-in intro — build note (2026-10-21)

Built to the Captain's spec (Oct 21, 2026): *"Make it like the first two seconds. Eliminate any distractions — no music, score, and notes. Start outside in space and 'fly' closer to the ship. Place tiny names and clickable characters on the bridge. Fly user's POV into the top of the bridge and land in the captain's chair. From there the start page becomes static and a normal simple start page."*

## What was built

A self-contained intro layer added to `index.html` only (no other files changed; the static start page underneath is untouched):

- One overlay `<div id="flyin">` (fixed, full-screen, black) inserted as the first element in `<body>`, with its CSS appended to the existing `<style>` block and its JS appended to the existing `<script>` block.
- All art is inline SVG + CSS gradients in the site's black-and-gold (`--gold: #d4a843`). Zero external requests: no fonts, scripts, images, or URLs of any kind (verified by grep — the only `url(...)` is an internal SVG gradient fragment, `#fiScr`).
- **Silent by construction:** no audio or video elements exist in the file (verified by grep: 0). No autoplay sound of any kind. No text panels, no notes, no score readouts — flight and bridge only.

## Flight stages (JS class state machine on the overlay)

1. **Space (0 – ~3.9 s):** starfield (CSS radial-gradient stars) drifts/scales for motion; a gold line-art starship (inline SVG: saucer, engineering hull, nacelles) grows from a distant point toward the viewer and passes overhead, fading as the POV "enters" the ship (`fi-approach` keyframes).
2. **The bridge (~3.6 – 9.4 s):** bridge interior (inline SVG: gold-framed viewscreen onto space, side consoles with gold lights, captain's chair center) fades in and settles from a slight zoom. The five crew appear as tiny gold figures with name labels, staggered fade-in: **Helm** (front left), **Comms** (back left), **Captain** (beside the chair, slightly larger), **Science** (back right), **Ops** (front right).
3. **The chair (~9.4 – 12.5 s):** POV dives — the bridge scene scales ×3.2 with transform-origin on the captain's chair (`fi-dive` keyframes); crew fades out.
4. **Landing (~12.5 s):** the overlay dissolves (0.65 s opacity fade) into the existing static start page, unchanged, and focus moves to the first station. The overlay is then `display:none`.

## Crew click behavior

- Each crew figure is a real `<button class="fi-crew" data-flyto="…">` mapped to the site's existing stations: Helm→music, Comms→podcast, Captain→about, Science→photos, Ops→contact.
- Clickable (and tabbable) only during the bridge stage; clicking one ends the intro immediately (fast dissolve) and opens that station's existing panel via the page's own `openPanel()` — the flight lands you at your station.
- Implementation note: the crew buttons deliberately use `data-flyto`, not the stations' attribute, so the file keeps exactly 5 `data-station=` attributes as the CI validation requires (verified: count = 5).

## Skip & accessibility

- **Skip intro** button (gold pill, bottom-right) is visible and focused from the first frame; click, Enter/Space, or the Escape key ends the intro at any point.
- `prefers-reduced-motion`: CSS media query hides the overlay outright and the JS checks `matchMedia` and removes it before starting — reduced-motion visitors land directly on the static page.
- Crew buttons carry `aria-label`s ("Go to Helm — Music station", etc.) and start `tabindex="-1"` so they can't be tabbed to while invisible; they join the tab order when the bridge stage begins and leave it when the dive begins.
- Body scroll is locked (`fi-lock`) only while the intro runs.
- A `<noscript>` fallback hides the overlay when JS is off, so the page can never be trapped behind it.

## Performance

Transform/opacity animations only (compositor-friendly); no libraries, no canvas/WebGL, no network. Total added weight is inline markup in the existing file.

## Verification

- `python3 test-bridge-ui.py` → **34 passed, 0 failed out of 34** (exit 0). No test was changed or weakened.
- Forbidden-tech grep (three.js / WebGL, case-insensitive): 0 hits. `data-station=` literal count: 5 (CI assertion holds).
- Audio/video element grep: 0. External URL references in the new code: none.
- Extracted script passes `node --check`; overlay markup is tag-balanced (div 4/4, button 6/6, svg 7/7).

## Left out, deliberately

- No sound of any kind (per spec — "no music"), no narration, no captions or explanatory text panels ("no notes").
- No once-per-session suppression: the flight plays on each load, with the skip always present — matching the standing "55-second fly-in with skip" pattern, at the brisker "first two seconds" cinematic pace the Captain asked for here (~13 s total, skippable from frame one).

## Pre-existing working-tree note

`git diff` also shows an uncommitted edit to `test-bridge-ui.py` (the "USS Surrender" → "USS-NIMITZ-FURY" title-check rename, file mtime Oct 11). That change predates this build, was not made or altered by it, and the suite passes with it.

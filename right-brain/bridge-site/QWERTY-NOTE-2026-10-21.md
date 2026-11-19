# QWERTY keyboard for the password prompt — search result, 2026-10-21

Captain's order: "Make the prompt for a password QWERTY format."

## Result: no password prompt exists in the scoped trees — nothing built

Searched, in order: `~/workspace/bridge-site/`, `~/workspace/private-room/`,
`~/workspace/private-room-mac/` (and, for completeness, `~/workspace/bridge-site-preview/`).
Patterns searched: `type="password"`, `<input`, `<form`, `prompt(`, `localStorage`,
passcode/hatch/gate/unlock logic.

- **bridge-site** (index.html, message-in-a-bottle.html): zero `<input>` elements at all.
  "Password" appears only as prose in the Message in a Bottle (Protected mail) panel —
  the letters are password-protected as files, the password given separately; there is
  no on-page prompt, field, or check logic to attach a keyboard to. The Oct 20 menu
  rebuild note confirms no login/gate/password logic was ever on this page.
- **private-room / private-room-mac**: the only `<input>` in either tree is a
  "Read along" checkbox on read-and-listen.html. No forms, no prompt(), no auth check.
- **bridge-site-preview**: likewise no password field.

Per the task's stop rule, no new gate was invented and no file was modified
(site suite untouched, still 34/34 as last verified).

## Lead for re-scoping

Password prompts DO exist in the consolidation stage tree — 16 files with
`type="password"`, all listen/index pages across the staged copies:
`consolidation/stage/{TTS, css-surrender-backup, css-surrender-mirror, uss-surrender,
USS_STARSHIP-NIMITZ-FURY}/…` (e.g. `USS_STARSHIP-NIMITZ-FURY/listen.html`).
These are the staged imports merged into the keeper (pianomanuel/uss-nimitz-fury)
via PR #8 — the "client-side hatch passwords" the CI review flagged. If that TTS
gate is the prompt the Captain means, the QWERTY build should target the keeper's
live site tree (one canonical copy), not the stage snapshots.

## Re-scoped build — 2026-10-21

Per the Captain's re-scope, the keyboard was built into the canonical staged tree
`~/workspace/consolidation/stage/USS_STARSHIP-NIMITZ-FURY/` only. The duplicate
stage snapshots (TTS, css-surrender-backup, css-surrender-mirror, uss-surrender)
were NOT touched — they get the keyboard later, when the dedupe canon is set.

**Pages found with a password prompt in this tree (2):**
- `listen.html` — Phoenix Flare native-listen gate: `#secret` input, `#unlock`
  button, `tryUnlock()` on click + Enter keydown on the field.
- `dev/index.html` — Deck 13 lift gate: same `#secret` / `#unlock` / `tryUnlock()`
  pattern (check line `if(word === "goodboy")`).
- `book/listen.html` in this tree has NO password field (media players only) —
  nothing built there.

**Pages edited (2):** `listen.html`, `dev/index.html`. On each, the keyboard sits
inside the lock panel, directly under the existing Open bulkhead button, so it
appears exactly when the prompt appears (the listen page's lock panel stays hidden
until permissions complete; the dev panel follows its own lock toggling).

**Backups (kept beside each page):** `listen.html.bak-2026-10-21`,
`dev/index.html.bak-2026-10-21`.

**What was added (identical block on both pages, 73 added lines each):**
- Inline CSS (`.qkb…`): 5-row keyboard in the pages' own dark/cyan palette,
  48px-minimum tap targets, `:focus-visible` outlines, Shift active state.
  Specificity (`.qkb .qkb-key`) deliberately overrides the pages' generic
  `button` / `.lock button` rules.
- One `<div class="qkb" id="qkb" role="group" aria-label="On-screen keyboard">`.
- One inline script that builds the keys: number row 1–0, QWERTY, ASDF,
  Shift+ZXCV+Backspace (⌫), Clear / `.` / `?` / Unlock. Shift latches and maps
  digits to `! @ # $ % ^ & * ( )` and letters to capitals. Taps write into the
  existing `#secret` field and dispatch a bubbling `input` event per edit;
  the Unlock key dispatches the same `keydown` Enter the page's own handler
  listens for; `pointerdown` is prevent-defaulted on keys so tapping never
  steals focus from the field (focus is restored after each tap). Mouse, touch,
  and keyboard (Tab + Enter/Space on real `<button>`s, aria-labels, Shift as
  `aria-pressed`) all work. No external assets; no audio/video touched.

**Verification:**
- `diff` of each edited page against its `.bak-2026-10-21`: **pure additions —
  zero removed or changed lines** on both pages. The password field and the
  check (`=== 'goodboy'` / `=== "goodboy"`) are byte-identical to before; the
  password, the check, and what unlocks are unchanged.
- The two pages' keyboard script blocks are byte-identical to each other and
  pass `node --check`.
- Added lines grepped for external references (`http://`, `https://`, `url(`,
  `src=`): **none**.
- Functional stub test (Node, minimal DOM): rendered rows match the layout;
  tapping g-o-o-d-b-o-y yields field value `goodboy` with one `input` event
  per tap; Unlock dispatches `keydown:Enter` on the field (the exact event the
  pages' handlers call `tryUnlock()` from); Shift+g → `G`, Shift+2 → `@`,
  Backspace trims one char, Clear empties the field.
- Tree CI: the only workflow in this tree, `.github/workflows/pages-smoke.yml`,
  is a post-deploy smoke test of the live GitHub Pages site (title/link checks);
  it is not locally runnable and does not exercise these gate pages — nothing
  to run locally. The bridge-site suite (34/34) is unaffected; bridge-site was
  not modified.

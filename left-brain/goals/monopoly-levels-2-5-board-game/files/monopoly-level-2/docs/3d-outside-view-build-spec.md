> © 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
> Author and creator: Joseph Robert Manuel, IV. Timeline from project start (September 16, 2026) to present dictated by the author.

# 3D Outside View — Build Spec ("Truman Show" view)

**Status:** SPEC — build scheduled tomorrow (2026-09-19). Do not build the artifact today.
**Directive:** "3-d outside like Truman show" — an outside-looking-in 3D view of the whole constructed
Monopoly cosmology, the way the Truman Show reveals the entire artificial world from outside the dome.
**Decider:** Claude could not be reached (no integration available), so this spec finalizes and chooses
the design per the standing instruction to act within normal development parameters.

---

## 1. The three options considered

### Option A — The Dome (concentric worlds)
Four concentric transparent spheres: Level 2 innermost, Level 4 outermost. Ascension gates as glowing
bridges piercing each shell; the time track as a luminous ring encircling everything. The most literal
Truman Show image — a world under glass.
*Rejected:* 40 squares per level wrapped on spheres become unreadable clutter; square identity (the heart
of a Monopoly board) is lost; gate geometry on curved shells is fiddly to build well in one day.

### Option B — The Ascending Tower (CHOSEN)
Three square boards stacked vertically and semi-transparent — Level 2 at the base, Level 3 mid, Level 4
at the summit — aligned so square *n* sits directly above square *n*. Ascension gates become vertical
columns of light joining the gate squares. The 90-year time track wraps the tower as a spiral. The
Presence (L4-40) burns as a beacon at the top. The camera starts far outside the whole structure and
slowly reveals it: the Truman beat. A faint glass dome shell encloses the tower as the explicit nod to
the film.
*Chosen:* see rationale below.

### Option C — The Promenade (side-by-side boards)
Three full boards laid flat side by side on one plane, gates as arched bridges between neighbors, the
time track as a path winding through all three. Camera starts high and outside.
*Rejected:* maximum readability, but it surrenders the cosmology's central metaphor — *ascent*. Level 5
is literally about rising through gates to the Presence; laying everything flat turns the Fifth
Dimension back into a map. Least "constructed world," least Truman.

## 2. The choice: Option B — The Ascending Tower

**Rationale:**
1. **It is the cosmology, not a picture of it.** Level 5's entire idea is ascent: The Cloud → Legacy →
   Grace → the Presence. Vertical stacking makes every gate a literal column you rise through.
2. **The Truman shot survives.** The opening camera sits far outside the tower; the viewer sees the whole
   artificial world at once — three glowing boards, gate columns, the time spiral, one glass dome — then
   may dive inside. Outside-in is the default, not an afterthought.
3. **Squares stay readable.** Each board is a flat, classic-layout plane with its color groups intact.
   Nothing about the 3D treatment destroys the board-game legibility Robert designed.
4. **Turnkey in one day.** Boxes for squares, planes for boards, cylinders for gates, a helix curve for
   time. No custom shaders required for v1. Three.js handles all of it.
5. **The dome nod is explicit.** A faint transparent shell around the tower gives the Truman Show reference
   without paying Option A's readability price.

---

## 3. Data sources (exact)

Canonical sources — read these, nothing else:

| File | Contents used |
|---|---|
| `src/board.json` | Level 2 "The Cloud": `board[]` → `n` (1–40), `name`, `type`, `group`, `deck` |
| `src/board-level3.json` | Level 3 "Post Mortality": same fields; `house_rule` (forgiveness of bankruptcy) shown in the L3 legend |
| `src/board-level4.json` | Level 4 "The Spirit": same fields; `house_rule` (the Jubilee) shown in the L4 legend |
| `src/meta-fifth-dimension.json` | `gates[]` (`from`, `square`, `to`, `arrive`), `time` (90-year lifetime, Sabbath years every 7th, one shared track, one lap = one year), `win` (no losers, only arrivals; first to the Presence is firstfruits) |

**Do not invent a Level 1 design.** The first gate's departure (`Level 1 · Earth`, square `Boardwalk`)
is rendered only as a foundation plinth beneath the tower labeled "Level 1 · Earth (below)" — no squares,
no board, no invention.

Useful cross-check: the per-card databases at `databases/card-{NN}-{slug}.sqlite3` already join each
square across levels; they are a convenience mirror, not the source of truth.

**Key grounded facts the scene must honor:**
- Gate 1: L2 square 40 "The Cloud" → L3 square 1 "Legacy" (arrive).
- Gate 2: L3 square 40 "The Beyond" → L4 square 1 "Grace" (arrive).
- Gate 0 (foundation): L1 "Boardwalk" → L2 square 1 "Deploy" (arrive).
- Win square: L4-40 "The Presence" — the beacon.
- Corner squares: n=1 GO, n=11 jail, n=21 free parking, n=31 go-to-jail on every level (verified in data).

---

## 4. Tech approach

- **Single self-contained HTML file**, no build step, no framework beyond one CDN library.
- **Three.js via CDN, pinned version** (e.g. `three@0.160.0` module + `OrbitControls` from examples, loaded
  through an `importmap`). Requires internet at view time — acceptable; note it on the page if offline.
- **Data inlined at build time:** a tiny Python script (`tools/build_3d.py`, written tomorrow) reads the
  four JSONs and emits `monopoly-cosmology-3d.html` with the board data embedded as a JS constant. Result:
  double-click to open, works from `file://`, zero server needed.
- **Output path:** `~/workspace/Root/All my Files Robert/monopoly-level-2/monopoly-cosmology-3d.html`
- Rendering: WebGL, antialiasing on, soft shadows optional (keep perf safe: ~120 square meshes + instancing
  for time-track nodes; total draw calls trivial).

---

## 5. Scene layout (exact math)

**Board geometry (classic perimeter, verified against the data):**
- Each board is an 11×11 grid, square size 1 unit. Squares sit on the perimeter only.
- n=1 (GO) at corner (+5, +5). Order runs counterclockwise viewed from above:
  - n=1→11: bottom edge, x from +5 to −5, z=+5 (n=11 = jail corner, bottom-left)
  - n=11→21: left edge, z from +5 to −5, x=−5 (n=21 = free parking, top-left)
  - n=21→31: top edge, x from −5 to +5, z=−5 (n=31 = go-to-jail, top-right)
  - n=31→40→1: right edge, z from −5 to +5, x=+5 (n=40 adjacent to GO — the dark-blue corner)
- Square mesh: box 0.96 × 0.18 × 0.96 at y = level base + 0.09. Color by `group` using classic Monopoly
  palette (brown #8B5A2B, lightblue #AAE0FA, pink #D93A96, orange #F7922C, red #ED1B24, yellow #FEF200,
  green #1FB25A, darkblue #0
...[truncated 9087 chars]
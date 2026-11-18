# Website Consolidation — working build (staged, private)

Local, private, static. Built 2026-09-21 per the Captain's order to close and migrate
all web properties into one website; rebuilt into a working build 2026-10-01.
**Nothing is published, shared, or deployed.** No original property was closed,
deleted, or modified — the "close" step waits for the Captain's review and tap.

Backup of the pre-rebuild draft: `~/workspace/backups/website-consolidation-20261001/`

## Pages

| Page | Source | Status |
|---|---|---|
| `index.html` — The Bridge | `~/workspace/ts-spaces/the-bridge/index.html` (current) | Bridge-first homepage rebuilt 2026-10-01: USS Surrender, the Captain's Sound of Music pick, prime directive, all 7 stations + Starship Voyage finale, link to the live Bridge build |
| `dashboard.html` — Dashboard overview | Dashboard artifact (slug `dashboard`), read via artifact actions only | Structure mirrored; personal entries excluded. Jira, sprint, and release-documentation rows refreshed 2026-10-01; remaining rows are the Sep 21 snapshot |
| `ships-world.html` — Ship's World | `~/workspace/goals/ship-s-world-demo-for-10am-standup/GOAL.md` | Placeholder — no demo build exists on disk as of 2026-10-01 |
| `hotel/index.html` — The Hotel | `~/workspace/your_files/website/index.html` (+ `styles.css`) | Verbatim copy of the 3-D Mental Canvas prototype; CSP script hash verified intact. Added: robots noindex/nofollow meta + a "← The Bridge · site home" back-link (styled in `hotel/styles.css`) so the page is reachable within the one site |
| `monopoly.html` — Levels 2–5 | `~/workspace/goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/` (design docs + `src/*.json`) | 120 squares transcribed; transcription verified against the board JSON (incl. "Beta 1.02") |
| `repo-pages.html` — Repo site pages | ManuelOps repo `site/` | board.html + jira-open-3d.html **not on disk anywhere** (verified 2026-10-01) — pending a repo checkout |

Also: `robots.txt` (`User-agent: * / Disallow: /`) at the build root. Every page carries
`noindex,nofollow`. Link check 2026-10-01: all internal links resolve; the retired
pre-October ship name appears nowhere in the build.

## Design (Captain's standing directives)

- Dark theme always.
- Slanted 3-D menu, one style on every page (`styles.css`, `nav.slanted`).
- Starts with the bridge (`index.html`).
- `noindex,nofollow` on every page; `robots.txt` disallows all.

## Deliberate exclusions

- Dashboard agenda entries and reminder items (personal/health) are NOT copied —
  section names and project-level system/task labels only. Live panels stay in the
  private Dashboard artifact.
- The `dark-meridian` scheduled task is listed by name only; nothing age-restricted
  is reproduced. Nothing involving minors appears anywhere in this build.
- No contacts, no databases, no credentials anywhere in the build.
- Nothing public-facing invented in the Captain's name — every sentence comes from
  his own files; copyright lines kept verbatim.

## Pending (needs the Captain)

1. Review this build and tap to approve the "close" of the originals.
2. `board.html` and `jira-open-3d.html` need a ManuelOps repo checkout
   (`~/workspace/manuelops/` holds only a README; no `site/` locally).
3. Ship's World demo build, when it lands, takes `ships-world.html`'s place.

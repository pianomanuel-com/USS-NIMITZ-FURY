# USS-NIMITZ-FURY — File Naming Convention (master template)

One convention across git, Jira, and Confluence. Single home: this directory.
© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

## Hosting reality (answered Oct 13, 2026)

Google is **not** hosting dev or prod.
- **Prod** = GitHub Pages, serving the public alpha from `main` (keeper repo `pianomanuel/uss-nimitz-fury`).
- **Dev** = the `dev` branch + the Captain's Mac local hub (localhost:8444).
- Google hosts neither. The convention below assumes this.

## The decks (shared taxonomy — use everywhere)

| Deck | Covers |
|---|---|
| `bridge` | Command, site UI, navigation |
| `comms` | Earth-bound radio transmissions, communications offices (email, messages, briefings) |
| `sickbay` | Health, medical, patient matters (Bones's deck) |
| `engineering` | Builds, infrastructure, databases, automation |
| `science` | Level 2 — Unexplored Planets & People (Spock's 3D chess board) |
| `security` | SQA, lockdown, access control |

## Git (keeper repo `pianomanuel/uss-nimitz-fury`)

- `main` — production. Stable trunk only; the public alpha deploys from here.
- `dev` — development / integration. All work lands here first.
- Feature branches: `fury/<ISSUE-KEY>-<short-slug>` — e.g. `fury/PMC-362-bridge-telemetry`
- Release branches: `release/<version>` — e.g. `release/1.34`
- Hotfix branches: `hotfix/<ISSUE-KEY>-<short-slug>`
- Never push/merge `main` directly; feature branches + PRs only (standing rule).

## Files (all repos, all docs)

`<deck>-<system>-<topic>-YYYY-MM-DD.<ext>` — lowercase, hyphenated, dated.
- e.g. `bridge-telemetry-panel-2026-10-13.md`
- e.g. `comms-earthbound-transmission-log-2026-10-13.md`
- No spaces, no camelCase, no `final`, `v2`, `NEW` in filenames — the date is the version.

## Jira (PMC / UNF)

- Summary: `[<DECK>] <summary>` — e.g. `[BRIDGE] Calibrate telemetry panel`
- Labels: `deck-<deck>` plus `level-2` where the cosmology applies
- Components map 1:1 to decks.

## Confluence

- Page titles: `NIMITZ · <Deck> · <Topic>` — e.g. `NIMITZ · Comms · Earth-bound transmission log`
- One space, deck parent pages underneath. No duplicate page trees.

## Lore (the Captain's words — law for all copy)

- **Star Fleet Command** is the mirror of the site.
- **Comms** = Earth-bound radio transmissions + communications offices.
- **Level 2** (The Cloud) = **Unexplored Planets and People**, played on **Spock's 3D chess board**.
- Never use the word **"alien"** — always "unexplored planets and people."

## Contents of this template

- `templates/` — copy-paste templates for branches, files, Jira issues, Confluence pages
- `ORG-CHART.md` — the assigned crew org chart
- `LORE.md` — the full lore sheet

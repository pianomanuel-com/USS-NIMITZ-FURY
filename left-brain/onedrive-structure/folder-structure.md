# ManuelOps OneDrive Folder Structure

> **STAGED DESIGN ONLY.** OneDrive access from this environment is UNVERIFIED.
> Nothing below has been created in OneDrive. A signed-in OneDrive session
> (Robert's browser, or his Mac's OneDrive sync client) is required before any
> folder creation. This document + the companion PowerShell script are the
> complete, ready-to-run package.

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-29

## Design principles

1. One top-level root: `ManuelOps/` — everything ManuelOps lives under it; nothing
   scatters at the OneDrive root.
2. Mirrors the workspace layout Robert already knows (`~/workspace/`), so paths
   translate 1:1 and nothing needs re-learning.
3. Sensitive material goes up **encrypted only** (`.enc`, crates) or as
   databases with no real PHI. Plaintext contacts, keys, and passphrases never
   touch OneDrive.
4. Each folder carries a `README.md` noting what belongs there and what must
   never go there (written by the creation script).

## The tree

```
ManuelOps/
├── README.md                      — what this root is, who owns it
├── site-database/                 — site.db exports, demo builds, sqa/
│   └── sqa/                       — test suites, SQA passes, minions docs
├── release-docs/                  — daily release book chapters (Word/PDF)
├── backups/                       — triple-backup copies 2 & 3 (encrypted .enc only)
│   ├── crates/                    — split-key crates (Robert's halves live here too)
│   └── photo-mirrors/             — encrypted photo mirrors
├── art/
│   └── remarkable-art-set/        — the 12-PDF reMarkable art set (+ originals)
├── business/
│   ├── fda/                       — documentation-only FDA-style package
│   └── hr-legal/                  — DRAFT HR/legal docs (attorney review required)
├── security/
│   ├── office/                    — permissions model, PHI-secured DB, logs DB
│   └── recovery/                  — recovery protocol docs (NO key halves here)
├── game-data-exports/             — encrypted trunk-DB exports (never live DBs w/ PHI)
├── photos/                        — curated photo sets for iCloud-side archive
│   └── camera-uploads/            — from devices (his hands)
├── contacts-exports/             — END-TO-END ENCRYPTED contact backups only
└── inbox/                         — Robert's drop folder (imports he uploads)
```

## Mapping to local sources

| OneDrive folder | Local source | Notes |
|---|---|---|
| `site-database/` | `~/workspace/site-database/` | site.db, demo.html, starship-demo.html, sqa/ |
| `release-docs/` | `~/workspace/release-docs/` | daily book builds |
| `backups/crates/` | `~/workspace/backups/crate-*.tar.enc` | encrypted only |
| `backups/photo-mirrors/` | `~/workspace/backups/photos-mirror-*.tar.enc` | encrypted only |
| `art/remarkable-art-set/` | `~/workspace/remarkable-art/` | 6.2 MB, 38 files, 12 PDFs |
| `business/` | `~/workspace/business/` | fda/, hr-legal/ |
| `security/office/` | `~/workspace/security/office/` | DBs, scripts, docs |
| `photos/` | per `~/workspace/icloud-photos/upload-plan.md` | curated sets only |
| `contacts-exports/` | encrypted `.enc` contact backups | never plaintext |

## Creation options (in order of preference)

1. **Robert's Mac (recommended):** OneDrive sync client already mirrors
   `~/OneDrive` (or `~/Library/CloudStorage/OneDrive-*`). Run the companion
   script `New-ManuelOpsOneDriveTree.ps1` with `pwsh` (PowerShell 7, installable
   via Homebrew) pointed at the sync root — folders appear locally and sync up
   automatically. No browser login needed beyond the already-signed-in client.
2. **Browser (onedrive.live.com):** manual — create `ManuelOps`, then each
   subfolder, following the tree above. Tedious but needs no tooling.
3. **Microsoft Graph API:** scripted creation via `New-Item` against Graph —
   requires app registration + Robert's interactive consent. Overkill for now;
   revisit only if routine automation is wanted.

## Blockers

- OneDrive sign-in state from this environment is **unverified** — no session
  check was possible from here (no live-browser control in this context).
- **Do not create anything until** the parent agent confirms a working signed-in
  OneDrive session (browser) or Robert runs the script on his Mac.
- Estimated size of an initial seed upload (art set + docs, no photo mirrors):
  under 100 MB. Photo mirrors add ~9 MB encrypted.

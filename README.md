# USS-NIMITZ-FURY

Top-level home of the USS-NIMITZ-FURY ship. This repository is the source of truth.

## Three-way links

- Jira: [KAN-105](https://uss-nimitz-fury.atlassian.net/browse/KAN-105) — Create top repo USS-NIMITZ-FURY
- Jira: [KAN-106](https://uss-nimitz-fury.atlassian.net/browse/KAN-106) — Import other repos into top repo USS-NIMITZ-FURY
- Confluence parent: [Backlog 2026-11-16 Dev Lifecycle](https://uss-nimitz-fury.atlassian.net/wiki/spaces/USSDOCS/pages/6914049/Backlog+2026-11-16+Dev+Lifecycle)
- Confluence: [KAN-105 Top repo USS-NIMITZ-FURY](https://uss-nimitz-fury.atlassian.net/wiki/spaces/USSDOCS/pages/7372802/KAN-105+Top+repo+USS-NIMITZ-FURY)
- Existing docs repo (source, to be archived after verified import): [pianomanuel/uss-nimitz-fury-docs](https://github.com/pianomanuel/uss-nimitz-fury-docs)

## Imported repositories

Copies live under `repos/<name>/` on the `import/all-repos` branch (KAN-106). Source repositories are not deleted, renamed, or transferred. After a copy is imported, verified (file count or expected omissions), and this branch is pushed, the source may be archived (read-only) with a pointer back here.

| Source | Method | Verified | Notes |
| --- | --- | --- | --- |
| [uss-nimitz-fury-docs](https://github.com/pianomanuel/uss-nimitz-fury-docs) | git subtree | 1 = 1 files (head 9ee57d32) | history preserved |
| [uss-nimitz-fury-wiki](https://github.com/pianomanuel/uss-nimitz-fury-wiki) | git subtree | 1 = 1 files (head 668d17d2) | history preserved |
| [chosen-s6e1-dawning-study](https://github.com/pianomanuel/chosen-s6e1-dawning-study) | git subtree | 3 = 3 files (head a1c0427b) | history preserved; public GitHub Pages site |
| [star-ship](https://github.com/pianomanuel/star-ship) | git subtree | 120 = 120 files (head 5db402c2) | history preserved |
| [cautious-octo-invention-demo-repository](https://github.com/pianomanuel/cautious-octo-invention-demo-repository) | git subtree | 5 = 5 files (head 42fed493) | history preserved |
| [sand-arch-ocean-garden](https://github.com/pianomanuel/sand-arch-ocean-garden) | git subtree | 181 = 181 files (head c409b584) | history preserved |
| [social-two-way](https://github.com/pianomanuel/social-two-way) | git subtree | 6 = 6 files (head acc8795d) | history preserved |
| [pianomanuel.github.io](https://github.com/pianomanuel/pianomanuel.github.io) | plain copy | 12 of 13 files (head 72fa26ce) | history not copied; one TTS / Deck 13 related file omitted; public GitHub Pages site |

## Not imported

- `pianomanuel/USS-NIMITZ-FURY` — this repository (the source of truth).
- `pianomanuel/glowing-invention` — empty repository; nothing to import or verify.
- `pianomanuel-com/MainDB` — empty repository; nothing to import or verify.
- Private TTS / Deck 13 repository — skipped; not imported and not listed. No repo by that name was found under `pianomanuel` or `pianomanuel-com`.
- Named repos not found under `pianomanuel` or `pianomanuel-com`: uss-surrender, uss-nimitz-fury-site, revelation-study, uss-nimitz-fury-fleet, uss-nimitz-fury-work. (STARSHIP is imported as `star-ship`.)

## Rules

- No secrets in this repository. `.env` and credential files are left out of imports.
- Never overwrite or delete the last working version.
- Private TTS / Deck 13 content is not imported here.
- To unarchive a source repository later: GitHub → the repo → Settings → Danger Zone → Unarchive this repository, or `gh repo unarchive OWNER/REPO`.

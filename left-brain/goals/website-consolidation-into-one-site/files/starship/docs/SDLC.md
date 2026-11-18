# SDLC — dev → SQA → main

Every change to the starship sails the same pipeline. No exceptions,
no shortcuts.

## The pipeline

1. **Stage** — work happens locally under `files/starship/`. Nothing is
   edited in place on `main`.
2. **SQA** — every change is swept before it stands:
   - JavaScript syntax check (`node --check` on the extracted script).
   - Every menu item resolves to a live station; every link resolves
     to an existing target.
   - Trek-term scrub: no USS, Bones, Worf, Klingon, NCC, or
     "prime directive" anywhere in the copy.
   - No external links, no external requests.
3. **Commit on `dev`** — SQA-clean work commits to the `dev` branch.
4. **Merge to `main`** — `dev` merges into `main` only after the
   Captain's review. `main` is the production line.

## Standing rules

- Nothing publishes without the Captain's explicit approval.
- `PUBLIC_DNS` stays off until the Captain authorizes publication.
- Staged builds carry `noindex,nofollow`.
- Backup prior to major changes; every change stays reversible.

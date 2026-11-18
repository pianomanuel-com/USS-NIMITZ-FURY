# Dev/Prod Posting Plan — DRAFT for Robert's morning review

Staging only. Nothing is posted, pushed, or published. "Post new builds to dev and prod" is currently **undefined** — this doc maps what is known and lists the questions Robert must answer before anything moves.

## Current real state (verified)

- The site runs **locally only**: `https://pianomanuel.com:8444/site/` on this VM. Nothing is public.
- `pianomanuel.com` domain is **expired** (Robert confirmed Sep 30, 2026). Direction on record: "local is fine and migrate to online free" — GitHub Pages is the likely free destination, but migration has not started.
- GitHub repo `pianomanuel/ManuelOps` exists; the site lives in `site/` on main (index.html landing, board.html, jira-open-3d.html). GitHub connector shows `not_connected` (needs Robert's re-authorization); the browser session is signed in.
- "Build" currently means: `~/workspace/ship-build/index.html` (+ static assets), the private-room pages, and the normalized datapoints package. There is no formal build pipeline, no dev branch convention, no prod deploy target configured.

## What "post new builds to dev and prod" could mean (options, not decisions)

- **A. GitHub flow**: push `site/` changes to a `dev` branch (dev) and `main` (prod), with GitHub Pages serving prod when the domain/DNS question is resolved.
- **B. Local only**: keep two local copies — `site-dev/` and `site/` — both on the VM; "prod" stays local until he commands a public release.
- **C. Free-host flow**: GitHub Pages (prod) + a preview deployment (dev), after the domain and visibility decisions are made.

## Numbered questions for Robert (morning)

1. Which builds count as "new builds" — the ship-build site, the private-room pages, the demo video package, all of the above?
2. What is the **dev** target: a `dev` branch in pianomanuel/ManuelOps, a local `site-dev/` folder, or a preview URL somewhere?
3. What is the **prod** target: GitHub Pages, the expired pianomanuel.com (needs renewal), or keep prod local-only for now?
4. Same repo (`pianomanuel/ManuelOps`) or the new repository you mentioned at midnight (name TBD)?
5. Public or private visibility for each target? (Standing rule: contacts, databases, PHI, autobiography, credentials, private TTS, and Monopoly cosmology never go to GitHub.)
6. Who approves each post — your tap every time, or may routine dev posts go unattended with you reviewing prod only?
7. Should the sanitized QA report / test evidence ride along with the build posts, or stay separate?

## Guardrails (standing, non-negotiable)

- No public release without Robert's explicit command.
- Nothing sensitive leaves the VM (see Q5 list).
- Dev/prod posts are content pushes only — never credential, secret, or database pushes.

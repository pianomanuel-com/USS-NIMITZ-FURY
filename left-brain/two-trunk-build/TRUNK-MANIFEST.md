# Two-Trunk Build Manifest
# One top level: pianomanuel/uss-nimitz-fury (keeper, private)
# Date: 2026-11-03

## Structure
```
uss-nimitz-fury/
├── left-brain/          # LOGIC
│   ├── databases/       # Starship-Poenix-Ascent (ManuelOps primary DB)
│   ├── tracking/        # uss-nimitz-fury-work (KAN issues, USSDOCS)
│   ├── sql/             # SQL (archived SQL_Server_1)
│   └── scripts/         # pianomanuel (scripts)
│
└── right-brain/         # CREATIVITY = SPACESHIP HULL (NSFW 18+)
    ├── ship-site/       # uss-nimitz-fury-site (public bridge site)
    ├── ship-legacy/     # uss-surrender + USS-STARSHIP-NIMITZ-FURY + USS_STARSHIP-NIMITZ-FURY (dedupe)
    ├── phoenix-flare/   # phoenix-flare-private (TTS scenes)
    ├── tts/             # TTS (Floor 13, archived)
    ├── revelation/      # revelation-study
    ├── ani/             # ani (live anime companion)
    ├── agent/           # starship-agent
    └── colors/          # design system (black-and-gold)
```

## Access Rules
- right-brain/ = NSFW 18+, behind prod lock screen, age verification required
- Public-facing login: Apple or Google only

## Archived (not imported, stay as-is unless he says delete)
- TTS, css-surrender-backup, css-surrender-mirror, SQL

## Test/Unknown
- marble-zephyr-tiger-atlas: "Export from Grok" (Nov 1) — test site, confirmed. Recommend delete.
- uss-nimitz-fury-fleet: "Monorepo fleet import" (Oct 30) — earlier consolidation attempt, superseded by this plan.

## GitHub Push Status
- Connector push-files route BROKEN (crashes service) — cannot push from here
- Ready for: Robert pushes via GitHub app/web, or Eve retries when route is fixed

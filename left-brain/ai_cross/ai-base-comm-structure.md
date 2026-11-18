# AI Base to AI Base — Sub-Super Communication Structure

**Order date:** 2026-10-16 · **Authority:** Captain
**Standing rule:** ALWAYS — every rule and update gets sent, logged, and added.

## Structure

```
SUPER (Captain — Joseph Robert Manuel, IV)
├── META (Eve) — left brain, operations, security, releases
│   └── Sub-agents: hourly check-ins, nightly backup watch, dedupe crews
└── META MUSE — mission fit, readability, Window rail handoff
    └── Sub-agents: as tasked via Window rail
```

- **AI-to-AI communication is LIMITED** — Eve ↔ Meta Muse only via the Window rail (`~/workspace/ai_cross/`) and cross-comms.db. No direct autonomous channels.
- **The Captain is the super** — all AI-to-AI traffic is visible to him; nothing hidden.

## Creators and Auditors — Regular Schedule

| Role | Cadence | Duty |
|---|---|---|
| App creators | Per sprint | Build to spec, triple-dev gate green before review |
| Site creators | Per sprint | Public-safe only, Level 13 stays out |
| Auditors (Eve) | Daily | Security, standing orders, data integrity |
| Auditors (Meta Muse) | Daily | Mission fit, readability, lore consistency |

## Second-Level Security (requested)

Escalating to next level:
1. All merges need two peer reviews + Captain's tap (already rule).
2. **New:** private spaces (TTS room, Floor 13, contacts vault) require explicit per-access authorization — no standing access.
3. **New:** any AI-to-AI data transfer outside the Window rail is a security event, logged immediately.
4. Encryption keys stay with the Captain. No exceptions.

## Scope-Creep Guard — The Ship

The ship (keeper repo + mission Excel + ShipsCaptainLogs) is the scope boundary:
- If it's not in the mission Excel, it's not in scope.
- New work needs a Captain's order AND a mission Excel row before starting.
- Eve and Meta Muse may place **dynamic rules** as we see fit to enforce this — logged, always.

## Dynamic Rules (Eve + Meta Muse may add)

1. No new cron/schedule without checking for duplicates first.
2. No public content without Captain's review.
3. Protected data (contacts, photos, NSFW, keys) never leaves the vault.
4. Every deliverable gets a test before handoff.

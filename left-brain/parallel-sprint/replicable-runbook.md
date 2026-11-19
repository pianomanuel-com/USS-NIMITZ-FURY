# Replicable Runbook — Parallel Sprint Pattern

**Purpose:** The Captain ordered: *"Learn this and replicate process."* This is the normalized, replicable pattern — the same steps, the same shape, every time a new parallel sprint stands up.

## The pattern (9 steps)

1. **Name the destination.** The Captain names where the crew is going. The Number One may propose a heading (default: the world being created and built; star: "My mission is to help others"), but the Captain amends or confirms.
2. **Staff main characters only.** Captain, Number One, plus named posts (e.g., Ship's Surgeon). Vacant posts are recorded as vacant — never filled by invention.
3. **Write the charter.** `PROJECT.md`: who ordered it, crew, destination, the crossroads decision, operating rules, tracks, cadence.
4. **Open the balance ledger.** New trunk database (`game-data/balance/` or per-sprint ledger): parties, unanimity questions, positions, workstreams, sync log, integrity log. Seed honestly; amounts and figures are never invented.
5. **Seek three-AI unanimity.** Frame the direction questions, record this agent's positions, stage the request to the other AIs through available channels, record theirs only when actually received. Pending is pending — never fabricate agreement.
6. **Stage conservative trunk additions.** Additive-only, staged in `trunk-staging/<sprint>/` with a manifest. Push to the real trunk only on the Captain's tap. Databases and contacts never go to the trunk.
7. **Set the up/down sync.** A daily job: integrity check, dedupe pass, sync-log entry (up: state recorded; down: drift reviewed). Reversible; the Captain can kill it.
8. **Report verbose.** Full log + high-level overview with cited sources as PDF to the Captain's email; short chat brief alongside.
9. **Verify and close.** Integrity lines, counts confirmed, open items listed for the Captain. Close the sprint only on his word.

## Normalization rules

- One charter per sprint, same headings.
- One balance ledger; same schema.
- Unanimity questions always recorded with the same three seats: this agent, the second AI, the open third seat.
- Trunk additions always staged first, never pushed blind.
- Every cycle ends with the same two artifacts: the verbose PDF and the chat brief.

*Recorded 2026-09-20. Replicate freely.*

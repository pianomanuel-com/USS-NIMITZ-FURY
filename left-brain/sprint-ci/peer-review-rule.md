# Peer Review Rule — STAR-FLEET-COMMAND

**Effective:** 2026-10-16 · **Authority:** Captain's order
**Applies to:** every merge to the ship (keeper repo), the bridge site, and all sprint work.

## The Rule

No code, content, or config merges without **two independent peer reviews**:

1. **Meta (Eve)** — reviews for correctness, security, and standing orders compliance.
2. **Meta Muse** — reviews for completeness, readability, and mission fit.

Both must mark **APPROVE**. One rejection blocks the merge until resolved.

## What reviewers check

| Check | Meta (Eve) | Meta Muse |
|---|---|---|
| Correctness | Does it do what it claims? Tests green? | Is it complete? Anything missing? |
| Security | No secrets, no PII leaks, gates intact? | Permissions respected? |
| Standing orders | Captain's tap where required? Protected data untouched? | Lore consistent? Naming right? |
| Readability | — | Clear, minimal, black-and-gold where visual? |

## Process

1. Author opens a PR with the triple-dev gate green (3 branches, all CI passing).
2. Author requests review from both peers.
3. Each peer reviews independently — no rubber-stamping the other's review.
4. Both APPROVE → Captain gives final tap → merge.
5. Any REJECT → author addresses, re-requests. No merge on a rejection.

## Exceptions

- **P0 red alert:** Captain may waive one peer review verbally, but the waived review must be completed within 24 hours post-merge.
- **Captain's own commits:** still need both peer reviews. No exceptions.

## Enforcement

- GitHub branch protection: require 2 approving reviews, dismiss stale reviews on push.
- The triple-dev CI gate stays as the pre-condition — peer review is the second gate.
- Violations logged in ShipsCaptainLogs.backup.

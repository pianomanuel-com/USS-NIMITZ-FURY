# Security re-verification — 2026-09-20 (evening follow-up)

## Results
- SQLite integrity: 27/27 databases PASS, 0 FAIL.
- Credential-value grep (workspace + memory, excluding .git/node_modules/db files): no live credential values found. Only hits were `<redacted>` examples inside bun-types documentation.
- Process scan (earlier): no obvious miners, RATs, reverse shells, or cryptominers.
- Port scan (earlier): no externally listening ports reported.

## Finding: local social-two-way still contains DB history
- `~/workspace/social-two-way` git log shows:
  - `86e39f3` Master social database (2026-09-18)
  - `e9567a4` Test suite (2026-09-18)
- Tracked files include `social_master.sqlite3`.
- `git log --all -- social_master.sqlite3` returns 2 commits (86e39f3, e9567a4).
- This contradicts the earlier recorded purge (which claimed zero commits). The purge did not hold or was reverted.
- Remote `pianomanuel/social-two-way` remains clean (recreated, commit acc8795, 6 files, no databases, private, Pages off). Local history is separate from the clean remote — never force-push or alter the clean remote without explicit authorization.
- Risk: local only. If the local checkout is ever pushed, the database would return to the remote. Mitigation: re-purge local history or re-clone from the clean remote; keep the encrypted backup `~/workspace/backups/social-two-way-local-pre-purge-2026-09-20.tar` local-only, still needs encryption + plaintext removal.

## Open items (unchanged)
- Anthropic/Claude key pasted Sep 17: treat as exposed until rotated. Not found on disk.
- GitHub OAuth app `sixth_AI` (SixHq, authorized Sep 19 6:15 PM EDT, email scope, never used): awaiting Robert's recognition verdict.
- Mac items awaiting recognition: Grok Bot.app (com.anysphere.sand), Animates.app (inc.animation.AniClaw), com.pianomanel.omr-batch.plist, com.pianomanel.sheet-overnight.plist.
- Unencrypted local backup still needs encryption + secure plaintext removal.

## Verdict
No new CRITICAL remote exposure. Local DB-in-history finding is HIGH for hygiene, not a remote breach. Private alpha v2.0 must still wait for Robert's call on the open items above.

# Mirror Three — real mirroring system (built 2026-10-28)

Three legs, three copies, no single point of failure. Built at Robert's
order "Stop all background automation, build a real mirroring system three"
+ "Use one drive" + "Google Docs" + "Gmail".

## Legs
1. **OneDrive** — big primary mirror. Encrypted archive + manifest.
   Route: Mac OneDrive folder (Mac online) or signed-in browser session.
   No OneDrive connector exists on this VM, so this leg is staged, never
   claimed as uploaded until that step runs.
2. **Google Docs** — documents/small files only. Text docs staged for
   import via the connected Google Docs connector, one doc per file,
   on Robert's tap.
3. **Gmail** — manifest + small docs emailed to pianomanuel@gmail.com,
   third copy. Staged as a draft email; sending only on Robert's tap.

## Rules
Backup first, dated names, never overwrite. Encryption before transit
(mirror-light.sh / build_full_mirrors.sh, AES-256, passphrase from
Robert's fingers only — never stored). Quota-aware gate: a real test
write, not df. Verify: every staged copy re-hashed; a leg counts only
with hash PASS. Background automation is STOPPED (all Eve schedules
paused 2026-10-28; system jobs only) — Mirror Three runs only on
Robert's word, never on a cron, until he says otherwise.

## Script + proof run
Script: `~/workspace/mirror-three/mirror-three.sh`
Proof run 2026-10-28T19:21Z, on the real Look Back + Story Alignment Map:
staging `mirror-three/staging/mirror-three-2026-10-28T192100Z/`,
verify 6/6 PASS (each file in all three legs, hash-matched).

## Still to do (Robert's tap / hands)
- OneDrive upload step (Mac online, or browser session).
- Google Docs import of the staged docs.
- Gmail send of the staged draft.
- A full-workspace run: needs quota relief first (Oct 27–28 failures)
  and his passphrase for the encrypted archive — do not run the full
  mirror until both are in place.

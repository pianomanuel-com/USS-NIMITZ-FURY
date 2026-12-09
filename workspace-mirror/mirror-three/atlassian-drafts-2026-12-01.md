# Atlassian drafts — Mirror Three, Dec 1, 2026 run

Prepared Dec 1, 2026 for browser creation. Do NOT create from here — no
browser access in this task. One new Confluence page per piece of work, never
overwrite an existing page. Target project for tickets: SHIP (the new "Ship
Workspace" project, being created Dec 1 evening — existence unverified at
draft time; if SHIP does not exist when creating, use USS). Link to USS-1808
(the Red Alert P1 backup blocker) rather than duplicating it.

## Jira ticket draft 1 — the Dec 1 run + recovery test

- Project: SHIP (fallback USS)
- Type: Task
- Summary: Mirror Three — Dec 1, 2026 run: three legs built + recovery tested
- Description:
  Dec 1, 2026, 9:36 PM EST — Mirror Three run mirror-three-2026-12-02T023656Z,
  system data only, 7 files, 1,687,740 bytes (~1.61 MiB). Quota probe: a 64 MB
  test write succeeded before the run (df free-space output is not trusted on
  this VM). Build verify 19/19 PASS. The stories JSON (1,423,558 bytes) was
  added to legs 2 and 3 as well (script stages only .md/.txt there by design),
  hash-verified, so every leg can fully restore the set.
  Recovery test: each leg restored into scratch and checked two ways (sha256
  vs manifest + byte-for-byte cmp vs originals) — Leg 1 OneDrive 7/7 PASS,
  Leg 2 Google Docs/Drive 7/7 PASS, Leg 3 Gmail 7/7 PASS. Manifest copies in
  legs 1 and 3 verified identical.
  Staging: ~/workspace/mirror-three/staging/mirror-three-2026-12-02T023656Z/
  Recovery scratch: ~/workspace/mirror-three/recovery-test-2026-12-02T023656Z/
  Advisory: ~/workspace/mirror-three/advisory-2026-12-01.md
  Connectors verified this run: Google Drive connected (Leg 2; Drive search
  for site-stories returned zero files — no duplicates); Gmail connected
  (Leg 3; INBOX 2,615 messages, 626 unread); GitHub verified the stories JSON
  on main (PR #13, merge commit 6357fa6e); Outlook Mail connected and
  readable (not a leg); Dropbox connected and authenticated (not a leg);
  OneDrive has no connector on the VM (Leg 1 staged only).
  Related: USS-1808 (full backup blocked on disk space). Full backup remains
  BLOCKED since Nov 18. Nothing was uploaded, imported, or sent in this run.

## Jira ticket draft 2 — deliver the three legs (awaiting tap)

- Project: SHIP (fallback USS)
- Type: Task
- Summary: Mirror Three — deliver the Dec 1 legs (OneDrive upload / Docs import / Gmail send)
- Description:
  The Dec 1 Mirror Three legs are built, verified, and recovery-tested (see
  linked ticket draft 1), but none has left the VM. Each leg needs Robert's
  tap:
  1. Leg 1 OneDrive — upload the staged leg1-onedrive/ contents via the Mac
     OneDrive folder or a signed-in browser session (no OneDrive connector on
     the VM).
  2. Leg 2 Google Docs/Drive — import the staged docs per IMPORT-LIST.txt
     (one doc per file, same title; the .json uploads to Drive as a file).
  3. Leg 3 Gmail — send the staged draft (DRAFT-EMAIL.txt) to
     pianomanuel@gmail.com with the manifest + docs attached.
  Also outstanding, same ticket: nightly mirror cron re-enable (DISABLED since
  Nov 22 — do not re-enable without his word) and the mirror keep rule
  (NOT armed — needs his folder + keep-count confirmation). Full-workspace
  mirror still needs quota relief + his passphrase.

## Confluence page draft 1 — run + recovery report

- Space: USSNIMITZF
- Title: Mirror Three — Dec 1, 2026 run and recovery test
- Body (paste-ready markdown):
  # Mirror Three — Dec 1, 2026 run and recovery test
  Run `mirror-three-2026-12-02T023656Z` (Dec 1, 2026, 9:36 PM EST). System
  data only: 7 files, 1,687,740 bytes.
  - stories-board/site-stories-2026-12-01.json (1,423,558 bytes)
  - stories-board/site-stories-2026-12-01.manifest.md (1,921)
  - ship-inventory/rooms-index-2026-11-27.md (3,940)
  - your_files/backlog-swim-lanes-2026-11-27.md (136,684)
  - combined/combined-2026-11-26-v3.report.md (110,326)
  - tts/stories/new-stories-2026-11-29.md (5,709)
  - tts/stories/new-stories-batch2-2026-11-29.md (5,602)
  Build verify: 19/19 PASS. Recovery test (restore each leg to scratch,
  sha256 + byte compare vs originals): Leg 1 OneDrive 7/7 PASS, Leg 2 Google
  Docs/Drive 7/7 PASS, Leg 3 Gmail 7/7 PASS. Full sha256 hashes are in the run
  manifest at
  `~/workspace/mirror-three/staging/mirror-three-2026-12-02T023656Z/manifest.txt`.
  Staging is local only — nothing was uploaded, imported, or sent. Delivery
  of the three legs awaits Robert's tap.

## Confluence page draft 2 — advisory

- Space: USSNIMITZF
- Title: Mirror Three — Advisory (Dec 1, 2026)
- Body: the full text of `~/workspace/mirror-three/advisory-2026-12-01.md`
  (disk blocker and what frees it, taps needed, free-tier compliance, keep
  rule not armed, connector map, limits). Paste the file contents as the page
  body.

# Final Comprehensive Security Check — 2026-09-20
Run: Sun 2026-09-20 20:03–20:06 UTC (4:03–4:06 PM EDT). Real commands, real output. Nothing simulated.

**VERDICT: 1 CRITICAL finding → Phase 2 (MAJOR RELEASE ALPHA v2.0) is BLOCKED until remediated with Robert's tap.**

## CRITICAL

### CRIT-1 — A database file is committed to a GitHub repo (trunk-push boundary violated)
- Evidence: `git -C ~/workspace/social-two-way ls-files` shows `social_master.sqlite3` TRACKED. `git log --oneline -- social_master.sqlite3` → `86e39f3 Master social database: 8 tables, 3,504 social-graph rows, integrity ok (2026-09-18)`. Remote: `origin https://github.com/pianomanuel/social-two-way.git` (fetch+push). First pushed 2026-09-18 via web upload.
- Tables (schema-only read): accounts(5), platforms(5), profiles(4), posts(58), social_graph(3504), follow_targets(3504), capabilities(20), sync_runs(32). Row counts are metadata only; no row contents read.
- Violates standing rule (stated 2026-09-19): **contacts and databases never go to GitHub**. The file holds 3,504 social-graph/follow-target rows — relationship data of real people.
- Mitigating: repo is private per the Sep 18 record; committed Sep 18, BEFORE the boundary was stated Sep 19. Local copy also currently has uncommitted modifications (` M social_master.sqlite3`) and untracked `facebook-friends-2026-09-18.json`, `instagram-followers/following-2026-09-18.json`, `messenger-spam-scan-2026-09-18.md`, `db-per-platform/` — not yet pushed.
- Required action (his tap; do NOT do unattended): choose one — (a) `git filter-repo`/`filter-branch` history rewrite to purge the DB from all commits + force-push, or (b) delete the GitHub repo and recreate without the DB, or (c) convert to a local-only DB kept outside any git checkout with `.gitignore` protection. All options touch GitHub history/remotes — needs Robert's explicit approval.
- Also note: tracked file `results-2026-09-18.md` modified locally; harmless.

## HIGH

### HIGH-1 — Anthropic/Claude API key known-exposed, rotation unrecorded
- Evidence: memory record — key pasted into chat 2026-09-17, used once against the Anthropic models endpoint (HTTP 200). Disk scan (see LOW-2) did NOT find the key anywhere on disk (good). Rotation is not recorded anywhere.
- Required action: Robert must rotate the key in the Anthropic console. Treat it as compromised until then.

## MEDIUM

### MED-1 — GitHub OAuth app `sixth_AI` still authorized (DEFERRED to parent — requires live browser/GitHub check)
- Known state from Sep 19: owned by SixHq, authorized Sep 19 6:15 PM EDT, never used, email-read scope only. Awaiting Robert's recognition verdict (remove or keep). I cannot check from here.

### MED-2 — Branch protection on `main` being enabled today (DEFERRED to parent)
- Robert answered "Yes — protect main from unreviewed pushes" at 16:03 EDT today. Parent is acting on it. Verify it landed; re-run repo hygiene after.

### MED-3 — Mac-side unrecognized items still awaiting Robert's recognition (carried forward from today's read-only scan)
- `/Applications/Grok Bot.app` carrying Cursor's bundle id `com.anysphere.sand`
- Unknown `/Applications/Animates.app` (bundle id `inc.animation.AniClaw`)
- Two unreadable LaunchAgent plists: `com.pianomanel.omr-batch.plist`, `com.pianomanel.sheet-overnight.plist`
- No miners, RATs, or clear intruders found today. His own MainDB/pianomanel automation and 2:15 AM job confirmed present. No remediation taken.

## LOW / INFO (verified OK)

### OK-1 — sqlite integrity: 26/26 PASS
- Command: `for each db in $(find ~/workspace/game-data -name '*.sqlite*' -o -name '*.db'); do sqlite3 "$db" "PRAGMA integrity_check;"; done`
- Result: 26 checked, 0 failures. (photos/photos.sqlite3, staging/staging.sqlite3, phi/phi.sqlite3, and 23 others — all `ok`.)

### OK-2 — No exposed credential VALUES on disk
- Command: recursive grep over `~/workspace` and `~/memory` (excluding `.git`, `node_modules`, `*.sqlite*`) for `sk-ant-…`, `xai-…`, `sk-proj-…`, `gh[pousr]_…`, `glpat-…`, `AIza…`, `AKIA…`, quoted-password assignments, `xox[bap]-…`.
- Result: 0 real credential values. All hits verified as false positives: (a) 12 feed-research markdown lines where `xai-…` is part of article URL slugs (e.g. `xai-grok-bot-galaxy…`), (b) 6 bun-types documentation lines in `ts-spaces/*/​.bun-cache/…` that literally contain `"<redacted>"` placeholders (verified raw via `awk` line reads — no secret bytes present). The Sep 17 Anthropic/Meta keys do NOT exist on disk.

### OK-3 — Today's encrypted backups present and hash-verified (decrypt re-verification BLOCKED without passphrase — honestly reported)
- `~/workspace/backups/contacts-calendars-backup-2026-09-20T195601Z.tar.enc` — 2,734,112 bytes; computed SHA-256 `d805099086512599a3a6353027643da79a5f9e40cdad424121ebac8c04a41091` == README-recorded hash. Cipher AES-256-CBC, PBKDF2-HMAC-SHA256, 600,000 iterations.
- `~/workspace/backups/private-app-migration-2026-09-20T195355Z.tar.enc` — 20,512 bytes; computed SHA-256 `958d3669869a5c10a2315c39d27afe95d2c798c684a0b0811030bda08d889539` == README-recorded hash. Same cipher.
- Both were round-trip-decrypt verified PASS at creation (passphrases already delivered to Robert once, shredded locally). Re-running decryption now would require asking Robert for the passphrases — not done. Mark: decrypt re-verify = BLOCKED awaiting his key. File presence + hash match = PASS.

### OK-4 — Repo hygiene otherwise clean
- Only git checkout under `~/workspace` is `social-two-way` (besides its own finding above). No local ManuelOps checkout exists. No `.enc` backups, contact exports, or other DBs inside any git-tracked directory. `.git` excluded: 1 checkout found.

### OK-5 — VM process/port/cron audit
- Uptime 25 min (VM restarted 19:38 UTC / 3:38 PM EDT today — matches sandbox recycle, not an incident).
- Processes: `hatch daemon`, `hatch-execd`, one active browser-task audit harness for the `mind-box` artifact (Playwright Chromium + probe-ui serve), plus its Chromium renderers. No miners, no RATs, no unknown daemons.
- Listening ports: `127.0.0.1:36813` (browser-task proxy) and `[::1]:44133` — loopback ONLY, no external listeners.
- `crontab` not installed (no OS cron); scheduled work lives in the runtime scheduler: `cron.list` returned 40 jobs, all known and authorized — lira daily/hourly builds, daily-ai-sync-update, daily-release-book, daily-trunk-build, jira-standup-briefing (MWF), conversation-import-watch, weekly-bug-kill-triage, weekly-holistic-performance-pass, jira-retro-briefing, manuelops-build-check, compose-reminder-monday, plus system jobs (deterministic-doctor, 24× feed-pulse, heartbeat@30m, profile-image@168h). Nothing foreign, nothing new since last review.

## Phase 2 gate
- Gate: "only if zero CRITICAL findings." Result: **1 CRITICAL (CRIT-1) → Phase 2 NOT STARTED.**
- Lira README/VERSION/build.sh were not touched; no major bump performed; no alpha bundle assembled or encrypted; no passphrase generated.
- Recommended next: present CRIT-1 remediation options to Robert for his tap; after remediation is confirmed (re-verify with `git log --all -- social_master.sqlite3` empty + GitHub repo clean), Phase 2 can be re-dispatched.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

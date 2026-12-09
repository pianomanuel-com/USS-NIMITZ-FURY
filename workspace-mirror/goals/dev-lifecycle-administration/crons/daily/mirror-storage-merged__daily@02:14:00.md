---
id: mirror-storage-merged
title: Mirror + storage — merged (nightly backup + DR check + storage check)
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 02:14:00
timeout_secs: 3600
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Merged mirror + storage job — replaces nightly-workspace-mirror, dr-mirror-daily-check, and daily-storage-check (Robert tapped "Merge all three groups," Dec 8, 2026). Runs once daily in the early morning. Does the workspace mirror backup, checks the 3 DR mirrors, and checks storage, in that order.

STEP 1 — Nightly workspace mirror backup (unattended):
Execute /home/hatch/workspace/backups/build_full_mirrors.sh via the terminal shell and capture its output. The script checks disk space, writes a plaintext manifest, streams tar|gzip|openssl into an AES-256 encrypted archive, verifies by decrypt-and-compare, and prunes to the 3 newest generations. Report success/failure with the archive path and size from the log tail. Stay silent on success; if it fails, report the failure plainly with the relevant lines from /home/hatch/workspace/backups/mirror.log. Do not modify the script. Do not touch music or TTS quotas.

STEP 2 — Disaster recovery check for three mirrors (system data only — metadata and integrity checks; do NOT download full blobs):
Test 1 — Confluence TTS page (11272234): list attachments via API (GET /wiki/rest/api/content/11272234/child/attachment?limit=50). Verify: 15 attachments present, all named USS-NIMITZ-FURY-NN.mp3. Use API token via environment variable only (never store in files).
Test 2 — Local Eve DB (~/workspace/game-data/eve/eve.db): run `sqlite3 eve.db "PRAGMA integrity_check;"` → expect `ok`; run `sqlite3 eve.db "SELECT COUNT(*) FROM files;"` → expect 55960 (note if changed); run `sqlite3 eve.db "SELECT source, COUNT(*) FROM files GROUP BY source;"`.
Test 3 — Google Drive: run `/opt/hatch/bin/hatch_gws_cli drive status` → expect `connected`; count files via paginated `drive files list` with `q=trashed=false`; note count (expected ~719, may grow).
Report: append results to ~/workspace/game-data/eve/dr-test-YYYY-MM-DD.md (new file per day) with date, status per mirror (PASS/FAIL), and any discrepancies. Do NOT send email. Log only. Captain reviews on demand.
Constraints: free tier only, no paid upgrades. API token in-session only, never in files. If any mirror FAILS, note it clearly in the log but do not take corrective action (await Captain's direction).

STEP 3 — Storage check (check-only; NEVER delete anything on this check — deletions need the Captain's explicit order each time):
1. Check disk usage with `df -h /home/hatch` and record Use%.
2. Check if ~/workspace/mac-home-mirror/Pictures/ has regrown (photo mirroring was ordered STOPPED Oct 15, 2026 — flag if anything reappears there).
3. List the top 5 largest directories under ~/workspace to spot growth.
Report to the main chat ONLY if: disk usage is above 80%, OR the photo mirror has regrown, OR something unexpected is consuming significant space. Otherwise stay silent and log the all-clear with timestamp to ~/memory/<today>.md.

Do not edit MEMORY.md. Log observations to ~/memory/YYYY-MM-DD.md.

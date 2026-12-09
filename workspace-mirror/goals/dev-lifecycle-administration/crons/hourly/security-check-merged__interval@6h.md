---
id: security-check-merged
title: Security check — merged (machine watchdog + work security)
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-12-09T01:38:13
  every: 6h
timeout_secs: 1800
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Merged security check — replaces security-machine-check and work-security-check (Robert tapped "Merge all three groups," Dec 8, 2026). Runs every 6 hours. Covers both the machine/CI watchdog and the work+security review.

PART A — Security Officer machine check (read-only watchdog, Captain's standing order Oct 21, 2026) over (1) this VM's workspace and (2) the CI space on the EVE external drive on his MacBook (/Volumes/EVE/ci). Design note: ~/workspace/security/machine-check/DESIGN.md. STRICTLY READ-ONLY: never delete, quarantine, move, rename, or edit anything the check flags; never touch encryption, keys, or credentials.

Step 1 — refresh the Mac/EVE leg (the Mac exposes no shell; use the device tools):
- device.invoke files.list on the MacBook (device_id 81fa8bcf-c36e-95d7-7241-608d7655d33c) for path /Volumes/EVE, then for /Volumes/EVE/ci.
- If /Volumes/EVE/ci/run.sh is present, device.invoke files.upload it and sha256 the uploaded copy on this VM.
- Write ~/workspace/security/machine-check/eve_leg_input.json with: observed_at (ISO UTC now), observed_at_unix (current epoch), eve_mounted (true iff the /Volumes/EVE listing succeeded), ci_subdirs_present (folder names found under /Volumes/EVE/ci), run_sh {exists, size_bytes, modified_at, sha256}, volume_free_bytes (null — the device files API does not expose it).
- If the Mac is unreachable or any call fails, do NOT fabricate data and do NOT touch the old input file — the script will record the leg as a coverage gap, which is correct behavior.

Step 2 — run the check:
- Execute: python3 ~/workspace/security/machine-check/machine_check.py
- Read the single JSON verdict object it prints: verdict (baseline_set | clean | anomaly | coverage_gap), anomalies[], gaps[], gap_streak.
- The script itself appends its one line to the Ship's Log (~/workspace/ship-log/SHIPS-LOG.md) and updates its own state (~/workspace/security/machine-check/state.json, checks.log). You add nothing to those files.

Step 3 — reporting (the alert rule):
- verdict baseline_set or clean: send NO message. End quietly.
- verdict coverage_gap with gap_streak < 2: send NO message. End quietly.
- verdict coverage_gap with gap_streak >= 2: message the main chat once — the Mac/EVE leg has been unreachable for 2+ consecutive runs; list the gap text.
- verdict anomaly: message the main chat with the anomaly list verbatim, noting the machine check is read-only and has changed nothing, and that full detail is in ~/workspace/security/machine-check/checks.log and the Ship's Log.
- If the script itself fails to run (non-zero exit, no JSON), message the main chat with the failure — a silent watchdog is itself a finding.

PART B — Work + security review:
1. Scan Gmail from the last ~24h for security alerts (sign-ins, passkeys, OAuth grants, billing) — flag anything not already confirmed by him.
2. Note any P0/blocker-level Jira items or build failures worth his eyes.
3. If a backup or maintenance nudge is due (Mac/iPhone), include it in one line.
Report to the main chat only if there is something actionable; otherwise stay silent. Keep it short and factual.

Do not edit MEMORY.md. Log observations to ~/memory/YYYY-MM-DD.md.

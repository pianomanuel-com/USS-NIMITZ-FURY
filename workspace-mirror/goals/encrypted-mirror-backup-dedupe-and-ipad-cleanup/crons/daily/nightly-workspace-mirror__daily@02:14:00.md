---
id: nightly-workspace-mirror
title: Nightly workspace mirror backup
enabled: false
owner: goal:encrypted-mirror-backup-dedupe-and-ipad-cleanup
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 02:14:00
timeout_secs: 1800
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Nightly backup run (unattended). Execute /home/hatch/workspace/backups/build_full_mirrors.sh via the terminal shell and capture its output. The script checks disk space, writes a plaintext manifest, streams tar|gzip|openssl into an AES-256 encrypted archive, verifies by decrypt-and-compare, and prunes to the 3 newest generations. Report success/failure with the archive path and size from the log tail. Stay silent on success; if it fails, report the failure plainly with the relevant lines from /home/hatch/workspace/backups/mirror.log. Do not modify the script. Do not touch music or TTS quotas.

---
id: lira-daily-build
title: Lira daily build — timestamped, verified (full)
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 06:05:00
timeout_secs: 600
metadata:
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Run the Lira daily build: execute `bash ~/workspace/builds/lira/build.sh daily` on this VM, then report the build version, the UTC + America/New_York timestamps, the verification result (PASS/FAIL with counts), and the log path. If the script fails or any trunk database fails integrity_check, report the failure plainly with the error text. This is a routine scheduled run — report the summary in the final message only; no user-facing chat delivery beyond the run report itself.

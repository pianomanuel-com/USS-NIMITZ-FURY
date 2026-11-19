---
id: lira-hourly-build
title: Lira hourly build — timestamped, verified (light)
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-09-20T17:00:00
  every: 1h
timeout_secs: 600
metadata:
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Run the Lira hourly build: execute `bash ~/workspace/builds/lira/build.sh hourly` on this VM, then report the build version, the UTC + America/New_York timestamps, the light-verification result, and the log path. If the script fails, report the failure plainly with the error text. This is a routine scheduled run — report the summary in the final message only; no user-facing chat delivery beyond the run report itself.

---
id: daily-storage-check
title: Daily storage check
enabled: false
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 08:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Daily storage check on Eve's VM (ordered by the Captain Oct 15, 2026 after the photo mirror filled the disk).

Each run:
1. Check disk usage with `df -h /home/hatch` and record Use%.
2. Check if ~/workspace/mac-home-mirror/Pictures/ has regrown (photo mirroring was ordered STOPPED Oct 15, 2026 — flag if anything reappears there).
3. List the top 5 largest directories under ~/workspace to spot growth.

Report to the main chat ONLY if: disk usage is above 80%, OR the photo mirror has regrown, OR something unexpected is consuming significant space. Otherwise stay silent and log the all-clear with timestamp to ~/memory/<today>.md.

Never delete anything on this check — this is check-only. Deletions need the Captain's explicit order each time.

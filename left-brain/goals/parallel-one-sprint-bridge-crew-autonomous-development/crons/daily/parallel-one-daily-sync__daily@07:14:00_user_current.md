---
id: parallel-one-daily-sync
title: Parallel One daily up/down sync
enabled: true
owner: goal:parallel-one-sprint-bridge-crew-autonomous-development
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 07:14:00
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Run the Parallel One daily up/down sync: execute `python3 ~/workspace/parallel-sprint/sync_up_down.py`. It integrity-checks the balance database, reviews for duplicate positions (dedupe), and appends up/down entries to the sync log. Read-only apart from the ledger's own log tables — nothing leaves the workspace. If the script reports integrity FAIL or duplicates found, surface that in the run summary. Otherwise stay quiet (no chat report needed for a clean sync).

---
id: daily-bot-usage-report
title: Daily bot usage report
enabled: true
owner: goal:bot-usage-watch-and-green-alert
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 07:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Daily bot usage report for the Captain. Run `subscription-status status` and report to the main chat: current usage % of free weekly limit, reset date/time, and whether a subscription exists. Keep it to two lines. Also log the reading to ~/memory/YYYY-MM-DD.md. The Captain also wants usage on demand — he can ask "usage?" anytime.

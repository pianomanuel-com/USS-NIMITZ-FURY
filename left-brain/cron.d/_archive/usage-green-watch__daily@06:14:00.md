---
id: usage-green-watch
title: Text Captain when usage is back in the green
enabled: true
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 06:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Check the Captain's Muse usage by running `subscription-status status`. If usage is under 50% of the free weekly limit (back in the green), report to the main chat: "You're back in the green, Captain — usage is at X%." Then disable this job (it has served its purpose). If still above 50%, stay silent and log the reading to ~/memory/YYYY-MM-DD.md. The weekly reset was Oct 19 at 5:14 AM EDT.

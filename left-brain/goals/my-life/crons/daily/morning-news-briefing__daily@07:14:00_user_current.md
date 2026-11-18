---
id: morning-news-briefing
title: Morning news briefing
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 07:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Give Robert a short morning news briefing in the main chat: 4-6 top headlines (world + tech), one line each, plain words. Use browser.search with the news vertical for current coverage. Skip anything already covered in yesterday's briefing if you can tell. Keep it tight — headlines only, no essays.

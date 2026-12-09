---
id: dashboard-daily-refresh
title: Daily dashboard rebuild and source refresh
enabled: true
owner: goal:dashboard-index-repair-and-jira-backlog-burn-down
execution:
  kind: space_action
  slug: dashboard
  action: refreshallsources
  args: {}
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 06:14:00
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"8d0a9552-811f-4090-9b06-454c474a8b99"}'
  presentation_locale: en-US
---
Refreshes the private dashboard snapshot and its database, options, TTS, and semantic-search source catalogs. Successful runs are silent; retain run history for failures.

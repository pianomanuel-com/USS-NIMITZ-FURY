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
  originating_chat_context_json: '{"chat_kind":"direct","device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c","event_kind":"message","origin_provider":"main","require_mention":false}'
  presentation_locale: en-US
---
Refreshes the private dashboard snapshot and its database, options, TTS, and semantic-search source catalogs. Successful runs are silent; retain run history for failures.

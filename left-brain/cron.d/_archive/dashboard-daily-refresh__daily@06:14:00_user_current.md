---
id: dashboard-daily-refresh
title: Daily dashboard rebuild and source refresh
enabled: true
owner: space:dashboard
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
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Refreshes the private dashboard snapshot and its database, options, TTS, and semantic-search source catalogs. Successful runs are silent; retain run history for failures.

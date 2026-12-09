---
id: dashboard-index-hygiene
enabled: true
owner: space:dashboard
execution:
  kind: space_action
  slug: dashboard
  action: refreshdatabasecatalog
  args: {}
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 03:14:00
metadata:
  tags: [cron:flexible-time]
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct","delivery_channel":"main","event_kind":"message","require_mention":false,"device_id":"8d0a9552-811f-4090-9b06-454c474a8b99"}'
  presentation_locale: en-US
---
Invoke the web artifact's published scheduled action and retain its run history.

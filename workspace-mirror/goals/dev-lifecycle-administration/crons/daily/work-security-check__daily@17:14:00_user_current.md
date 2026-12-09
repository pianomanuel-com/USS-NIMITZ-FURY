---
id: work-security-check
title: Work + security check — 5:15 PM
enabled: false
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 17:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  predicted_connector_permissions:
  - connector: gmail
    method: users.messages.list
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Late-afternoon work and security check for Robert. 1) Scan Gmail from the last ~24h for security alerts (sign-ins, passkeys, OAuth grants, billing) — flag anything not already confirmed by him. 2) Note any P0/blocker-level Jira items or build failures worth his eyes. 3) If a backup or maintenance nudge is due (Mac/iPhone), include it in one line. Report to the main chat only if there is something actionable; otherwise stay silent. Keep it short and factual.

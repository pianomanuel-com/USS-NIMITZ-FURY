---
id: morning-drafts
title: Morning drafts — email triage
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 09:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  predicted_connector_permissions:
  - connector: gmail
    method: users.drafts.create
  - connector: gmail
    method: users.messages.list
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Morning email triage for Robert. Search Gmail for unread messages from the last ~24h that look like they need his reply (people, not newsletters/promos). For the important ones, save a Gmail draft reply (never send — drafts only, his tap sends). Then report to the main chat: who needs a reply and what each draft says in one line. If nothing needs a reply, stay silent (no "all clear" noise). Keep drafts in his voice: plain, warm, short.

---
id: hourly-pianomanuel-links-email
title: Hourly pianomanuel.com links email
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-12-08T21:18:25
  every: 1h
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Every hour, email Robert the pianomanuel.com links digest.

1. Read the links file at ~/workspace/your_files/pianomanuel-links-hourly-2026-12-08.md (it holds all the pertinent links: live site, www, GitHub repos/org, Jira, Confluence, rooms).
2. Send an email to pianomanuel@gmail.com from myeve@muse.ai, with myeve@muse.ai copied (CC), subject "pianomanuel.com — links" and the links from that file as the body, grouped under the same headings. Use mail.handoff to hand the send to a mail worker (only mail workers send Muse Mail). Do not add, remove, or rewrite links; use the file as the source. If the file is missing or unreadable, do not send a made-up list — report the failure in the run result instead.
3. Do not send anything else and do not message the user in chat for a routine run; the email is the delivery.

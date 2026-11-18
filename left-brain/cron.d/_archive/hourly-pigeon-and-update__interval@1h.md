---
id: hourly-pigeon-and-update
title: Hourly pigeon check and email update
enabled: true
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-11-04T14:02:06
  every: 1h
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Hourly task (ordered Nov 4, 2026 by Captain):

1. Check pigeon (Gmail pianomanuel@gmail.com) for new important emails in the last hour. Flag: Jira notifications, GitHub notifications, anything from Atlassian/Microsoft/Google about account security. EXCEPTION: for the rest of Nov 4, 2026 only, do NOT flag or mention security alerts of any kind (iCloud, Microsoft, CreditWise, Google, UPMC, Apple, Discord, Atlassian) — Robert ordered at 8:25 PM EST Nov 4 that all security alerts be ignored for today. They may be logged internally but must not appear in the email or chat summary. Resume normal security-alert flagging on Nov 5, 2026.

2. Check progress of running subagents and background tasks related to: Eve database, TTS Confluence upload, 500 test cases, comms website, Jira Excel export, unattended dev.

3. Send an email to pianomanuel@gmail.com with:
   - Subject: "Hourly Update — [date/time]"
   - Body: Brief status of each active task, any new important emails flagged, any blockers needing his tap.
   - Keep it concise. Test all links before sending.

Do NOT include: raw API tokens, passwords, or sensitive credentials in the email.

If there are no updates and no important emails, send a brief "All quiet" email anyway (he ordered hourly updates).

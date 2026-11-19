---
id: daily-standup-1000
title: Daily crew standup — 10:00 AM
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 10:00:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Daily 10:00 AM standup (ordered Nov 4, 2026 by Robert). Sends to the pigeon (email).

Every day at 10:00 AM America/New_York:
1. Run a read-only morning sweep:
   - Jira USS project via REST API — issue counts by status, what's in progress, blocked, overdue.
   - GitHub keeper repo status if accessible.
   - Local workspace state — overnight build results, database integrity, backup status.
2. Compose a concise standup: Yesterday / Today / Blockers.
3. SEND TO THE PIGEON: email pianomanuel@gmail.com with subject "Daily Standup — <date>".
4. Post a brief summary in chat.

Do NOT claim the standup was sent unless actually emailed. Observations go to the daily log ~/memory/YYYY-MM-DD.md. Do not edit ~/MEMORY.md.

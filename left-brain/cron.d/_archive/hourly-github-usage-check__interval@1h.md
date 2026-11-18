---
id: hourly-github-usage-check
title: Hourly GitHub & Usage Check
enabled: true
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-11-04T21:31:40
  every: 1h
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Hourly GitHub and usage check (ordered Nov 4, 2026 by Robert).

Every hour:
1. Check GitHub: pianomanuel/uss-nimitz-fury repo — recent commits on dev and main, open PRs, Actions status.
2. Check overall usage:
   - Jira: issue counts by status
   - Confluence: storage used
   - Google Drive: storage used
   - Local: disk usage for workspace
3. Report via the hourly pigeon email (consolidate with the existing hourly update — do NOT send a separate email).

If GitHub is unreachable, note it and move on. Do NOT claim a check happened unless actually completed.

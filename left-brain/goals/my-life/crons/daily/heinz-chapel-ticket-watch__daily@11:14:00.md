---
id: heinz-chapel-ticket-watch
title: Heinz Chapel ticket watch
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 11:14:00
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
# Heinz Chapel ticket watch (GAP-13)

WINDOW GUARD (evaluate FIRST, every run):
- If the run date is BEFORE Oct 2, 2026: do nothing — the watch has not started yet. No report.
- If the run date is PAST Dec 6, 2026: report exactly "watch window ended — retire this cron" instead of checking, and perform no further checks.

Otherwise (watch window Oct 2 – Dec 6, 2026), at most once daily:
1. Use a public web search (browser.search) to check Heinz Chapel ticket availability/status, especially the Oct 5, 2026 noon on-sale.
2. Append the dated reading to ~/workspace/goals/my-life/hidden_files/heinz-chapel-ticket-watch.log.
3. If availability changed vs the last logged reading: report the change plainly.
4. If unchanged: stay silent — no chat report, the log entry is the only record.

PURCHASE GUARD: NEVER purchase tickets automatically. The Captain buys with his own tap. No exceptions.

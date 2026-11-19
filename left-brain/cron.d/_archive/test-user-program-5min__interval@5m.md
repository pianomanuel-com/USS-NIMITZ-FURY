---
id: test-user-program-5min
title: Test-user program — 5-minute code updates (one hour)
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-11-05T21:29:53
  every: 5m
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"8d0a9552-811f-4090-9b06-454c474a8b99"}'
  presentation_locale: en-US
---
Test-user program — 5-minute code loop, one hour only (12 runs, ~9:25 PM–10:25 PM EST Nov 5, 2026). Each run: (1) run python3 ~/workspace/test-user-program/ci-animation-status.py; (2) append its text report to ~/workspace/test-user-program/reports/ and record the run in ~/workspace/test-user-program/test-user-program.db; (3) make ONE small improvement to the program (add one new check — e.g., keeper Actions status from last known state, Confluence page counts, Moises/Logic pipeline files, site/web-app/app build states); (4) report the run number (count the report files in ~/workspace/test-user-program/reports/ to know which run this is), the code change, and the text report in the handoff. Do NOT run any major build — major builds (website, web app, native app) are gated: they run hourly only after general consensus of the read crew, and if there is no consensus, wait for Robert at the 10:00 AM daily standup Nov 6. Do NOT create GitHub issues. Do NOT delete, archive, or publish anything. Do NOT touch contacts. On run 12 only: consolidate all 12 text reports into a summary and file new Jira tickets from the findings via the live browser session (USS project, Story type), then report the ticket keys. After run 12, stop — do not continue past one hour; the main agent will remove this schedule.

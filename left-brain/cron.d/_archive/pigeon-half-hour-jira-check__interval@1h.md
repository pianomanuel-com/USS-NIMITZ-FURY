---
id: pigeon-half-hour-jira-check
title: Pigeon half-hour Jira check
enabled: true
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-11-06T17:30:00
  every: 1h
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  predicted_connector_permissions:
  - connector: gmail
    method: users.messages.list
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Half-hour pigeon Jira check (ordered by Robert, Nov 6, 2026, ~4:35 PM EST).

Every hour on the half hour (America/New_York), read-only and light (low-usage order — no heavy re-indexing, no mass ticket comments, no sends):
1. Check the pigeon (Gmail pianomanuel@gmail.com) for new Jira mail in the last hour: Jira notifications, new ticket emails, Atlassian mail. Use +triage with a narrow query first.
2. Per the pigeon_reply_check skill: open the latest hourly pigeon update thread and search it for any reply from Robert since the last run, and check the main chat for a user message since the last run. Never claim 'no reply' until both are searched; name the window and the places searched.
3. Cross-check against ~/workspace/jira-triage/state.json (read-only) for new Jira keys since the last triage run.
4. If new Jira items or a Robert reply is found, post a short chat summary: new keys + counts, what needs his tap. If nothing new, stay silent — do NOT send an email (the hourly pigeon email already covers the hourly report).
5. Log the run to ~/memory/YYYY-MM-DD.md. Do not edit ~/MEMORY.md. No Jira comments, no assignments, no deletions, no sends.

---
id: hourly-jira-triage
title: Hourly Jira Ticket Triage
enabled: true
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-11-04T20:36:00
  every: 1h
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Hourly Jira ticket triage (ordered Nov 4, 2026 by Robert).

Every hour on the hour (America/New_York):
1. Check Jira USS project for unassigned, blocked, or overdue tickets via the REST API.
2. Review each ticket. Assign suitable ones to Eve. Do NOT assign to Robert/Manuel unless it requires his approval or access.
3. Before assigning, verify the ticket isn't already claimed or started.
4. Record ticket ID, assignee, time, reason, and next step in a Jira comment on the ticket.
5. If neither agent can take a ticket, leave it unassigned and record the blocker.
6. Post a short summary: tickets reviewed, assignments made, blockers, next check scheduled.

Do NOT claim a check happened unless actually completed. Pause and request Robert's approval for: destructive actions, external actions, permission/access changes, spending, sensitive data, or production-affecting decisions.

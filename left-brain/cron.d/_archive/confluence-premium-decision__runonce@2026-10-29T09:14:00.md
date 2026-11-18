---
id: confluence-premium-decision
title: Confluence Premium keep/cancel decision reminder
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: runonce
  timezone: America/New_York
  at: 2026-10-29T09:14:00
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
# Confluence Premium decision reminder (GAP-11)

The Confluence Premium keep/cancel decision is due before Oct 13, 2026.

Prompt the Captain with the live billing facts on Confluence Premium: current plan/tier, renewal date, renewal price. Verify live via his own Atlassian/billing session (check-only reads — never change anything, and never submit any billing form).

Present a plain keep/cancel prompt. Per the standing quota rule, NO paid upgrade or renewal without his own tap — everything stays under free/trial tiers unless he explicitly orders otherwise.

When he decides, record the decision and retire this cron with a dated note.

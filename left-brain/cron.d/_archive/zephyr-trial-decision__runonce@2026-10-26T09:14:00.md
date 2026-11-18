---
id: zephyr-trial-decision
title: Zephyr trial keep/cancel decision reminder
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: runonce
  timezone: America/New_York
  at: 2026-10-26T09:14:00
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
# Zephyr trial keep/cancel decision reminder (GAP-12)

The Zephyr trial decision lands around Oct 29, 2026 (the trial email landed in his Trash unopened).

Present the live trial state — expiration date, current tier, any usage against the trial — and a plain keep/cancel prompt. Check-only reads; never change billing or submit any form.

Per the standing quota rule: keep all usage under the free/trial tier. No paid upgrade or renewal without the Captain's own tap.

When he decides, record the decision and retire this cron with a dated note.

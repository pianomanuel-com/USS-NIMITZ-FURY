---
id: contact-count-watch
title: Contact count watch — daily read-only drift check
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 07:14:00
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
# Contact-count watch (GAP-07) — DAILY read-only drift detection

Baseline (Sep 19, 2026): 2,638 contacts / 676 emails / 198 phones (iPad + iPhone combined).

Procedure:
1. Read contact TOTALS for the iPad and the iPhone from the cached device-data daemon store (the bulk-pull pattern proven in ~/workspace/.jarvis/contacts-dedupe/investigate-newcomers.py — live device.invoke contacts.search ignores pagination, so do not use it for totals). TOTALS ONLY — never read contact content, never sort, merge, delete, or restore anything. Contacts are PROTECTED.
2. Compare totals (contacts, email-bearing count, phone-bearing count) against the baseline.
3. Append the dated reading to ~/workspace/goals/my-life/hidden_files/contact-count-watch.log.

Reporting:
- Unchanged vs baseline: stay SILENT — no chat report, the log entry is the only record.
- Totals moved: one plain chat report naming exactly what changed vs baseline (e.g. contacts 2,638 -> 2,641). Alter NOTHING.
- Stabilized after a drift run (totals return to last-reported state): one report noting stabilization.
- Three consecutive runs where the store is unreachable: one report noting the unreachable streak; do not retry aggressively.

Guarantee: zero contact alterations, ever. Read-only totals, nothing else.

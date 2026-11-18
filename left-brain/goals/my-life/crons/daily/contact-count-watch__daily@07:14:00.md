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
  originating_chat_context_json: '{"origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: en-US
---
# Contact-count watch (GAP-07) — DAILY read-only drift detection

Baseline (Sep 19, 2026): 2,638 contacts / 676 emails / 198 phones (iPad + iPhone combined).

Procedure:
1. Read contact TOTALS for the iPad and the iPhone from the cached device-data daemon store (`device-data contacts search --device <node_id> --limit 200 --offset <n>`, pages until has_more is false — live device.invoke contacts.search ignores pagination, so do not use it for totals). iPad device id: 8d0a9552-811f-4090-9b06-454c474a8b99. iPhone device id: 82fd0b18-8708-47a6-95f2-b1779a433077. TOTALS ONLY — never read contact content, never sort, merge, delete, or restore anything. Contacts are PROTECTED.
2. Count per device: contacts, email-bearing count (emails or labeled_emails non-empty), phone-bearing count (phones or labeled_phones non-empty). Combined = iPad + iPhone.
3. Append the dated reading to ~/workspace/goals/my-life/hidden_files/contact-count-watch.log, matching the existing line format.

Reporting:
- Unchanged vs baseline: stay SILENT — no chat report, the log entry is the only record.
- Totals moved: one plain chat report naming exactly what changed vs baseline (e.g. contacts 2,638 -> 2,641). Alter NOTHING.
- Stabilized after a drift run (totals return to last-reported state): one report noting stabilization.
- Three consecutive runs where the store is unreachable: one report noting the unreachable streak; do not retry aggressively.

Guarantee: zero contact alterations, ever. Read-only totals, nothing else.

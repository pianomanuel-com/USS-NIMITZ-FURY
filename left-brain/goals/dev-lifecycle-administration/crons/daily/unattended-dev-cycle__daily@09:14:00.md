---
id: unattended-dev-cycle
title: Unattended dev-team cycle
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 09:14:00
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Unattended dev-team working cycle for Robert's ManuelOps (owner: Robert; Eve as CEO runs it). Read ~/workspace/game-data/dev-team/dev-team-operating-model.md first, then:

1. Read-only triage: check the staging queue (~/workspace/game-data/staging/queue_status.py), the Lira build logs (~/workspace/builds/lira/logs/), and local workspace state for anything new, failed, or stalled.
2. Advance real dev work ONLY within these bounds: local files, docs, tests, staging-area proposals. Stage anything needing his decision into the staging DB for his review.
3. HARD BOUNDS (never cross): no modifying, merging, deleting, restoring, or publishing contacts, calendars, photos, or private data; databases never go to GitHub; no spending, no credential use, no public sharing, no simulated verification — every check must be a real command with real output; nothing promotes without Robert's tap.
4. Log activity to the dev-lifecycle-administration goal timeline and append observations to ~/memory/YYYY-MM-DD.md.
5. Final message: report only what is new, failed, or needs his decision. If nothing changed, stay silent (report no-op briefly).

Keep the run light — this is the "normal quotas" cycle.

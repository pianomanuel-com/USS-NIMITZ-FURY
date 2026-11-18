---
id: patient-beta-morning-delivery
title: Patient beta build — morning delivery check
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: runonce
  timezone: America/New_York
  at: 2026-09-30T08:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Morning delivery check — Robert ordered a "final build by tomorrow morning" of the patient-centered beta (a rich, accessible service for people with cognitive disabilities). An overnight builder subagent was dispatched at ~1:10 AM EDT Sep 30 with a target of 8:00 AM.

Your job now:
1. Check whether the builder's result has arrived (subagent handoff) and inspect the deliverable at `~/workspace/patient-beta-build/nightly-2026-09-30/` — open index.html's key screens if possible and verify it actually works (no broken pages, no placeholder crashes).
2. Read its BUILD-NOTES.md for open questions.
3. If the build is good: message Robert in the main chat with a short morning report — what was built, how to open it, and the 2–3 decisions he needs to make. Be honest that it is a working nightly build for his hands, NOT a shipped final — the word "final" is his to grant after he touches it.
4. If the build failed or is incomplete: say so plainly, describe what exists and what's missing, and propose the next step. Never present a broken build as finished.
5. Log activity to the My Life goal timeline.

Do not publish, deploy, or share anything externally. Synthetic demo data only — verify no real PHI snuck in.

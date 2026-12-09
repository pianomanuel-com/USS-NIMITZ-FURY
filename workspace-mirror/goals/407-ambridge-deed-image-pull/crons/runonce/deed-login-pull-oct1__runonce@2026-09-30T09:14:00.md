---
id: deed-login-pull-oct1
title: Recorder site login + deed pull
enabled: true
owner: goal:407-ambridge-deed-image-pull
mode: task
schedule:
  kind: runonce
  timezone: America/New_York
  at: 2026-09-30T09:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Robert asked last night: "login to the site as me tomorrow" — the Allegheny County Recorder of Deeds online search (pa_allegheny.uslandrecords.com, run by Avenu), to pull the 4 deed images for 407 Ambridge Ave (Document No. 9773, Deed Book 11307, Page 248, filed 4/1/2002, grantees MANUEL DOLORES ANN and MANUEL JOSEPH ROBERT 4TH).

Steps:
1. Check credentials.list for uslandrecords.com / avenu. As of last night there was NO saved login.
2. If none: message Robert in the main chat — ask whether he has an account there; if yes, pop the secure entry card (credentials.request_login) so he can save it; if no, he'd need to register. Do NOT ask for passwords in chat.
3. Viewing images costs $1/page × 4 pages = $4 on a casual account. That is HIS spending tap to make — present it and wait for his explicit approval before any payment. Never pay without it.
4. Once logged in (reusing his existing session only, never submitting a login form on his behalf with typed credentials) and approved, pull the 4 deed images, save them to the tracked item's workspace (workspace/goals/407-ambridge-deed-image-pull/files/), and report what they show.
5. If anything is blocked (no account, no approval), report the blocker plainly and leave the item open.

Log activity to the tracked item goal_ebecf909480d as you go. This is a one-shot: close the tracked item when the images are delivered or Robert cancels.

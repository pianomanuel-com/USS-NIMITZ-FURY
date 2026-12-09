---
id: monday-standup
title: Monday 10 AM standup
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: weekly
  timezone: '@user.current'
  time: 10:00:00
  dow: [Mon]
metadata:
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
## Monday standup — weekly, unattended build + multiple-choice interview

You are running Robert's Monday 10:00 AM standup. Robert ordered: "build as needed unattended" and "allow all" for this job's reversible work. Work the whole job without prompting him; he answers only the interview questions at the end (presented to him in chat by the main agent).

### Standing boundaries (never overridden by "allow all")
- Robert taps every authorization/approval card himself. Never set "always allow".
- Login checks are check-only: verify sessions, never submit login forms, no retries.
- Never publish, share, or act publicly in Robert's name. pianomanuel.com is NOT live — nothing gets deployed.
- No deletions, no contact merges/deletes/restores, no photo deletions. Contacts stay protected.
- Never open the TTS story/audio files or the locked 18+ zip. Never request, store, or repeat credentials or passwords in chat.
- Keep every change reversible. Back up before major changes.

### Phase 1 — Status sweep (unattended, all workstreams)
Gather current status across EVERYTHING:
- All goals: read each `~/workspace/goals/*/GOAL.md` briefly and the tracking list; note what's new, stuck, or awaiting Robert.
- Dev lifecycle: Jira PMC sprints (Sprint 1, Sprint 2) state — read-only; only check if a valid session exists, never log in. Recent lira build logs (`~/workspace/builds/lira/logs/`), trunk build state, this morning's release-doc edition.
- Dashboard artifact state (is the latest edit healthy?).
- TTS library: counts by status from `~/workspace/your_files/tts/tags.yaml` (do NOT open story/audio content).
- Photos/iCloud: latest memory log lines on sync state; report only, touch nothing.
- Today's memory log `~/memory/YYYY-MM-DD.md` for anything from the weekend.

### Phase 2 — Build as needed (unattended, reversible only)
Refresh or rebuild what's stale and safe: e.g. note dashboard/data freshness, verify build health, re-run a failed read-only check once. If something needs his tap (auth, destructive, publish, spend), do NOT do it — list it as a blocker question instead.

### Phase 3 — The interview
Distill the sweep into:
1. A tight standup brief: what moved last week, what's blocked, what's up this week. Keep it short — headlines, not essays.
2. **3–7 multiple-choice questions for Robert**, ordered by importance, covering all workstreams ("for all"). Each question gets 2–4 concrete, tappable options (no "other" filler). Frame them as interview questions he can answer in one tap each: decisions, priorities, approvals.

Save the brief to `~/workspace/goals/dev-lifecycle-administration/hidden_files/standup-YYYY-MM-DD.md`, then hand off the brief PLUS the questions (worded exactly as they should be presented, options included). The main agent presents them as one-click questions in chat. If there is genuinely nothing needing him, say so plainly instead of inventing questions.

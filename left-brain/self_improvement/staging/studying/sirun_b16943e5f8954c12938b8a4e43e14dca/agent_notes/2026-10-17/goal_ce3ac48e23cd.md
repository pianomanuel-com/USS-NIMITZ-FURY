# Study Notes - 2026-10-17 - Manage my calendar

<!-- studying-run-start: 2026-10-17T09:17:27Z -->

Goal: `goal_ce3ac48e23cd` (slug `manage-my-calendar`), category productivity, kind maintenance.
Status: active, on_track, attention `does_not_need_attention`.
Current state (verbatim from goal view): "Oct 3 scan: calendar clean for the next 60 days, no overlaps or duplicates."
Selection trigger: `review_due`.

Note on the study plan: the assignment again carried a teach/novice/mastery-band task plan. Like every prior note for this goal (2026-10-03 through 2026-10-15), this seat treats the plan as scheduler metadata, not a learning contract: the goal is a maintenance job (keep the Google calendar free of overlaps/duplicates, fix only with his approval), not a skill to be taught. Mastery stays unestimated.

## What changed today: the scan is no longer clean

**Correction to the record first:** all six prior notes stated this seat has no calendar connector. That is wrong. `hatch_gws_cli calendar status` returns `connected` on this seat today (verified 2026-10-17 ~05:18 EDT). Read-only access through the Google Calendar connector works, so this seat ran the first independent re-scan since Oct 3. Tomorrow's studies should use the connector rather than declaring it unavailable.

**Scan of 2026-10-17** (primary "Google cal", pianomanuel@gmail.com, owner; window 2026-10-17 → 2026-12-16, 228 events, 13 distinct titles, singleEvents expanded): **22 real timed conflicts** (excluding all-day artifacts such as the "OnSong subscription expires" all-day flag, which is noise, not a conflict). Zero exact duplicates (same title + same start), zero same-title-same-day entries.

### The cause: one new series, created Oct 7

"10am Standup — MAN Go Live — DRAFT ONLY" — weekly Mon–Fri, created 2026-10-07T23:29:14Z by pianomanuel@gmail.com (after the Oct 3 scan, which is why the Oct 3 scan was clean). Parent start 2026-10-08T10:00:00-04:00 with `timeZone: "UTC"` — a timezone-data artifact: after DST ends (Nov 2), the instances slide to **9:00** local. 42 instances in the window.

Conflicts it creates:
- **Oct 19 (Mon) 10:00–10:30** vs "PCS daily sprint — pianomanuel.com BETA" (weekly Mon, created Sep 12) — exact double-book.
- **Oct 23 (Fri) 10:00–10:30** vs "Jira retro" (weekly Fri, created Sep 18) — exact double-book.
- **Oct 26 (Mon) 10:00–10:30** vs "PCS daily sprint — pianomanuel.com BETA" — exact double-book.
- **Oct 30 (Fri) 10:00–10:30** vs "Jira retro" — exact double-book.
- **From Nov 2 onward, every Mon/Wed/Fri 9:00–9:30** vs "Build review — owner view" (weekly Mon/Wed/Fri 9:00–9:30, created Sep 25) — **15 double-books** in window through Dec 14. This directly contradicts his own stated plan (his words, Oct 14): "9:00 build review, 10:00 MAN go-live standup." The standup titled "10am" now sits at 9:00 and collides with the build review instead of following it.

### Other new conflicts (not the standup series)

- **Tue Oct 27:** "Passavant Rising Strong survivorship celebration" 14:30–18:00 (created Oct 14; date corrected from the earlier misstatement) vs "Take out the garbage" 15:30–16:30 (Tuesday series) and "Accordion squeeze" 16:30–17:00. Both sit inside the celebration window. The garbage series is protected by his Oct 7 "Keep everything as is" decline — removal cannot be re-pitched; the proposed fix is relocating the accordion squeeze and letting him take garbage out before/after the celebration, i.e., move one event, his tap decides which.
- **Thu Dec 3 13:00–14:00:** "NIA Start-Up Challenge — Informational Webinar" (added by Eve the night of Oct 16–17, one-off) vs "Take my meds" 13:30–13:45 (daily series, 1:30 PM). Minor — meds can shift 30 minutes either way — but worth naming once rather than letting the reminder land mid-webinar.

### Standing items re-verified

- The older MRI duplicate ("Radiology Appointment - MRI", Oct 13 12:00) **still exists** next to "MRI Brain without Contrast" at the same slot — past-dated now (MRI happened Oct 13), deliberately untouched per the approval-only rule. It remains the first real duplicate case under this goal; he has never tapped on it.
- The iCloud Family Calendar stays out of scope (he manages it manually). The Google-side "Family Calendar" (reader access, seen in the calendar list) was not scanned; scan cadence and whether it falls under this goal are still unmade calls.
- His fixed times ("9:00 build review, 10:00 MAN go-live standup, meds at 1:30, accordion at 4:30", his words Oct 14) are the anchor the findings should be judged against: the calendar currently contradicts them in the ways listed above.

## Proposed next moves (all need his tap — approval-only rule)

1. Delete the "10am Standup — MAN Go Live — DRAFT ONLY" series (it is labeled DRAFT; may be provisional) or recreate it with `America/New_York` so it holds 10:00 through DST instead of sliding to 9:00. Either fix clears all 19 standup collisions at once.
2. Oct 27 triple conflict: one of the three moves. Recommend shifting "Accordion squeeze" and keeping the garbage run before 2:30 PM — but it is his call.
3. Dec 3 webinar: move "Take my meds" 30 minutes earlier that day (one-off occurrence edit, not the series) or leave as-is; minor enough to bundle as a one-tap item.
4. Still-open from Oct 7: whether the now-past-dated "Radiology Appointment - MRI" duplicate entry may be deleted.

Nothing was changed: this seat did not write, edit, or delete any event (read-only calls only).

## Already Covered in Main Chat

- Assistant (2026-10-17T01:22:42Z, message:assistant-msg-ffe81784): NIA six-week sprint built and the Dec 3 webinar placed on the calendar — the webinar exists on the calendar; its 13:30 overlap with meds was never mentioned.
- Assistant (2026-10-16T14:33:39Z, message:assistant-msg-f49fde16): Passavant Rising Strong celebration is Tue Oct 27 2:30–6:00 PM — "Your calendar already has it right"; the overlap with garbage day and accordion was never mentioned.
- Assistant (2026-10-17T01:25:39Z, message:assistant-msg-cbcb1cc2): Saturday morning paper mentioned the 4:30 accordion time — no conflict discussion.
- User (2026-10-14T16:47:18Z, message:22aeebfb): his Wednesday plan — fixed times "9:00 build review, 10:00 MAN go-live standup, meds at 1:30, and accordion at 4:30" — the anchor for the findings; the collisions were never surfaced to him.
- User (2026-10-07): declined the first cleanup pass — "Keep everything as is" — declined items (garbage series, past PA License Renewal) are not to be re-pitched.

## Research Trajectory

- *Connected user data:* Google Calendar connector via `/opt/hatch/bin/hatch_gws_cli calendar` — `status` returned `connected` (2026-10-17 ~05:18 EDT), correcting all prior notes' claim that this seat has no connector. Read-only: `calendarList list` (identified primary "Google cal" pianomanuel@gmail.com), `events list` for 2026-10-17 → 2026-12-16 (228 events) and a one-day pull for Oct 13 (MRI pair verification), `events get` on the five colliding series' parents (created/updated timestamps, recurrence rules, timezone artifact on the standup parent). Overlap analysis run locally in Python (timed-event interval comparison, exact-duplicate and same-title-same-day grouping).
- *Prior trajectories reviewed:* `~/workspace/goals/manage-my-calendar/agent_notes/` — all seven dated notes (2026-10-03, -04, -05, -06, -12, -13, -15) read for state, rules, and the connector-availability claim (all said no connector; 2026-10-15 is the definitive recent record). `briefs/` directory is empty — no Letter has ever gone out for this goal.
- *Repetition search:* grep-style shell search over `agent_notes/` and `briefs/` with keyword variants `standup`, `10am Standup`, `MAN Go Live`, `overlap`, `collision`, `double-book`, `double book`, `conflict`, `build review`, `Passavant`, `NIA webinar`, `Take out the garbage`, `accordion`, plus filenames listed in both directories. "standup" hits are about the morning report / his stated 10:00 time and one calendar-sync thread — none is a conflict finding. "overlap"/"conflict" hits are the standing "Oct 3 scan clean" records. Zero hits for `10am Standup`, `MAN Go Live`, `collision`, `double-book`, `Passavant`, `NIA webinar`. Every hit was opened and read; none covers today's finding.
- *User context and memory:* `user_goal.get` for `goal_ce3ac48e23cd` (two timeline entries, no briefings, current_state verbatim as quoted); standing context packet for the calendar rules (Google-cal authorization Sep 18, iCloud Family Calendar out of scope, Oct 7 "Keep everything as is" decline); the alignment synthesis for operating posture. No new `memory_search` needed — standing files cover the rules.
- *Main conversation read:* `muse.context_fetch` (conversation category), window 2026-10-16T09:08:54Z → 2026-10-17T09:18:20Z, full bounded output read (the saved tool-output file). Calendar-relevant threads isolated: NIA webinar placed on calendar, Passavant date correction, Saturday morning paper. Remainder of the window (repo consolidation, EVE drive, reMarkable, Broadcom/VMware, permission prompts) read for the check and found calendar-irrelevant. No user or assistant turn surfaced any calendar conflict in the window.
- *External sources viewed:* none — all state is internal to his calendar and conversation; web search would add nothing.
- *Scaffolds and support tactics:* none fetched; no support history for this goal beyond the standing rules.
- *Image references checked:* none.
- *Searches skipped or unavailable:* Google "Family Calendar" (reader calendar in his list) scan skipped — out-of-scope call still unmade; scan cadence ("periodically") still undefined.

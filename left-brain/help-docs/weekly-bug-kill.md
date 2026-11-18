# Weekly bug kill

## What it is

A weekly job that runs every **Friday at 4:00 PM ET** (cron job: `weekly-bug-kill-triage`; first run: **Friday, September 25, 2026**). It does a read-only triage of Jira aimed at Robert's target of killing 100 bugs a week.

## What it does

- Scans the Jira backlog for Bug-typed issues.
- Sorts them into the bug-kill queue (`~/workspace/queues/bug-kill-queue.md`) for fixing.
- Reports honestly what it found: how many bugs, how severe, what's queued.

## What it does not do

- It does **not** close, edit, or reassign anything in Jira on its own. Killing bugs (fixing and closing them) follows the normal process — the triage just lines them up.
- It does **not** invent bugs. The honest baseline is that there are currently **zero Bug-typed open Jira issues**, so the kill list starts empty. If the triage finds zero, it reports zero — it will never fake bug counts to look like it's hitting the 100-a-week target.

## How to use it

- You don't have to do anything — it runs itself every Friday at 4:00 PM ET.
- To see the current kill list, open `~/workspace/queues/bug-kill-queue.md`.
- If a bug fix should ride the daily build instead, move its row to the trunk queue (see [Work queues](queues.md)).

## Where the files live

- Kill list: `~/workspace/queues/bug-kill-queue.md`
- Cron: `weekly-bug-kill-triage`, Fridays 4:00 PM ET

## Honest limits

- Triage only — no automatic fixes, no automatic Jira changes.
- The 100-bugs-a-week number is a target, not a quota the system pretends to meet.

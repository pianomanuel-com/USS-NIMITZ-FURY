# Work queues

## What they are

The work queues are simple markdown tables that track what work exists, what priority it's in, and what rides the daily automatic build. Think of them as the "what's cooking" boards for ManuelOps.

## The three queues

- **Trunk queue** — `~/workspace/queues/trunk-queue.md`. Work riding the daily build. At the top sits the Burn Down epic PMC-66 plus tasks PMC-67 through PMC-76 — Robert put these first, in his priority order. Everything the trunk build consumes comes from this queue.
- **Non-trunk queue** — `~/workspace/queues/non-trunk-queue.md`. Everything else, listed by priority. Work that exists but isn't on the daily build train.
- **Bug-kill queue** — `~/workspace/queues/bug-kill-queue.md`. The weekly kill list for the bug-kill triage. Honest baseline: there are currently **zero Bug-typed open Jira issues**, so this list starts empty. No bugs are invented to fill it — when real bugs appear, they land here.

## How to move an item between queues

Both of you can do this — no tools required:

1. Open the queue file you're moving the item *out of* (in the markdown editor).
2. Find the row for the item in the table and copy that whole row.
3. Paste it into the table in the destination queue file.
4. Delete the original row.

That's it — the queues are just tables in markdown files, so editing a row moves the work. If you want the change to flow through the daily build, make sure the item lands in the trunk queue.

## Where the files live

- `~/workspace/queues/trunk-queue.md`
- `~/workspace/queues/non-trunk-queue.md`
- `~/workspace/queues/bug-kill-queue.md`
- The trunk build's design notes: `~/workspace/queues/daily-trunk-build-design.md`

## Honest limits

- The queues are planning documents, not Jira — moving a row in markdown does **not** move or re-prioritize anything in Jira itself.
- The bug-kill queue starts empty because there are genuinely no open Bug-typed Jira issues. The weekly triage will confirm that; it won't invent bugs to hit a quota.

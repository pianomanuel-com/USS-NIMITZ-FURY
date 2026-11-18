# Release book

## What it is

A daily, cumulative Word document — the "full release documentation" plus the outstanding backlog. Each morning it gets a new dated chapter appended, so it grows into a complete, time-dated history of the whole project: what was built, what changed, what's still open.

## How it works

- Runs every morning at **8:00 AM ET** (cron job: `daily-release-book`).
- The builder script — `~/workspace/release-docs/build_release_doc.py` — assembles the book, pulling in the current state of the work, including a fresh read of the open Jira issues.
- It then **emails the book to pianomanuel@gmail.com**, so Robert always has the latest edition in his inbox.

## How to use it

- You don't have to do anything — the book builds and sends itself each morning.
- To read an edition: check the email, or ask Eve for the file in `~/workspace/release-docs/`.
- The book is cumulative: today's edition contains everything from before, plus the new chapter. If you need the state as of a past date, earlier chapters are in the same document.

## Where the files live

- Builder: `~/workspace/release-docs/build_release_doc.py`
- Output directory: `~/workspace/release-docs/`
- Cron: `daily-release-book`, daily 8:00 AM ET

## Honest limits

- The Jira read it includes is a snapshot — issues can change in Jira after the book is built. The book is a morning's record, not a live feed.
- It documents what exists; it doesn't decide priorities or approve anything. Approvals stay with Robert.

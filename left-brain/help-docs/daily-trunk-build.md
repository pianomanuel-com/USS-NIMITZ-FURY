# Daily trunk build

## What it is

An unattended job that runs every day at about **6:14 AM ET** (cron job: `daily-trunk-build`). Each morning it builds and versions a minor release of ManuelOps, consumes the next work from the trunk queue, and pushes the result to GitHub — all on its own, with nothing made up.

## What each run does, step by step

1. **Snapshot** — takes a snapshot of the current state first, so a run can always be rolled back.
2. **Version bump** — raises the minor version number in the `VERSION` file. The current version is **0.1.0**.
3. **Consume the trunk queue** — pulls the next work item off the trunk queue (`~/workspace/queues/trunk-queue.md`) and runs it.
4. **Verify** — checks the result honestly. The build reports what actually happened; it never fakes a pass.
5. **Push** — pushes to the GitHub repo `pianomanuel/ManuelOps`, branch `main`. Microsoft compatibility is preserved throughout.

The script is `~/workspace/queues/daily_trunk_build.sh`, and the run writes its log so anyone can see exactly what a given day's build did.

## How to check a build

- Ask Eve for the latest build log, or read the log file the run produced.
- The `VERSION` file tells you the current version (starts at 0.1.0, bumps daily while there's trunk work).

## Where the files live

- Script: `~/workspace/queues/daily_trunk_build.sh`
- Design notes: `~/workspace/queues/daily-trunk-build-design.md`
- Queue it consumes: `~/workspace/queues/trunk-queue.md`
- Version file: `VERSION` (in the build area)
- Cron: `daily-trunk-build`, daily ~6:14 AM ET

## Honest limits

- **No local repo checkout exists yet.** The push step needs a local copy of the ManuelOps GitHub repo to push from. Until Robert directs creating one, each run honestly reports **"push blocked: no local checkout"** and stops there — nothing is fabricated to look like a successful push.
- The trunk queue must be stocked (see [Work queues](queues.md)); if it's empty, there's nothing to consume.
- This is real automation, not a demo — but it is a minor-build pipeline, not a full release process. Releases and anything public still need Robert's approval.

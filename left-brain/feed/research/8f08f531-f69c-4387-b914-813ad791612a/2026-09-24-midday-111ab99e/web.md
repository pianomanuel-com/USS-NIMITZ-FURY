Beat: web
Angle: Web fits the reader's interests feed and has been printing relevant tech stories, making it the primary lane with the best chance of a belonging story this hour.

## Node 20 is gone from GitHub Actions
Runners now use Node 24 for JavaScript actions, and the temporary `ACTIONS_ALLOW_USE_UNSECURE_NODE_VERSION` opt-out is gone. If you maintain an action, update `runs.using` to `node24` and ship a new release; if you just use actions, move to the latest Node 24-ready versions. [GitHub's notice](https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions/) also flags the edge case: Node 24 drops macOS 13.4 and earlier and ARM32 self-hosted runners.
- https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions/ (published 2026-09-23)

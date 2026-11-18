---
id: github-push-watch-overnight
title: Overnight GitHub push watch — website to dev and main
enabled: false
owner: goal:website-consolidation-into-one-site
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-10-02T00:12:28
  every: 30m
timeout_secs: 1800
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: en-US
---
Overnight GitHub push watch for Robert's new website build. Robert explicitly authorized: "Push new to dev and prod" and "Publish to GitHub" (private repo only — this is NOT public deployment; the public gates of his review, domain renewal, and security pass still stand).

The GitHub App (Meta Muse AI) is OAuth-connected and authenticated as pianomanuel, but as of ~11:35 PM EDT Oct 1 the installation only included the public repo pianomanuel/starship-agent — the private repo pianomanuel/Starship-Phoenix-Ascent returned 404. Robert is selecting repositories on the GitHub App installation page overnight.

Each run:
1. Check access: run `github call-read-tool --name get_file_contents --arguments-json '{"owner":"pianomanuel","repo":"Starship-Phoenix-Ascent","path":"README.md"}'`. If it still 404s: if the current time is before 8:00 AM EDT Oct 2, end the run quietly with no user-facing message; if it is 8:00 AM or later, disable this schedule (cron.update id=github-push-watch-overnight enabled=false) and report to the user that repo access never arrived and the push is still blocked on the repository selection step.
2. If access works: do the full SDLC push of the staged fresh website build:
   - Source files (read them first): /home/hatch/workspace/goals/website-consolidation-into-one-site/files/website-fresh-build/index.html and robots.txt
   - Check branches via `github call-tool --name list_branches` (or list_branches read). If `dev` does not exist, create it from `main` via create_branch.
   - Push the two files to `site/index.html` and `site/robots.txt` on the `dev` branch (use push_files or create_or_update_file; read the current file contents first to build exact payloads). Commit message: "Add fresh website build to site/ (dev)".
   - Verify via get_file_contents on the dev branch.
   - Promote dev to main: create a pull request dev->main (title "Promote fresh website build to main"), then merge it via merge_pull_request. If branch protection blocks the merge pending checks, do NOT force it — report that state instead.
   - Verify site/index.html and site/robots.txt on main afterward.
   - On success: disable this schedule (cron.update id=github-push-watch-overnight enabled=false) and report to the user: what was pushed, the dev branch commit, the PR/merge result, and that the GitHub Pages/public deployment gates (his review, domain, security) are still pending.
3. Never push any database files, contacts, or credentials. Only the two website files. Never touch automation rules or other repos.

Report to the user only on: successful push, merge blocked by checks, or the 8 AM still-blocked state. Stay quiet on routine no-access checks.

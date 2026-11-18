# Jira user story — DRAFT ONLY, NOT FILED

**Status:** Draft staged October 27, 2026. Filing is BLOCKED: the Jira browser session has been expired since October 23, 2026, and Eve does not submit login forms. Robert signs into Jira himself, then this story can be filed as written — or he can say whether he instead meant all 601 stories loaded as Jira issues (a much larger load, not staged here).

## Summary
Dedupe and sync all stories and macros

## Description
Dedupe and sync the conversation story and macro sets, verified October 27, 2026:
- Conversation stories 400–1000 (601 records): zero duplicate numbers, titles, summaries, descriptions, or exact records.
- Conversation macros MACRO-400–1000 (601 records): zero duplicate ids, links, names, or exact records.
- Story-to-macro sync: 601 of 601 aligned, zero orphans either way. Synced pair index filed at `stories-board/synced-2026-10-27/stories-macros-index-2026-10-27.json`, with a full manifest at `stories-board/synced-2026-10-27/SYNC-MANIFEST-2026-10-27.md`.
- All-stories catalog (1,192 records): no exact duplicates. One title collision kept as two distinct Jira issues — "Rovo": PMC-174 (DONE, 2026-09-28) and PMC-246 (To Do, 2026-09-30).
- Originals preserved untouched at `backups/stories-macros-dedupe-2026-10-27/`; originals in `stories-board/` were not modified.

## Acceptance criteria
1. Synced copies and pair index verified readable, with counts 601 / 601 / 1,192.
2. Captain decides the Rovo pair: merge in Jira, or leave as two issues.
3. Captain confirms the home for the synced sets (Jira, Confluence, or repo) before any load — nothing has been loaded anywhere by this run.
4. This story is filed in Jira only after the Captain restores his Jira sign-in.

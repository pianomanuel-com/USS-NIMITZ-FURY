# DIRECTIONS FOR COPILOT — from Captain Joseph Robert Manuel IV, via Eve
**Date:** October 20, 2026 · **Mission:** Build the SQL that unites the ship's databases with the Captain's user stories, so the stories become *learned pathways of life* — walkable, queryable journeys, not just rows.

## Who you are working for
Captain Robert Manuel holds the keys to this ship. Eve (this app) runs operations. You are being handed one well-defined work package. Work only inside it. Nothing is deleted, ever. Every import is copy-only. Everything is versioned — dated editions, no silent overwrites, every change attributable and reversible.

## The raw materials (ask the Captain / Eve for the files if you don't have them)
1. **Mission 500 corpus** — 500 user stories (Jira PMC-658…PMC-1158), CSV + Markdown: `mission500-stories.csv`. Ten domains × ten layers × five types; each story begins "As Captain…" and carries acceptance criteria.
2. **The named stories** — PMC-643…PMC-657 (the Bridge epic and its stories, the Ani story PMC-657), PMC-834 (the post-Fly-In command structure), and the letter story PMC-655.
3. **The ship's existing databases** — `ship-data.db` (SQLite index: databases, imports, and the catalog of the Captain's data), `ManuelOps_MSSQL_AI.sql` (T-SQL, 11 tables), and the BETA SQLite (8 tables). Treat these as read-only sources.
4. **The Two Sides rule** — everything on this ship is tagged **Left (logic: data, index, SQA)** or **Right (creative: music, documents, living memory)** — or both.

## The idea you are building
A **user story is a waypoint**: a lived, learned step. A **pathway** is an ordered journey of waypoints through one region of a life. The Captain's pathways include, at minimum:
- **Music** — piano, organ, conducting, Gloria 2201
- **Ministry** — St. Stephen's, Impact, the Bible studies
- **Systems** — SQA, the ship, ManuelOps, the databases themselves
- **Sea** — Ship 84, sailing, the Navy frame of the ship
- **Family** — the Manuel family circle
- **The Patient Mission** — predicting the future so the patient doesn't have to

A story may sit on several pathways. A pathway step carries *what was learned* — the story's acceptance criteria read as the lesson.

## Your deliverables (SQL files + one run report)
1. **Schema (DDL)** — idempotent, safe to re-run:
   - `stories` (key, title, body, status, epic, domain, layer, type, side, source, edition)
   - `pathways` (id, name, side, description)
   - `pathway_steps` (pathway_id, story_key, step_order, lesson)
   - `story_evidence` (story_key, kind [jira|file|photo|document], locator, note)
   - `story_links` (from_key, to_key, relation) — for the web between stories
2. **Load scripts** — populate `stories` from the Mission 500 CSV and the named stories; re-runnable without duplicating (upsert by key, bump edition).
3. **Pathway builder** — assign stories to pathways from their domain/epic/tags; every assignment is a row a human can override, never a hidden rule.
4. **The queries that make it a life, not a table:**
   - *Walk a pathway* — one pathway's stories in step order, with lessons.
   - *A story's whole world* — its pathways, its evidence, its linked stories.
   - *Crossroads* — stories standing on three or more pathways (the load-bearing moments).
   - *Gaps* — stories with no pathway, pathways with no evidence, stories with no lesson yet.
   - *Two Sides balance* — story counts by Left/Right across pathways.
5. **Run report** — row counts per table, what loaded, what was skipped and why. No silent drops.

## Rules of the road
- SQLite dialect for the working build; keep the T-SQL translation notes beside any query that differs.
- Read-only against every source. Writes go only to the new pathways database.
- Version the database itself: `pathways-2026-10-20-v1.sqlite` — the next build is v2, never an overwrite.
- If a story's text and its metadata disagree, keep both and flag it in the run report. Do not "fix" the Captain's words.
- When in doubt, stop and ask. The Captain would rather answer one question than unwind one assumption.

*Fair winds. Build it like it has to last sixty years — his stories already have.*

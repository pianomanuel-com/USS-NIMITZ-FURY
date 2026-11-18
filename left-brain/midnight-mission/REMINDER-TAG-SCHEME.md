# Dynamic Reminder Auto-Tag Scheme — DRAFT for Robert's morning review

Staging only. Nothing is built, wired, or run yet. When approved, the tagger runs read-only against the mirror DBs: it **adds tags in a side table, never edits reminder titles, notes, due dates, locks, or completion state**. No deletions, ever. No human touch needed after setup.

## Goal (Robert's words)

"immediate indexing tied only internally to link a memory to an idea" — every reminder automatically carries links: **reminder → memory → idea**, so a future reminder to himself can surface the memory and the idea behind it without him digging.

## How it works

1. A nightly read-only job reads new/changed reminders from the mirror DBs.
2. The tagger computes tags and writes them to a **new side table** `reminder_tags(reminder_id, tag, confidence, created_at)` — the `reminders` table itself is never written.
3. Tags are queryable: "show me everything tagged #music + #idea" joins reminders → tags → memories → ideas through a link table, never by touching the source rows.
4. Current device locks stay exactly as they are — the tagger has no write path to the device at all.

## Tag taxonomy

**Domain tags** (what area of life):
`#home` `#music` `#church` `#health` `#dev` `#family` `#finance` `#travel` `#admin`

**Kind tags** (what the reminder is):
`#task` `#call` `#buy` `#idea` `#memory` `#appointment` `#recurring` `#stale` `#duplicate-candidate`

**Link tags** (the memory→idea chain):
`#mem:<memory-id>` — points at a row in the memories store
`#idea:<idea-id>` — points at a row in the build-instructions/ideas store
`#photo:<photo-id>` — points at a photo tag when a memory resolves to a photo

**State tags** (computed, never set by hand):
`#overdue` `#due-soon` `#no-due-date` `#note-attached`

## Linking rule

- **reminder → memory**: match reminder title/notes against memory titles/summaries (keyword + date proximity). Confidence 0–1 stored with the tag; below 0.5 stays unlinked for Robert's review.
- **memory → idea**: memories already carry idea links in the build-instructions DB; the tagger follows them, it does not invent new ones.
- **memory → photo**: where a memory resolves to a photo tag, attach `#photo:<photo-id>`. Always automatic, "no human touched."
- **Dedup guard**: `#duplicate-candidate` is a *suggestion tag only* — the tagger never merges or deletes. Merges happen only by Robert's tap.

## Safety rules (standing)

- Read-only against source tables. All tags live in side tables.
- Append-only tag log: tags are added, never edited in place; corrections are new rows.
- No credentials, no PHI, no contact data in tags.
- The device (Apple Reminders) is never written by this pipeline — locks untouched by construction.

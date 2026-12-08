# Trifecta filing plan (Dec 2, 2026)

PREPARE ONLY — nothing on this page has been filed, created, pushed, published, or sent. The parent files and pushes after review. Robert's tap gates every step.

## What this is
Robert ordered a trifecta upload: his Notes + Reminders, an index of all databases with logical cross-tags, into Confluence — and everything new or updated created across Confluence + Jira + GitHub.

## Sources (prepared Dec 2, 2026)
- **Notes + Reminders:** Macintosh HD live pull, Dec 2, ~3:03 PM EST — 205 notes (197 titled + 8 empty placeholders), 118 incomplete reminders (all in list "01 - MAIN"). Full inventory (titles only, sensitive titles redacted): `left-brain/trifecta/notes-reminders-inventory-2026-12-02.md` on the repo. Safe subset on Confluence: "Notes + Reminders inventory (Dec 2, 2026) — safe subset".
- **Databases:** 559 .db/.sqlite/.sqlite3 files under ~/workspace (403 regular files + 156 symlinks). Index: "All-databases index (Dec 2, 2026)" — core page + archives/mirrors page.
- **Cross-tags:** 3,019 distinct story titles (1,218 in more than one location), 16 rooms, 27 tracks, plus people/photos/drive table-level maps. Full JSON on the repo: `left-brain/trifecta/database-cross-tags-2026-12-02.json`. Summary: "Database cross-tags (Dec 2, 2026)".

## Standing rules honored
- "Always upload to main db" — main DB = ManuelOps MSSQL. The VM cannot open it (USS-1437 blocker, no connection string). VM-side staging target is the combined V3. Stage there; do NOT claim MSSQL.
- "Create all new and updated to the trifecta" — Confluence + Jira + GitHub.
- New Confluence page per piece of work, never overwrite. New Jira ticket per change. No secrets, keys, tokens, or passwords in any file.

## Filing order
1. **GitHub:** branch `import/trifecta-2026-12-02` from main head 6357fa6e, one chunk (~1.8 MB, text only, secrets excluded), PR ready — Robert merges (his tap).
2. **Confluence:** paste the five pages (notes safe subset → db index core → db index archives → cross-tags → this plan), one paste each, verify each renders.
3. **Jira:** file J1 (notes upload) → J2 (index + cross-tags) → J3 (stage rooms into V3 — gap found Dec 2) → J4 (row-level photo cross-tag follow-up). Link the Confluence page URLs and the merged PR in each description; acceptance criteria as a comment.
4. **V3 staging (J3):** only after J3 exists — stage rooms into V3, re-run cross-tags, file the update as a new page + ticket comment.
5. **MSSQL:** nothing until USS-1437 clears.

## Decisions still needed from Robert
- D1. Flagged notes/reminders: safe-subset-only on Confluence (as planned) — and does the full inventory (with NSFW titles, redacted placeholders) go to the private repo, or should NSFW titles be stripped to a separate private-only file?
- D2. Rooms → V3 staging (J3): approve?
- D3. Photo row-level cross-tag (J4): approve as follow-up, or skip?
- D4. LPM 1,200 merge-vs-separate (open since Dec 2): if merged into the live library, the story cross-tags must be re-run (1,200 new titles, combined 2,993).
- D5. V3 integrity: the full 949 MB re-check stalls on this disk. Accept the Nov 26 verified-ok report + today's live schema re-read, or schedule a re-check another way?

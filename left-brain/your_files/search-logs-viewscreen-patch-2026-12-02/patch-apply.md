# Search + Ship's Log + Viewscreen — patch ready to apply (dev only)

**Status: PATCH READY — NOT APPLIED.** The dev rebuild coordinator is
still editing dev (see §0). Do not force this patch into a moving
artifact. The parent agent / coordinator applies it once the rebuild
lands, using the steps below. Nothing here touches prod (fly-in push
still running there — prod is off-limits), nothing deletes, nothing
publishes, no Jira/Confluence writes, no emails, no new paid services.

## §0. Why not applied — the dev-apply status

Checked Dec 2, 2026, ~8:45–8:50 PM EST (01:45–01:50 UTC Dec 3):

- `~/workspace/ts-spaces/uss-nimitz-fury-dev-server/.harness/build_progress.json`:
  `phase: "building"`, `percent: 60`, `build_running: true`,
  `updated_at_ms: 1796262181334` (≈01:43 UTC — minutes before this task).
- `client/src/App.tsx` modified 01:42:46 UTC, `client/src/data.ts`
  01:32:17 UTC, `server/src/actions.ts` 01:33:04 UTC — the coordinator
  was writing to the dev-server minutes before this task started.
- Memory (`~/memory/2026-12-02.md`, last flush, line 570) records the
  rebuild order — "Re-run all dev, clean the pages, interactive and
  visually sharp" — as **"Running at flush time"**, with no completion
  entry anywhere in the file. The "Build AI" order is likewise recorded
  as running, with no completion.
- The static dev mirror (`~/workspace/ts-spaces/uss-nimitz-fury-dev`,
  single `index.html`, last modified Nov 27) shows no current edit
  activity, but it is in the same coordinator's scope ("covering both
  dev builds"), so its patch is prepared the same way and applied after
  the coordinator reports done — not before.
- Separately, the space's own `AGENTS.md` says: build only through the
  web-artifact tools; if you are not the builder subagent, request the
  change by describing the edit. This patch is that description, with
  the code included.

**Apply gate:** the coordinator reports the rebuild finished AND
`.harness/build_progress.json` shows `build_running: false`. Then
apply §1–§4, then run the probe checklist (§5).

## §1. What the patch builds

Per the task and the four source docs (§1.2 viewscreen, §3.3 search
then listen, §3.4 logs; connectors §3/§5; slim-search design; ship's
logs design):

1. **Bridge search bar (Mira / Drive Index)** — wired to the slim
   index (`dbmgmt_search_index`, 3,101 rows in V3 staging). Normalize
   (lowercase, collapse whitespace), exact → prefix → contains, rank
   by tier then RankWeight (crew seats and rooms rank above stories),
   top 10, each a link (title + kind + where it lives + one-line
   snippet, max 256 chars). Zero results: "Nothing on board matches
   that yet". Free-model interpretation is built but OFF by default
   (the Captain is out of usage); plain matching is the whole bar.
   Offline-capable by construction: the index ships inside the build
   as data (see §2), so the bar works with the model down.
2. **Ship's Log consoles** — read the 18 seed entries (12 Eve, 6 Ani)
   by entity (two voices, never merged), by mission phase (M5 / M50 /
   M500 / M5000), or by Level 2 circle; each entry shows log date,
   stardate, title, text, and a "Seed — awaiting the Captain's ear"
   badge. Writes: a visitor's note becomes a DRAFT Eve holds for the
   Captain's tap (`log_drafts` in the dev-server's own app.db) —
   nothing a visitor types lands in the log unapproved; nothing is
   Published without his word. The Development Log stays in the same
   Ship's Log room as its own section (already rendered; the consoles
   link to it). The Counselor's Log is read-only and restricted — no
   counseling content, no entries rendered, no form.
3. **Viewscreen** — the single answer surface. Eve's answers, Mira's
   search results, and log entries present on one viewscreen, one
   focus at a time; everything else on the bridge dims ("stays quiet")
   while the viewscreen speaks. Mounted once at App level.

## §2. The data question, decided in the patch (read this first)

The dev-server is a hosted artifact: its server cannot read the VM's
V3 SQLite file at runtime, and the ship must work offline anyway. So
the slim index and the log seeds ship **inside the build as data**:
`export-slim-data.py` (in this folder) exports them from V3
**read-only** (URI `mode=ro`, SELECT only) into two JSON snapshots.
The artifact never reads V3 at runtime. Re-run the exporter to
refresh after any V3 re-stage; the live MSSQL home is still blocked
(USS-1437, no target) — everything reads V3 SQLite staging today,
and this patch does not invent a live DB.

- `slim-search-index.json` — 3,101 rows, compact arrays
  `[kind, title, key, stableKey, location, snippet, rankWeight]`,
  1,036 KB. Kind counts verified: Story 3,019 · Room 16 · Track 27 ·
  PhotoEvent 14 · Crew 12 · SuperAdmin 3 · Database 10. Max snippet
  163 chars (limit 256).
- `shiplog-entries.json` — 18 rows, 9.5 KB. Eve 12 (circles 1–12),
  Ani 6 (circles 1, 2, 3, 4, 10, 11), all M5, all Seed, stardate
  `146026.1202`, log date 2026-12-02.

The runtime query log is the dev-server's own session/log store:
new `search_log` table in the dev-server's `app.db` (via the space's
own migration flow — never sqlite by hand). V3's `dbmgmt_search_log`
stays at 0 rows; this patch writes nothing to V3 at all.

## §3. Apply — dev-server (fullstack, the live home)

Order matters. All paths under
`~/workspace/ts-spaces/uss-nimitz-fury-dev-server/`:

1. Copy `slim-search-index.json` → `client/src/data/slim-search-index.json`
   and `shiplog-entries.json` → `client/src/data/shiplog-entries.json`.
2. Copy `code/slimSearch.ts` → `client/src/slimSearch.ts`,
   `code/shipLogConsoles.tsx` → `client/src/shipLogConsoles.tsx`,
   `code/viewscreen.tsx` → `client/src/viewscreen.tsx`.
3. Apply `code/server-patch.ts` to `server/src/schema.ts` (two tables)
   and `server/src/actions.ts` (three actions: `logSearchQuery`,
   `submitLogDraft`, `interpretSearchQuery`) — insertion points are
   written in the file. Run the space's migration flow for the tables.
4. Apply `code/app-wiring.md` W1–W7 to `client/src/App.tsx`
   (anchored edits — re-check each anchor against the rebuilt file;
   if an anchor no longer matches, stop and re-read instead of
   guessing) and the CSS in §6 to `client/src/theme.css`.
5. `bun run typecheck` in the space. Build only through the
   web-artifact tools (never `bun run build`, never hand-edit
   `.space-build/` — space AGENTS.md).

## §4. Apply — static dev mirror (presentation only)

The mirror is `~/workspace/ts-spaces/uss-nimitz-fury-dev/index.html`
(single file, no server):

1. Copy `slim-search-index.json` + `shiplog-entries.json` + 
   `code/static-mirror.js` next to `index.html` as sibling files.
2. Add to `index.html`: a `<section id="viewscreen" hidden>` at the
   top of the Bridge content; a `<form id="ship-search-form">` with
   `<input id="ship-search">`; a log-consoles block with
   `#log-entity` / `#log-mission` / `#log-circle` selects,
   `<ul id="log-entries">`, and a `#log-note-form` with `#log-note`
   + `#log-note-held` (hidden); `data-viewscreen-quiet` attributes on
   the sections that dim; `<script src="static-mirror.js">` at the
   end. The Counselor's Log notice is static text (same wording as
   the dev-server component).
3. **Drafts on the mirror are a local hold only** — no server store
   exists there, so a note is held on the page and the UI says so
   plainly. The dev-server is the live home for notes.

## §5. Probe checklist (after apply, before any publish)

Desktop + phone width, zero console errors, no broken images, no
overflow. Search "mira" → Seat 2 — Mira present, ≤10 results, each a
link; "sqa" → 10 results; nonsense query → "Nothing on board matches
that yet" (viewscreen and inline block say the same thing); log
consoles filter Eve / Ani / M5 / Circle 3; a draft note submits and
shows the held message; viewscreen shows an Eve reply, a search, and
a log entry one at a time with the rest of the page quieted; the
Counselor's Log shows its restriction notice and no entries.
Confirm `search_log` in the dev-server's app.db gained exactly the
probe queries (via the artifact's own data tooling) and V3's
`dbmgmt_search_log` is still 0 rows. **Do not publish** — publish is
the Captain's tap.

## §6. Deliberate decisions and honest notes (for the Captain)

- **Level 2 / Level 3 rooms are excluded from visitor search.**
  The slim index contains them as Room rows, but POV §4.1 says
  Levels 2–3 have no visitor surface at all — not gated, absent. The
  filter is at query time in `slimSearch.ts` (one flag lifts it for a
  Captain-only build); the rows stay in the snapshot.
- **TBD seats show no duties.** The staged index carries a role line
  on some TBD seats (e.g. Seat 10 "Bartender / Listener"). The patch
  replaces it with "Station unassigned — awaiting the Captain's
  naming." The index data itself is unchanged; the Captain may want
  the role lines corrected at the source.
- **Tier beats rank, by design.** A prefix story match outranks a
  contains crew/room match even though crew/rooms carry higher
  RankWeight (verified: "mira" returns the story first, then
  "Seat 2 — Mira"; "bridge" returns 10 prefix story matches and the
  "The Bridge" room is crowded out of the top 10). That is the spec's
  ordering (match tier, then RankWeight) — flagged here because a room
  can be crowded out by 10 story matches. If the Captain wants rooms
  to always surface, that is a ranking change, not a bug fix.
- **"st paul" returns 0 rows in the slim index.** The memory story
  "St. Paul's" is in the TTS corpus, not in the slim index under that
  string. Zero-result is the correct behavior for the index as staged;
  filling it is an indexing decision, not a search fix.
- **No inference runs on the default path.** `interpretSearchQuery`
  exists but `SEARCH_INTERPRETATION_ENABLED = false`; the bar is
  plain matching until the Captain turns it on. Usage capped.
- **Ask Eve already exists in the artifact** (`askEve` action via the
  space's inference). This patch does not replace it; it routes Eve's
  replies onto the viewscreen (W3). The PopRouter/OpenRouter free-model
  route from the connectors doc is the documented gateway for the
  wider build; the artifact's inference route is what the dev-server
  actually runs today — stated, not conflated.

## Files in this folder

| File | What it is |
|---|---|
| `patch-apply.md` | This file — status, decisions, apply steps |
| `verification-2026-12-02.md` | The verification queries and their results |
| `export-slim-data.py` | Read-only V3 → JSON exporter (re-run to refresh) |
| `slim-search-index.json` | Slim index snapshot, 3,101 rows |
| `shiplog-entries.json` | Ship's-log seed snapshot, 18 rows |
| `code/slimSearch.ts` | Client search module (normalize / tier / rank / top 10 / links) |
| `code/shipLogConsoles.tsx` | Log consoles + draft-note form |
| `code/viewscreen.tsx` | Viewscreen component (single answer surface) |
| `code/server-patch.ts` | `search_log` + `log_drafts` schema and actions |
| `code/app-wiring.md` | Anchored App.tsx edits W1–W8 + CSS |
| `code/static-mirror.js` | Vanilla-JS search + logs + viewscreen for the static mirror |

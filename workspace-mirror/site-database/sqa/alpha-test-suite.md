# Alpha test suite — pianomanuel.com site-database demo

Staged SQA test suite for the Alpha demo at `~/workspace/site-database/`
(`site.db` + `demo.html`, built by `build_site_db.py`). "Alpha" here is the
pre-promotion gate: every case must pass before any talk of promotion.

Standing rule: no invented biography. Every expected result below was verified
against the actual artifacts on 2026-09-29; expected text is quoted from the
database, never composed.

## Database cases

### ALPHA-001 — Database file passes integrity check
- **Objective:** `site.db` is a healthy SQLite database.
- **Steps:** Open `~/workspace/site-database/site.db` read-only; run
  `PRAGMA integrity_check`.
- **Expected result:** Returns `ok`.

### ALPHA-002 — Row counts match the build manifest
- **Objective:** No rows lost or duplicated between builder and database.
- **Steps:** `SELECT COUNT(*)` from `site_pages`, `memories`, `music_works`.
- **Expected result:** 4 site_pages, 10 memories, 2 music_works.

### ALPHA-003 — Schema matches the builder definition
- **Objective:** Tables and keys are exactly what `build_site_db.py` declares.
- **Steps:** Read `sqlite_master` for the three tables.
- **Expected result:**
  - `site_pages(slug TEXT PRIMARY KEY, title, section, summary, status)`
  - `memories(id INTEGER PRIMARY KEY, title, era, body, joy_marker, source)`
  - `music_works(id INTEGER PRIMARY KEY, title, kind, note)`

### ALPHA-004 — Content fidelity spot-check (memory text)
- **Objective:** Viewer/database text matches the builder source verbatim; no
  invented wording.
- **Steps:** `SELECT body FROM memories WHERE title = 'St. Stephen''s'`.
- **Expected result:** Exactly
  `Eighteen years full-time music director — a great career.`

### ALPHA-005 — All memories carry the source tag
- **Objective:** Every memory is traceable to Robert's own words.
- **Steps:** `SELECT DISTINCT source FROM memories`.
- **Expected result:** Exactly one value:
  `my_life_2026.docx (Robert's words)`.

### ALPHA-006 — Joy-marker count
- **Objective:** The Timeline of Joy markers survived the build.
- **Steps:** `SELECT COUNT(*) FROM memories WHERE joy_marker = 1`.
- **Expected result:** 6.

### ALPHA-007 — Builder is re-runnable
- **Objective:** The demo can be rebuilt from scratch deterministically.
- **Steps:** Run `python3 build_site_db.py` in `~/workspace/site-database/`.
- **Expected result:** Exit 0; prints the table counts; `demo.html` rewritten
  with identical row counts (4 / 10 / 2).

## Viewer cases (`demo.html`)

### ALPHA-008 — Navigation structure
- **Objective:** The slanted menu exposes all four panes and they map 1:1.
- **Steps:** Inspect the page source for `data-pane` buttons and
  `section#pane-*` elements.
- **Expected result:** Four buttons — `database`, `memories`, `music`,
  `sitemap` — each with a matching `<section id="pane-<name>">`; the
  `database` pane is active on load.

### ALPHA-009 — Search box present and wired
- **Objective:** Memory search control exists and filters the list.
- **Steps:** Confirm `input#search` exists; confirm an `input` event listener
  is registered on it; type a filter term.
- **Expected result:** Search box present with placeholder "Search memories…";
  typing filters the rendered memory cards (match on title + era + body,
  case-insensitive).

### ALPHA-010 — Staged / not-published labeling
- **Objective:** Nobody can mistake the demo for a published site.
- **Steps:** Read the header stamp and the footer text.
- **Expected result:** Header stamp reads `STAGED DEMO · NOT PUBLISHED`;
  footer reads `Staged demo for Robert · private · data:
  my_life_2026.docx (his words), resume & SoundCloud (verified)`.

### ALPHA-011 — No-JavaScript behavior is known and documented
- **Objective:** Degraded behavior without JS is a recorded limitation, not a
  surprise.
- **Steps:** Open `demo.html` with JavaScript disabled.
- **Expected result (observed 2026-09-29):** Memory, music, and site-map lists
  render empty (they are populated by script); the Database pane's static text
  remains. No `<noscript>` notice is present — recorded here as a known
  limitation.

### ALPHA-012 — Embedded viewer data matches the database
- **Objective:** What the page shows is what the database holds.
- **Steps:** Parse the embedded JSON `DATA` object in `demo.html`; compare
  counts and one body string against `site.db`.
- **Expected result:** 4 pages, 10 memories, 2 works — identical to the
  database; e.g. the embedded "St. Stephen's" body is identical to the DB
  value quoted in ALPHA-004.

### ALPHA-013 — No PHI and no invented biography in viewer data
- **Objective:** The demo carries nothing private and nothing fabricated.
- **Steps:** Scan the embedded JSON for contact details, health terms, or
  person names not present in the source docx or verified resume/SoundCloud
  facts.
- **Expected result:** None found. All person names trace to
  `my_life_2026.docx`; music facts trace to the verified resume and
  SoundCloud profile.

## Execution record

| Date | Executor | Result |
|---|---|---|
| 2026-09-29 | SQA pre-pass (read-only verification) | All expectations above confirmed against the artifacts; suite staged, not yet formally executed |

Formal execution is assigned to the minion roster in `minions-universe.md`.
Promotion talk only after every case passes and Robert taps approval.

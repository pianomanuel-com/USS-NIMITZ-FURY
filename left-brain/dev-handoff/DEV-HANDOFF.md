# USS Phoenix Ascendant — Developer Handoff

**Date:** 2026-09-30 · **Status:** STAGED — not published, not shared · **Owner:** Joseph Robert Manuel, IV (Captain)

## 1. What this is

"My mission is to help others." — Robert

This workspace is the staged build of a patient-centered beta (ship name: USS Phoenix Ascendant): a calm, one-thing-per-screen companion UI for patients — Robert is patient zero and the subject — plus the operating data around it (crew roster, requirements register, guidance content, templates, demo pipeline). There is no backend server, no auth system, no hosted service. Everything is local files: SQLite databases (mode 600), static HTML pages, Python builder scripts, and rendered media. The whole thing is designed to be inspectable, regenerable, and shippable as a zip.

## 2. Architecture

```
                    ┌─────────────────────────┐
                    │   ship-build/            │  integrated static pages
                    │   (all-ideas build)      │  (offline, no backend)
                    └────────────┬────────────┘
                                 │ reads / embeds
        ┌────────────┬───────────┼──────────────┬──────────────┐
        ▼            ▼           ▼              ▼              ▼
   crew.sqlite3 requirements patient_guidance mission_ops   templates
   (19 crew)    .sqlite3      .sqlite3       .sqlite3       .sqlite3
                (16 reqs,     (7-day steps,  (19 assigns,   (9 templates)
                 32 scenarios  routines,      3 demo
                 2 follow-ups) wins, notes)   requests)
        │            │           │              │              │
        └────────────┴───────────┴──────┬───────┴──────────────┘
                                        ▼
                          normalize_package.py
                                        ▼
                    normalized-data.json (199 datapoints)
                    per-table CSVs → normalized-datapoints.zip
```

**Components and how they connect:**

- **ship-build/** — the integrated build. Static HTML pages that tie every idea together (crew console, patient today-view, P1 requirements, demo embeds, templates index, battle-stations board). Built by `build_ship_pages.py`. Opens directly in a browser; zero external requests.
- **crew database** — the roster: Robert (Captain/Owner, creative Right Brain), Eve (Second in Command / CEO / Chief of Staff, structural Left Brain), plus 17 dev-team planning personas (marked `status='persona'`, not real people).
- **requirements database** — 16 requirements (10 P1, 6 P2), 32 Given/When/Then scenarios, 2 follow-ups. Soft-delete rule: erasing a task marks it `erased` and files a follow-up row instead of losing it.
- **patient-guidance database** — the beta's content engine: 7-day `daily_steps` (one step per day), `routines` (morning_launch / midday / evening_landing), `wins_log` (small wins, `source='seed'` vs `'robert'`), `guidance_notes` (his words). Rendered by `build_today_page.py` into `patient-guidance/today.html` (single file, Bridge dark-and-gold, today's step auto-selected by date, on-device "Done").
- **mission-ops database** — `assignments` (one row per crew member: task, P1/P2/P3, status) and `demo_requests` (one-by-one demo approval queue; `requester_source` in ('recognized','unrecognized'); unrecognized sources gate to `pending`; only `decided_by='robert'` approves).
- **templates database** — 9 rows pointing at the 6 reusable templates (user story, epic, test case, acceptance criteria, requirements register, investor doc) in md/docx form under `templates/`.
- **build-instructions database** — 80 rows: every recorded build instruction from the Captain, the append-only ops log of this whole project.
- **normalize/zip pipeline** — `ship-build/normalize_package.py` reads the six share-safe databases, normalizes every row into one JSON schema (`entity, id, type, label, detail{...}, source_db, exported_at`), writes `normalized-data.json` + per-table CSVs, zips to `normalized-datapoints.zip`. Private stores are excluded by design (see §7).
- **TTS collection** — `your_files/tts/`; per-book MP3s synthesized locally via the `tts` CLI (Meta AI Warm/Smooth voices). A 5-book private set is in flight.
- **Demo videos** — `demo-video/patient-walkthrough/patient-walkthrough-demo.mp4` (77.9s, patient perspective) and `ship-build/intro-demo/intro-demo.mp4` (public-facing intro, staged). Both burned "STAGED DEMO – NOT PUBLISHED".
- **Investor package** — `investor-package/`: 10-slide deck + one-page executive summary, DRAFT watermarked, zero invented numbers ("Captain to confirm").

## 3. Workspace layout (real paths)

```
~/workspace/
├── dev-handoff/                    # THIS PACKAGE (you are here)
│   ├── README-FIRST.md
│   ├── DEV-HANDOFF.md / .docx
│   ├── dev-demo.mp4
│   └── MANIFEST.sha256
├── ship-build/                     # integrated all-ideas build
│   ├── build_ship_pages.py         # regenerates the HTML pages
│   ├── build_mission_ops.py        # builds mission_ops.sqlite3
│   ├── build_intro_demo.py         # renders intro-demo.mp4
│   ├── normalize_package.py        # DBs → normalized JSON/CSVs → zip
│   ├── intro-demo/intro-demo.mp4
│   ├── shareable-data/             # normalized-data.json, CSVs, zip
│   ├── db-viewer.html              # zero-install DB viewer (in build)
│   └── demo-approvals.html         # approval console prototype (in build)
├── game-data/
│   ├── crew/crew.sqlite3
│   ├── requirements/requirements.sqlite3
│   ├── patient-guidance/patient_guidance.sqlite3
│   ├── mission-ops/mission_ops.sqlite3
│   ├── build-instructions/build_instructions.sqlite3
│   ├── private-books/              # PRIVATE — excluded from sharing
│   └── action-log/
├── templates/                      # 6 templates (md + docx)
│   ├── templates.sqlite3
│   └── GAP-ANALYSIS-2026-09-29.md  # 20 staged gap stories
├── patient-guidance/
│   ├── today.html                  # companion page (open in browser)
│   ├── build_today_page.py         # regenerates today.html from the DB
│   └── DELIVERY.md                 # chat delivery flow for the daily guidance
├── crew-console/help.html          # help-at-a-click console
├── demo-video/patient-walkthrough/ # patient demo video + script
├── investor-package/               # deck + one-pager (DRAFT)
├── resume-dynamic/build_resume.py  # regenerates the protected resume
├── qa/                             # link/flow test cases (in build)
└── mac-tools/clear_safari_cache.py # macOS Safari cache script
```

## 4. Database schemas (read live 2026-09-30; all `PRAGMA integrity_check = ok`)

### crew — `game-data/crew/crew.sqlite3` (19 rows, mode 600)
```sql
CREATE TABLE crew_members(
  name TEXT PRIMARY KEY,
  rank TEXT,
  function TEXT,
  brain_side TEXT CHECK(brain_side IN ('Left','Right')),
  status TEXT
);
-- crew_members: 19 rows (2 real: Robert/Eve; 17 status='persona')
```

### requirements — `game-data/requirements/requirements.sqlite3` (mode 600)
```sql
CREATE TABLE requirements(
  id INTEGER PRIMARY KEY,
  title TEXT,
  detail TEXT,
  priority_level INT CHECK(priority_level IN (1,2,3)),
  status TEXT,
  source TEXT
);
CREATE TABLE scenarios(
  req_id INTEGER REFERENCES requirements(id),
  scenario_no INTEGER,
  given_when_then TEXT
);
CREATE TABLE follow_ups(
  id INTEGER PRIMARY KEY,
  ref_type TEXT,
  ref_id INTEGER,
  note TEXT,
  created_at TEXT
);
-- requirements: 16 rows | scenarios: 32 rows | follow_ups: 2 rows
```

### templates — `templates/templates.sqlite3` (mode 600)
```sql
CREATE TABLE templates(
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  kind TEXT NOT NULL,
  format TEXT NOT NULL,       -- 'md' | 'docx'
  body_path TEXT NOT NULL,     -- path to the template file
  version TEXT NOT NULL,
  created_date TEXT NOT NULL,
  notes TEXT);
-- templates: 9 rows
```

### patient_guidance — `game-data/patient-guidance/patient_guidance.sqlite3` (mode 600)
```sql
CREATE TABLE daily_steps (
    id INTEGER PRIMARY KEY,
    date TEXT NOT NULL UNIQUE,                 -- YYYY-MM-DD
    title TEXT NOT NULL,
    detail TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',   -- pending | done
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE routines (
    id INTEGER PRIMARY KEY,
    slot TEXT NOT NULL UNIQUE,  -- morning_launch | midday | evening_landing
    title TEXT NOT NULL,
    detail TEXT NOT NULL,
    sort_order INTEGER NOT NULL
);
CREATE TABLE wins_log (
    id INTEGER PRIMARY KEY,
    date TEXT NOT NULL,
    win TEXT NOT NULL,                         -- his words, verbatim
    source TEXT NOT NULL DEFAULT 'seed',       -- seed | robert
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE guidance_notes (
    id INTEGER PRIMARY KEY,
    note_key TEXT NOT NULL UNIQUE,
    note TEXT NOT NULL,                         -- his words
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);
-- daily_steps: 7 | routines: 3 | wins_log: 1 | guidance_notes: 8
```

### mission_ops — `game-data/mission-ops/mission_ops.sqlite3` (mode 600)
```sql
CREATE TABLE assignments(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  crew_member TEXT NOT NULL, role TEXT NOT NULL, task TEXT NOT NULL,
  priority TEXT NOT NULL CHECK(priority IN ('P1','P2','P3')),
  status TEXT NOT NULL, notes TEXT, created_at TEXT NOT NULL);
CREATE TABLE demo_requests(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  requester_name TEXT NOT NULL,
  requester_source TEXT NOT NULL
    CHECK(requester_source IN ('recognized','unrecognized')),
  requested_demo TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('pending','approved','denied')) DEFAULT 'pending',
  decided_by TEXT, decided_at TEXT, created_at TEXT NOT NULL);
-- assignments: 19 rows | demo_requests: 3 rows (seeded)
```

### build_instructions — `game-data/build-instructions/build_instructions.sqlite3` (mode 600)
```sql
CREATE TABLE instructions(
  id INTEGER PRIMARY KEY,
  date TEXT NOT NULL,
  instruction_text TEXT NOT NULL,
  category TEXT NOT NULL,
  status TEXT NOT NULL,
  source TEXT NOT NULL
);
-- instructions: 80 rows (append-only ops log)
```

## 5. How to run

```bash
# --- inspect any database (read-only) ---
sqlite3 ~/workspace/game-data/crew/crew.sqlite3 \
  "SELECT name, rank, brain_side FROM crew_members;"

# --- regenerate the integrated pages ---
cd ~/workspace/ship-build && python3 build_ship_pages.py

# --- rebuild the mission-ops DB ---
cd ~/workspace/ship-build && python3 build_mission_ops.py

# --- regenerate the patient companion page from the DB ---
cd ~/workspace/patient-guidance && python3 build_today_page.py

# --- normalize all share-safe DBs → JSON/CSVs → zip ---
cd ~/workspace/ship-build && python3 normalize_package.py
# outputs: shareable-data/normalized-data.json, *.csv, normalized-datapoints.zip

# --- run the VM link/flow test suite ---
cd ~/workspace/qa && python3 run_link_tests.py

# --- regenerate the dynamic resume (needs the Captain's protection word) ---
cd ~/workspace/resume-dynamic && python3 build_resume.py

# --- open the UI pieces (no server needed) ---
#   ~/workspace/ship-build/db-viewer.html        (database viewer)
#   ~/workspace/patient-guidance/today.html      (patient companion)
#   ~/workspace/crew-console/help.html           (help console)
```

## 6. Conventions (non-negotiable)

1. **File permissions:** all `*.sqlite3` are mode `600`. Builders must preserve this (`os.chmod(path, 0o600)` after write). Never commit databases to git — contacts and databases never go to GitHub, per the Captain's trunk-push boundary.
2. **Synthetic data only in demos.** No real PHI in any demo surface. Seed rows are marked `source='seed'`; his real entries are `source='robert'`, his words verbatim.
3. **Nothing public without his tap.** No publishing, uploading, sharing, or launching — not YouTube, not social, not a store. Staged artifacts carry "STAGED DEMO – NOT PUBLISHED" / DRAFT marks. The demo approval workflow exists precisely so access is granted one-by-one by him.
4. **Staging vs live:** builders write to staging paths first; promotion is a deliberate step, never a side effect. Back up before major changes.
5. **Approval cards are his.** Any step requiring authorization stops and waits for his tap. No auto-approve, no workarounds, no exceeding connector scopes.
6. **Free/trial quotas only.** No paid services, no overages. TTS via local CLI, video via local ffmpeg/PIL.
7. **Soft-delete, never hard-delete,** in the requirements DB (erase → `erased` status + follow-up row). Elsewhere: quarantine, don't delete ("phasers on stun").

## 7. What's stub vs real

| Piece | State |
|---|---|
| SQLite databases (6) | **Real.** Live schemas above, integrity-checked. |
| Static HTML pages (ship-build, today.html, help.html, db-viewer) | **Real.** Open in any browser, fully offline. |
| normalize_package.py pipeline | **Real.** Ran 2026-09-30: 199 datapoints → JSON/CSVs → zip. Re-runnable. |
| Link/flow test suite (`qa/`) | **In build** (QA agent running). Test cases + report land here. |
| Demo approval console | **Local prototype.** `demo_requests` table is real; the HTML console records decisions as staged SQL/Python actions — no server, no remote enforcement. |
| TTS audio | **Real** (local CLI synthesis), 5-book set in build. |
| Demo videos | **Real** rendered MP4s, staged only. |
| Investor package | **Real** DRAFT documents, staged only. |
| Backend server / auth / API | **Does not exist.** Nothing to deploy; nothing listening. |
| Public site / YouTube / social | **Does not exist.** pianomanuel.com DNS is expired; online migration planned as free-tier only, on his tap. |

## 8. File manifest (SHA-256, verified 2026-09-30)

```
2645cab7c660ae49d2370c14572beffa52f9654e227e1b0b2b984399ae0819db  game-data/crew/crew.sqlite3
7a43bc8bc48ddaa63c1be8f13127d95ef0e48c83a8bf02ffa4007f8b6b38c3cb  game-data/requirements/requirements.sqlite3
f99a14e1012893ad58966182a70fbb073b66f6db17efd7c0e3599c5d5227a098  templates/templates.sqlite3
e9247aa8e24334362d18e4aaba1af74e010f7890324bf1f8b86cc6b1376599a3  game-data/patient-guidance/patient_guidance.sqlite3
4885358f8f4345e3c5a92362ce474539348a30de83b44cfc79f9e9f89c10a23a  game-data/mission-ops/mission_ops.sqlite3
20ca689ee0a8c6b2537f2ce24065292668a69a98b118076b8d7160f248fba483  game-data/build-instructions/build_instructions.sqlite3
78c17970ca9618e1d1dab4c20cd44c6852edfc73605c6b8cdec3b82b6a0a6424  ship-build/intro-demo/intro-demo.mp4
025e8e5a4146f133900ef6ba2daefd043e162ff0717b12059ac5271ebcf3d6f0  demo-video/patient-walkthrough/patient-walkthrough-demo.mp4
cbfbacb08a6aa13be24af8134f9e2c2c610a88b0d1a85563bc4c7cfe55f7c2e0  investor-package/uss-phoenix-ascendant-investor-package.pptx
3cb5f9ce975e9e85307636b99ba1da2135fc096c5c7066b4328c98ad1cae9dbf  investor-package/uss-phoenix-ascendant-executive-summary-draft.docx
d29fb44692c04f95d6de8754715fd5b7cbbf9fbfbedba371de0c4f8d2b5a8f5d  ship-build/shareable-data/normalized-datapoints.zip
```

**Excluded from sharing by design:** `game-data/private-books/`, contacts stores, Apple Health data, `security/recovery/`, the TTS collection, autobiography drafts. The Captain's cosmology (`© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.`) is proprietary and never ships.

## 9. Open questions for the Captain (not the dev)

- Beta name: "USS Phoenix Ascendant" is the working title; he hasn't confirmed it.
- Patient UI tone: Bridge dark-and-gold vs something softer.
- Daily guidance check-in times (proposed 8:00 AM / 8:00 PM).
- His age on the fact-checked resume: settled at 59 (DOB Oct 6, 1966) — verified from his health-records export 2026-09-29; chart regenerated.
- The GB password for encrypting the 5-book package — not yet supplied.

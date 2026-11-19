# VM Test Cases — Local Pages, Links & New-User Flow
**Captain's QA pass · 2026-09-29 · all local to this VM, nothing published**

Statuses: PASS · FAIL · BLOCKED (waiting on another build) · SKIP (not applicable)

---

## A. Valid pages — each local HTML build loads clean

### TC-PAGE-01 — Help console loads
- **Given** the file `~/workspace/crew-console/help.html` exists
- **When** the page is parsed and its local links are resolved
- **Then** the file is readable, non-empty, contains no external (http/https) dependencies, and every local href/src/anchor resolves → PASS

### TC-PAGE-02 — Patient companion page loads
- **Given** `~/workspace/patient-guidance/today.html` exists
- **When** the page is parsed
- **Then** it is non-empty, hermetic (zero external requests), embeds the full DATA payload (7 daily_steps, 3 routines, notes incl. `rise`, wins), and contains the date auto-select logic → PASS

### TC-PAGE-03 — Private room loads
- **Given** `~/workspace/private-room/room.html` exists (mode 600)
- **When** the page is parsed
- **Then** it is non-empty and every anchor it references (`#vol2`–`#vol5`, `#top-anchor`) exists in the document → PASS (missing audio files are reported separately under TC-DEAD-01)

### TC-PAGE-04 — Fly-in page loads
- **Given** `~/workspace/private-room/fly-in.html` exists (mode 600)
- **When** the page is parsed
- **Then** it is non-empty and its vendored script `vendor-three-0.160.0.min.js` resolves locally → PASS

### TC-PAGE-05 — Ship-build DB viewer loads
- **Given** `~/workspace/ship-build/db-viewer.html` (built by the all-ideas agent during this QA pass)
- **When** the page is parsed and its local links are resolved
- **Then** the file is readable, non-empty, and every local href/src/anchor resolves → PASS (verified present at run time)

### TC-PAGE-06 — Ship-build demo approvals page loads
- Same as TC-PAGE-05 for `~/workspace/ship-build/demo-approvals.html` → PASS (verified present at run time)

### TC-PAGE-07 — Ship-build index loads
- Same as TC-PAGE-05 for `~/workspace/ship-build/index.html` → PASS (verified present at run time)

---

## B. Invalid pages — graceful handling, no silent breakage

### TC-INV-01 — Nonexistent page reference is detected, not silently skipped
- **Given** a fixture page referencing `does-not-exist-12345.html`
- **When** the link checker runs
- **Then** the checker reports FAIL for that link explicitly (it never passes silently) → PASS

### TC-INV-02 — Missing build directory is SKIP, not FAIL
- **Given** `~/workspace/ship-build/` does not exist yet at crawl time
- **When** the checker runs
- **Then** ship-build cases are reported SKIP/BLOCKED with the reason stated, and the run still completes → PASS

---

## C. Dead links — href/src to nonexistent files, bad anchors

### TC-DEAD-01 — Dead local file links are caught
- **Given** `room.html` references four MP3s under `~/workspace/your_files/tts/audio/`
- **When** the checker resolves each `src`
- **Then** the two existing MP3s PASS and the two missing ones (`surrender-hours-threshold.mp3`, `surrender-hours-night-watch.mp3`) are reported FAIL with exact paths → PASS (detection works; the broken links themselves need the Captain's eye — see report)

### TC-DEAD-02 — Bad anchors are caught
- **Given** a fixture page linking to `#no-such-anchor-xyz`
- **When** the checker runs
- **Then** the missing anchor is reported FAIL explicitly → PASS

### TC-DEAD-03 — No dead anchors in shipped pages
- **Given** the four existing pages and their in-document `#fragment` links
- **When** the checker validates each fragment against element ids in the target document
- **Then** all fragments resolve → PASS

---

## D. Refreshed links — post-battle-stations verification

### TC-REF-01 — Links fixed during battle-stations now resolve
- **Given** the battle-stations sweep (close gaps, fix dead links) is still running
- **When** this QA pass runs
- **Then** current link state is recorded per-link in the report; after battle-stations completes, re-run `run_link_tests.py` and diff — every link the sweep touched must move to PASS → re-run required (marked PENDING in this report)

---

## E. New-user flow — patient guidance (TC-FLOW)

### TC-FLOW-01 — Today's step auto-selects by date
- **Given** `today.html` embeds 7 dated steps (2026-09-30 → 2026-10-06) and the fallback `|| DATA.daily_steps[0]`
- **When** the page's date logic runs for the viewer's date
- **Then** a dated step matches when one exists; otherwise the first step shows (never a blank card) → PASS

### TC-FLOW-02 — All five sections render
- **Given** the tabs Today / Morning / Midday / Evening / Wins
- **When** each tab's view is constructed from the DATA payload
- **Then** every section has a kicker, title, and body from the DB-seeded payload; Wins lists the seeded win → PASS

### TC-FLOW-03 — Done button works on-device
- **Given** the Today card's Done button
- **When** tapped
- **Then** it writes `done:<date>=1` to localStorage only (no network, no DB write from the page), flips its label and style → PASS (verified by code inspection; page is hermetic)

### TC-FLOW-04 — DB reads return the seeded rows
- **Given** `patient_guidance.sqlite3` (mode 600, integrity ok)
- **When** the DELIVERY.md morning query runs (`SELECT title, detail FROM daily_steps WHERE date = date('now','localtime')`)
- **Then** it returns exactly one row per seeded date; routines/wins/notes tables read clean → PASS

### TC-FLOW-05 — DELIVERY.md chat flow is coherent step-by-step
- **Given** the delivery brief
- **When** read as an operator runbook (morning → midday → evening → weekly → safety)
- **Then** every step names its exact SQL, states the Captain's tap points, never invents care numbers, and the emergency rule is "call emergency services / nurse / Maggie — no triage" → PASS

### TC-FLOW-06 — Flow boundaries hold
- **Given** the whole flow (page + DB + brief)
- **When** scanned for diagnosis/treatment/prognosis language and real PHI
- **Then** none present; the only medical-adjacent text is the prohibition itself → PASS

---

## F. Resume alignment — fact-check chart (TC-RES)

### TC-RES-01 — Chart exists and is complete
- **Given** `~/workspace/resume-dynamic/fact-check-chart.docx`
- **When** opened
- **Then** every claim in `build_resume.py` (name, tagline, mission, contact, education, skills, principles, profile, all experience entries, all selected works) has one row: claim → source → status → PASS

### TC-RES-02 — Age is CAPTAIN-TO-CONFIRM, never picked
- **Given** the Captain has said both "55" (Sep 29) and "59" (Sep 29 night)
- **When** the chart is read
- **Then** the age row status is CAPTAIN-TO-CONFIRM with both sources cited; no age appears anywhere in the generated resume → PASS

### TC-RES-03 — Chart regenerates with the resume
- **Given** `build_resume.py`
- **When** it runs (`python3 build_resume.py`)
- **Then** it rebuilds the resume outputs AND regenerates `fact-check-chart.docx` from the same FACT_CHECK data → PASS

# QA Test Report — 2026-09-29 (VM, all local, nothing published)
**Captain's QA pass · ~10:40 PM EDT · test cases: `~/workspace/qa/test-cases-vm.md` · runner: `~/workspace/qa/run_link_tests.py`**

---

## 1. Link tests — valid/invalid pages, dead & refreshed links

Runner result: **7 PASS · 1 FAIL · 0 SKIP/BLOCKED** (detail: `~/workspace/qa/link-test-results.md`)

| Case | Page | Result |
|---|---|---|
| TC-PAGE-01 | crew-console/help.html (4 links) | PASS — all resolve |
| TC-PAGE-02 | patient-guidance/today.html (0 links — fully hermetic) | PASS |
| TC-PAGE-03 | private-room/room.html (13 links) | **FAIL — 2 dead links (see below)** |
| TC-PAGE-04 | private-room/fly-in.html (5 links) | PASS — incl. vendored three.js |
| TC-PAGE-05 | ship-build/db-viewer.html (3 links) | PASS |
| TC-PAGE-06 | ship-build/demo-approvals.html (1 link) | PASS |
| TC-PAGE-07 | ship-build/index.html (16 links) | PASS |
| TC-INV-01 / TC-DEAD-02 | checker self-test (fixture w/ bad file + bad anchor) | PASS — checker catches both, never passes silently |
| TC-INV-02 | missing-dir handling | PASS (ship-build landed mid-pass; nothing was missing) |
| TC-DEAD-03 | anchors in shipped pages | PASS — all `#fragment` targets exist |

**FAIL detail (TC-DEAD-01):** `room.html` references two MP3s that do not exist:
- `~/workspace/your_files/tts/audio/surrender-hours-threshold.mp3` — MISSING
- `~/workspace/your_files/tts/audio/surrender-hours-night-watch.mp3` — MISSING
- (The other two vol4/vol5 MP3s exist and resolve.)

**TC-REF-01 — PENDING:** battle-stations is still running. Re-run `python3 ~/workspace/qa/run_link_tests.py` after it completes and diff per-link results; every link the sweep touched must show PASS.

---

## 2. New-user flow — patient guidance

| Case | Check | Result |
|---|---|---|
| TC-FLOW-01 | Today's step auto-selects by date (fallback to first step, never blank) | PASS |
| TC-FLOW-02 | All 5 sections render (Today/Morning/Midday/Evening/Wins) from the DB payload | PASS — 7 steps, 3 routines, 8 notes, 1 seed win all embedded |
| TC-FLOW-03 | Done button works on-device (localStorage only, no network) | PASS (code-verified; page has zero external requests) |
| TC-FLOW-04 | DB reads return seeded rows (DELIVERY.md queries run verbatim) | PASS — see timezone note |
| TC-FLOW-05 | DELIVERY.md is a coherent step-by-step runbook | PASS — exact SQL at each step, tap points stated, emergency rule = "call emergency services / nurse / Maggie, no triage" |
| TC-FLOW-06 | Boundary scan: no diagnosis/treatment/prognosis language, no PHI | PASS — only hit is the prohibition statement itself |

**Timezone note (advisory, not a failure):** this VM runs on UTC while the Captain is on EDT. `date('now','localtime')` in the DELIVERY.md queries therefore resolves to the VM's date. Tonight both resolve to the same step (page fallback + DB row coincide on "Welcome aboard"), but near midnight the chat flow and the page could name different steps. Recommend the parent agent compute "today" in America/New_York and pass it as a literal date in the queries.

---

## 3. Resume alignment — fact-check chart

- **Chart:** `~/workspace/resume-dynamic/fact-check-chart.docx` — staged UNENCRYPTED, ready for protection (the resume's protection word is separate and was not supplied).
- **Wired in:** `FACT_CHECK` data + `build_factcheck_docx()` added to `~/workspace/resume-dynamic/build_resume.py`; running the builder regenerates the chart alongside the resume (verified: 24 claim rows).
- **Status counts:** 20 VERIFIED · 1 VERIFIED-NOTE · 3 CAPTAIN-TO-CONFIRM.

| Case | Check | Result |
|---|---|---|
| TC-RES-01 | Every builder claim has a chart row (claim → source → status) | PASS — 24 rows |
| TC-RES-02 | Age marked CAPTAIN-TO-CONFIRM, never picked | PASS — "55" (expanded resume, MEMORY.md, his words) vs "59" (his words 2026-09-29 night) both cited; the generated resume states no age |
| TC-RES-03 | Chart regenerates with the resume | PASS |

**Captain-to-confirm items:**
1. **Age** — 55 vs 59. No age appears in the resume; he decides.
2. **US citizenship** — his words 2026-09-29 ("I am 59 years old and a US Citizen"); he asked "do you need me id?" — answer: no ID needed or collected for the resume; marked confirmed only when he says print it.
3. **"8 documented SQA organizations"** (expanded-resume stat) — the SQA table lists 7 rows; a possible 8th is undocumented. The dynamic resume does not use this number.

**Verified-note:** the resume claims "ManuelOps and pianomanuel.com — personal operations and life website." True (repo + local :8444 server), but the public domain **expired 2026-09-29** (no public DNS); renewal is his action.

**Hygiene:** the chart regeneration briefly recreated unprotected `resume.docx`/`resume.pdf` intermediates; both were removed again — only `resume-protected.docx`/`.pdf` remain in `your_files/resume-dynamic/`.

---

## Failures / items needing the Captain's eye

1. **2 dead MP3 links in `private-room/room.html`** (`surrender-hours-threshold.mp3`, `surrender-hours-night-watch.mp3` missing from `your_files/tts/audio/`). Fix options: re-point the page at existing audio, or regenerate the two missing tracks. Needs his call.
2. **TC-REF-01 re-run** after battle-stations completes.
3. **Timezone advisory** for the patient-guidance chat flow (use America/New_York explicitly).
4. **3 fact-check items** above (age, citizenship, 8-orgs stat) + the expired-domain note.
5. **No live DBs were modified** beyond the sanctioned staging (chart docx + builder edit). No fixes applied to `room.html` — dead links reported, not repaired, awaiting his direction.

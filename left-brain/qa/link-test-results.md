# Link Test Results — 2026-09-29

## Self-test (TC-INV-01, TC-DEAD-02)
Checker correctly flags bad file + bad anchor, passes good links: **PASS**

## TC-PAGE-01 — `~/workspace/crew-console/help.html`
**PASS** — 4 links checked

- all 4 local links resolve

## TC-PAGE-02 — `~/workspace/patient-guidance/today.html`
**PASS** — 0 links checked


## TC-PAGE-03 — `~/workspace/private-room/room.html`
**FAIL** — 13 links checked

- [FAIL] `../your_files/tts/audio/surrender-hours-night-watch.mp3` (local) — target missing: /home/hatch/workspace/your_files/tts/audio/surrender-hours-night-watch.mp3
- [FAIL] `../your_files/tts/audio/surrender-hours-threshold.mp3` (local) — target missing: /home/hatch/workspace/your_files/tts/audio/surrender-hours-threshold.mp3

## TC-PAGE-04 — `~/workspace/private-room/fly-in.html`
**PASS** — 5 links checked

- all 5 local links resolve

## TC-PAGE-05 — `~/workspace/ship-build/db-viewer.html`
**PASS** — 3 links checked

- all 3 local links resolve

## TC-PAGE-06 — `~/workspace/ship-build/demo-approvals.html`
**PASS** — 1 links checked

- all 1 local links resolve

## TC-PAGE-07 — `~/workspace/ship-build/index.html`
**PASS** — 16 links checked

- all 16 local links resolve

---
**Totals: 7 PASS · 1 FAIL · 0 SKIP/BLOCKED**

Re-run after battle-stations completes to verify refreshed links (TC-REF-01).

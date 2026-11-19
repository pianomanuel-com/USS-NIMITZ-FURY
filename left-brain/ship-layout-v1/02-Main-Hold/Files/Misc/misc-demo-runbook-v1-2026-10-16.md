# 30-Minute Demo Runbook + Evidence Checklist
**Last verified against live build: Oct 16, 2026**

Serves the Nov 4 and Nov 8 windows. Public-safe evidence only — no Level 13 content anywhere in this runbook.

## The 30 minutes, beat by beat

**0:00–5:00 — The ship.** Open the live bridge site: https://pianomanuel.github.io/uss-nimitz-fury-site/ (verified live Oct 16, title "USS Nimitz Fury"). Walk the landing page. Proof: site loads, title correct, no broken links.

**5:00–12:00 — One thing per screen.** Demo the patient-centered flow: calm, single-action screens built for cognitive disability. Proof: bridge site pages render; keeper repo `main` branch holds the working build.

**12:00–18:00 — The keeper.** Show the keeper repo (pianomanuel/uss-nimitz-fury, private). Latest commits on the parallel trunk: dedupe-consolidate fork active, prediction engine merged. Proof: git log shows dated commits; CI green on main.

**18:00–24:00 — Offline and sync.** Ship mode: local-first, syncs when connected. Proof: release log documents offline behavior; no network calls required for core flow.

**24:00–30:00 — The evidence trail.** Release gates: daily release book current, Jira stories traceable, Confluence audit pages live. Proof: dated release chapters; PMC issue numbers on screen.

## Evidence checklist

- [ ] Bridge site loads live (URL above) — checked Oct 16
- [ ] Keeper repo main branch: latest commit dated, CI status known
- [ ] No Level 13 or private content in any demo screen
- [ ] Release log current through demo date
- [ ] Every beat above has its proof named — no hand-waving

This runbook never drafts, files, or submits a grant application. That's your tap, separately.

# Confluence Page Tree — Design

**Space:** USS-NIMITZ-FURY
**Purpose:** Rework all PMC Jira into Confluence + written FDA / Legal codes for the normal yearly outside-agency audit.
**Date:** 2026-10-16 · **Authority:** Captain

## Tree

```
USS-NIMITZ-FURY (space home)
├── PMC Jira Archive (parent page)
│   ├── [SCIENCE] — 62 issues
│   ├── [BRIDGE] — 31 issues
│   ├── [SECURITY] — 28 issues
│   ├── [ENGINEERING] — 9 issues
│   ├── [SEC] — 5 issues
│   ├── [DATA] — 3 issues
│   ├── [COMMS] — 3 issues
│   ├── [WEB] — 2 issues
│   ├── [MUSIC] — 2 issues
│   ├── [NIMITZ] — 2 issues
│   ├── [SHIP] — 2 issues
│   ├── [SQA] — 1 issue
│   ├── [LORE] — 1 issue
│   ├── [TTS] — 1 issue
│   ├── [HEALTH] — 1 issue
│   ├── [MEDIA] — 1 issue
│   └── MISC (untagged) — 258 issues
├── FDA Compliance Code (top-level page)
└── Legal Code — Yearly Audit (top-level page)
```

## Notes

- Jira remains the system of record for live sprint work; Confluence holds the durable written record for audit.
- PMC-615 ("30-min introduction to the MISSION (toBoldyGo)") was created 2026-10-16 after the inventory export — add it to the MISC child page when pasting.
- File sources in `~/workspace/confluence-rework/jira-pages/` are named `group-<tag>.md` — paste each as a child of "PMC Jira Archive".
- Per AGENTS.md: Confluence's rich editor defeats automation — paste markdown, which Confluence auto-converts.

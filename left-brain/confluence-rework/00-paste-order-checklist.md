# Paste-Order Checklist — Jira → Confluence

**Space:** USS-NIMITZ-FURY · **Date:** 2026-10-16
Paste markdown into Confluence (it auto-converts). Create pages in this order:

## 1. Top-level pages (create first)

- [ ] `FDA Compliance Code` ← paste [03-fda-compliance-code.md](sandbox://workspace/confluence-rework/03-fda-compliance-code.md)
- [ ] `Legal Code — Yearly Audit` ← paste [04-legal-code-yearly-audit.md](sandbox://workspace/confluence-rework/04-legal-code-yearly-audit.md)

## 2. PMC Jira Archive (parent page)

- [ ] Create parent page `PMC Jira Archive` ← paste [02-jira-inventory.md](sandbox://workspace/confluence-rework/02-jira-inventory.md)

## 3. Child pages of PMC Jira Archive (17, any order)

Paste each `jira-pages/group-*.md` file as a child page of `PMC Jira Archive`:

- [ ] [SCIENCE] — group-science.md (62 issues)
- [ ] [BRIDGE] — group-bridge.md (31)
- [ ] [SECURITY] — group-security.md (28)
- [ ] [ENGINEERING] — group-engineering.md (9)
- [ ] [SEC] — group-sec.md (5)
- [ ] [DATA] — group-data.md (3)
- [ ] [COMMS] — group-comms.md (3)
- [ ] [WEB] — group-web.md (2)
- [ ] [MUSIC] — group-music.md (2)
- [ ] [NIMITZ] — group-nimitz.md (2)
- [ ] [SHIP] — group-ship.md (2)
- [ ] [SQA] — group-sqa.md (1)
- [ ] [LORE] — group-lore.md (1)
- [ ] [TTS] — group-tts.md (1)
- [ ] [HEALTH] — group-health.md (1)
- [ ] [MEDIA] — group-media.md (1)
- [ ] MISC (untagged) — group-misc-untagged.md (258) — **add PMC-615 here manually**

## 4. After pasting

- [ ] Verify 20 pages total (2 codes + 1 parent + 17 children).
- [ ] Verify child pages nest under `PMC Jira Archive`.
- [ ] Link the two code pages from the space home.
- [ ] Report back to the Captain: page URLs.

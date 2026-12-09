# Jira Payload — AI Exchange Epic (for browser creation)

**Project:** PMC (pianomanuel.atlassian.net) | **All issues:** To Do, Unassigned
**Authorization:** Robert explicitly directed Jira creation for this epic (2026-09-18).
**Method:** Create via SSO browser session (no Jira API/skill available to agents). Create the Epic first, then link each child to it.

---

## EPIC (Issue type: Epic)

**Summary:** AI Exchange — Concentric Circles of Joy

**Description:**
Robert's "Concentric Circles — Timeline of Joy" becomes a living AI exchange: his joy moments rendered as concentric circles, each annotated with how the Eve↔AI exchange carries that memory forward — memory archive, cross-AI sync (Eve↔Grok pattern), pianomanuel.com.

Scope: joy-circle data model, AI exchange protocol, private beta build, pre-release AI testing (V&V), code integration + integrity checks, online mirror environment (provisioning-gated, zero spend), blocker failure analysis, Robert's review and final beta sign-off.

Standing rules: zero cloud spend without Robert; V&V is the SQA lane (Ruth owns quality); every public sentence about Robert originates with Robert; no invented employees/finances/contacts/medical facts.

---

## CHILDREN (link each to the epic above) — X = 12

### 1. Story — Joy-circle data model
**Description:** Schema for joy moments: id, title (Robert's words only), era, joy-marker flag, AI-exchange annotation, source reference (my_life_2026.docx). 10 canonical moments seeded from Robert's document; no invented biography. Acceptance: every field traces to a line in his document.

### 2. Story — AI exchange protocol spec
**Description:** Extend the Eve↔Grok cross-AI sync precedent (ai/MANUELOPS_AI_CONTEXT.md pattern) to joy-circle content: shared context file convention, handoff format, conflict rules (Robert's words win), encryption (Robert holds keys). Acceptance: spec doc reviewed; no new credentials or connections created without Robert.

### 3. Task — Beta build: concentric circles web artifact (private)
**Description:** Build the private beta page (slug ai-exchange-concentric-circles-of-joy): concentric rings, one per joy moment, click/tap opens moment + AI-exchange annotation. Clean, professional, plain text, no emoji. Private — never shared publicly. Acceptance: all 10 moments present in Robert's words; page self-contained; no external fetches.

### 4. Task — Pre-release AI testing: content critique pass (V&V)
**Description:** Independent critique of the beta against Robert's standing rules: every public sentence originates with him; clean/professional; no medical claims; no conflation with lookalike names; no invented content. Log findings; fix or flag. Acceptance: critique report filed; all findings resolved or explicitly deferred by Robert.

### 5. Task — Pre-release AI testing: integrity checks
**Description:** Verify beta integrity: all content traces to my_life_2026.docx; no fabricated employees/finances/contacts; build control DB consistency; link/file integrity. Acceptance: integrity report with pass/fail per check.

### 6. Task — Pre-release AI testing: code integration check
**Description:** Verify the artifact integrates cleanly: self-contained page, no external network calls, inputs normalized (textContent only), no eval, honest security labeling. Acceptance: integration checklist signed off; vulnerabilities closed per Robert's standing security directive.

### 7. Task — Mirror environment spec + staged scripts (provisioning-gated)
**Description:** Prepare the parallel online mirror environment: full spec + scripts staged under vm-environments/mirror-online/, honoring the rev-1.04 triple gate (AZ_SUBSCRIPTION + AZURE_ALLOW_PROVISION=1 + --confirm). Dry-run default. ZERO spend, ZERO provisioning. Acceptance: dry-run test passes; gates verified to block.

### 8. Task — Mirror activation runbook
**Description:** Numbered plain-language checklist of exactly what Robert must do to activate the mirror: Azure signup, subscription ID, env exports, --confirm run, verification steps. Acceptance: runbook reviewed; a non-engineer can follow it.

### 9. Task — Blocker failure analysis (SpaceX-style)
**Description:** Blameless review of the 9 documented blockers: why each was blocked, telemetry, lesson, fix. Doc: blocker-failure-review.md. Doctrine: every failure is one step closer to the goal. Acceptance: review published to the goal workspace; patterns + countdown status current.

### 10. Task — Morning review packet: send beta to Robert in chat
**Description:** Assemble and send the review packet to Robert in chat: epic key + issue list, beta artifact, test/integrity results, mirror activation steps, failure-review highlights. He reviews, iterates, then final beta sign-off. Acceptance: packet delivered; his feedback captured.

### 11. Task — Final beta sign-off gate (Robert's release gate)
**Description:** Robert's explicit sign-off on the final beta — the release gate. Nothing ships without it. Acceptance: sign-off recorded with date; or feedback routed back to issues 3–6.

### 12. Story — Post-beta: public launch prep
**Description:** After sign-off: prepare the public path — pianomanuel.com alpha tie-in plan, Robert-authored copy only, security review (intrusion/cyber-attack testing per his standing vision). No public launch without his explicit direction. Acceptance: launch plan doc; zero public exposure until approved.

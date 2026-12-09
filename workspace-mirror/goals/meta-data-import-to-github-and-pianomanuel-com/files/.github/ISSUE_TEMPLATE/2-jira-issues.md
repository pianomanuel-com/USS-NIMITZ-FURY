---
name: "2 — Jira issues import"
about: Track migration of one Jira project's issues
title: "[jira] "
labels: ["import", "jira"]
---

## Project
<!-- e.g. PIAN — pianomanuel.atlassian.net -->

## Checklist
- [ ] Assessment complete (counts by type/status, custom fields, attachments)
- [ ] Field mapping confirmed in `config/field-mapping.yaml`
- [ ] User map confirmed in `config/user-map.yaml`
- [ ] Export run (`export_jira.py`) — raw dump saved
- [ ] Transform run — normalized output human-reviewed
- [ ] Dry-run load into scratch repo — validated
- [ ] Production load — completed, log attached
- [ ] `validate.py` passes (counts, references, attachments, spot checks)
- [ ] Sign-off

## Failures
<!-- Link quarantined items / re-run notes -->

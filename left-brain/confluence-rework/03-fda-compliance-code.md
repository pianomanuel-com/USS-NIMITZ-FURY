# FDA Compliance Code — USS-NIMITZ-FURY Software

**Owner:** Joseph Robert Manuel, IV (Captain)
**Effective:** 2026-10-16 · **Review:** yearly, ahead of the outside-agency audit
**Status:** Written internal procedures. This is a personal/private application; it is NOT an FDA-cleared or FDA-approved medical device, and no claim to that effect is made anywhere in this document.

## 1. Scope

This code governs software in the USS-NIMITZ-FURY system that touches health information: medication-window watches, rest and activity tracking, symptom notes, appointment records, and any health-data integrations. The software is a personal wellness and life-operations aid for the owner and, by design, people like him living with behavioral-variant frontotemporal dementia (bvFTD). It does not diagnose, treat, cure, or prevent any disease, and it is not a substitute for clinical care.

## 2. Data Handling

1. **Minimization.** Collect only the health data needed for the owner's stated purpose (e.g., medication reminders, rest patterns). No broad harvesting.
2. **Encryption.** Health data is encrypted at rest and before any transit. The owner holds the keys.
3. **No third-party sale.** Health data is never sold, shared for advertising, or disclosed to outside agencies except as required by law or with the owner's explicit written tap.
4. **On-device first.** Processing stays on the owner's devices or private workspace where possible; cloud copies are encrypted archives only.

## 3. Patient Privacy

1. Health information is PROTECTED data, alongside contacts, photos, and private audio.
2. Access requires Apple/Google/Microsoft SSO authentication (restricted class: KEYS-USS-NIMITZ-FURY-class).
3. After three failed authentication attempts, force deauthorize: revoke the session, log the event, require full re-authentication.
4. No public page, site, or artifact ever carries health data. Every public sentence about the owner requires his review.

## 4. Audit Trail

1. All health-data reads and writes are logged with timestamp and actor (owner, Eve, or named subagent).
2. Logs are append-only and retained for the audit year plus one.
3. The yearly outside-agency audit receives: this code, the access log summary, the change-control log, and the incident log.

## 5. Change Control

1. Any change to health-data handling code requires: a Jira issue, peer review by both Eve and Meta Muse, and the Captain's final tap.
2. One rejection blocks the merge. Emergency owner waiver is permitted with post-merge review within 24 hours.
3. All releases are tagged; rollback to the last verified tag is the default incident response.

## 6. Incident Response

1. Suspected breach or unauthorized access → revoke sessions, preserve logs, notify the owner immediately.
2. The owner decides on external notification; the operator (Eve) prepares the factual timeline within 24 hours.
3. Post-incident review is recorded in the change-control log.

## 7. Intended Use Statement (for the auditor)

This software supports daily life operations for a person living with bvFTD: task monitoring, location-aware reminders, and personalized routines. It is general wellness / personal-operations software, not a medical device. If any future feature crosses into regulated-device territory, that feature will be separately documented, validated, and submitted through proper regulatory channels before release.

---
*© 2026 Joseph Robert Manuel, IV. All rights reserved.*

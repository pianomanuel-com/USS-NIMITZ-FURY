# FDA & Security Feature Matrix — Patient-Centered Companion App
**Date:** 2026-10-21 · **Prepared by:** Eve (research + implementation + VM test pass)
**Subject app:** NimitzFuryApp — a calm, one-thing-per-screen companion for people with
cognitive disability (bvFTD; the Captain is patient zero). Native Swift, local-only,
no network calls, no diagnosis, no treatment, no clinical recommendations.
**Purpose:** position the app correctly against current (2025–2026) FDA digital-health
expectations and record which security features exist, which are buildable on the VM,
which need the Mac/Xcode, and which need the Captain's decision — in support of the
future NIA SBIR application.

---

## Part 1 — Connector sweep (status checks only, 2026-10-21)

All seven relevant connectors are **live**, verified via each connector's own
documented `status` command. No data was pulled.

| Connector | Status result |
|---|---|
| HealthEx | `{"ok":true,"status":"connected"}` |
| GitHub | `auth_status: connected, authenticated: true` (github-mcp-server, protocol 2025-03-26) |
| Google Drive | `{"ok":true,"status":"connected"}` |
| Google Docs | `{"ok":true,"status":"connected"}` |
| Notion | `auth_status: connected, authenticated: true` (Notion MCP 1.2.0) |
| Slack | `auth_status: connected, authenticated: true` (Slack MCP 1.0.0, protocol 2025-06-18) |
| Zapier | `auth_status: connected, authenticated: true` (Zapier MCP 1.0.0) |

---

## Part 2 — FDA research findings (every claim cited)

### A. Cybersecurity — where the binding law lives, and why it does not reach this app today

- **Section 524B of the FD&C Act is statute, not guidance.** Added by §3305 of the
  Consolidated Appropriations Act, 2023 and effective March 29, 2023, it requires every
  premarket submission for a **"cyber device"** to include (1) a plan to monitor,
  identify and address postmarket vulnerabilities, including coordinated vulnerability
  disclosure; (2) processes providing reasonable assurance the device and related
  systems are cybersecure, including postmarket updates and patches; and (3) a
  software bill of materials covering commercial, open-source and off-the-shelf
  components. A submission missing these is subject to refusal to accept, and
  postmarket non-compliance is a prohibited act under §301(q).
  ([Black Duck, "Understanding FDA Section 524B"](https://www.blackduck.com/blog/understanding-fda-section-524b-medical-device-cybersecurity.html);
  [Censinet, "FDA Cybersecurity Guidance: Medical Device Reporting Rules"](https://censinet.com/perspectives/fda-cybersecurity-guidance-medical-device-reporting-rules))
- **FDA's final guidance "Cybersecurity in Medical Devices: Quality System
  Considerations and Content of Premarket Submissions" was issued June 27, 2025**,
  replacing the September 2023 version. It is nonbinding guidance describing what
  reviewers expect: threat model, security architecture views, a Secure Product
  Development Framework (SPDF), a security risk management report, a machine-readable
  SBOM (NTIA minimum elements; SPDX/CycloneDX in practice), security testing, labeling,
  and the postmarket plan — with alignment to ANSI/AAMI SW96.
  ([Emergo by UL, July 7 2025](https://www.emergobyul.com/news/fda-releases-final-guidance-medical-device-cybersecurity);
  [RAPS, Regulatory Focus](https://www.raps.org/resource/fda-replaces-cybersecurity-guidance-for-medical-de.html);
  [Innolitics, "2026 FDA Guidance — Cybersecurity in Medical Devices"](https://innolitics.com/articles/2026-cybersecurity-guidance/);
  [Finite State, "FDA SBOM Requirements for Medical Devices (2026 Guide)"](https://finitestate.io/blog/what-does-the-fdas-final-guidance-say-about-sboms))
- FDA reads "cyber device" broadly — a device that includes software, can connect to
  the internet directly or indirectly (Wi-Fi, Bluetooth, USB, cellular, inductive), and
  has characteristics vulnerable to threats — **but the term only applies to things
  that are already medical devices** under §201(h).
  ([Censinet, labeling standards](https://censinet.com/perspectives/fda-cybersecurity-labeling-standards-devices);
  FDA's own cybersecurity hub: https://www.fda.gov/medical-devices/digital-health-center-excellence/cybersecurity)
- **QMSR took effect February 2, 2026.** 21 CFR Part 820 now incorporates ISO 13485:2016
  by reference (final rule published Feb 2, 2024), so device quality systems — including
  records control (§820.35) and design/development (ISO 13485 cl. 7.3) — are the frame
  into which the cybersecurity expectations sit. Binding on device manufacturers only.
  ([NSF, "FDA QMSR: What Changed and Why It Matters"](https://www.nsf.org/life-science-regulatory-news/fda-qmsr-what-changed-and-why-it-matters);
  [IntuitionLabs, "FDA QMSR & ISO 13485: Key Changes Effective 2026"](https://intuitionlabs.ai/articles/fda-qmsr-iso-13485-changes-2026))

**Applicability verdict (cybersecurity):** none of §524B, the June 2025 guidance, or the
QMSR binds this app today, for one reason: the app is not a medical device (see §B), it
makes no premarket submission, and it has no network surface at all. The correct posture
is voluntary adoption of the engineering artifacts — threat model, SBOM, audit log,
integrity checks, patch path — because (a) the NIA SBIR reviewers will read the same
guidance, and (b) if a future feature ever crosses the device line, the artifacts are
the submission.

### B. The device boundary — CDS and general wellness (the part that actually governs this app)

- **Device status turns on intended use** (§201(h) FD&C Act): software intended for
  diagnosis, cure, mitigation, treatment or prevention of disease is a device;
  intended use is read from labeling, marketing and UI text, not from the code.
  ([AICassindra, "FDA AI/ML Regulation, in depth"](https://www.aicassindra.com/blogs/llm_security/llm_sec_ai_fda_regulation.html))
- **Clinical Decision Support:** §520(o)(1)(E) (21st Century Cures §3060) excludes CDS
  from the device definition only if **all four** criteria hold: (1) no acquisition,
  processing or analysis of medical images, IVD signals, or patterns/signals from
  signal-acquisition systems; (2) displays/analyzes/prints medical information;
  (3) supports or provides recommendations **to a healthcare professional**; (4) the
  HCP can independently review the basis and does not rely primarily on the output.
  FDA's CDS guidance was **revised final January 6, 2026** and reissued with a minor
  correction as the current version dated **January 29, 2026**; the four criteria are
  unchanged, and FDA added enforcement discretion for a single clinically appropriate
  recommendation where the other criteria hold and the decision is not time-critical.
  ([Covington, "5 Key Takeaways from FDA's Revised CDS Guidance", Jan 2026](https://www.cov.com/news-and-insights/insights/2026/01/5-key-takeaways-from-fdas-revised-clinical-decision-support-cds-software-guidance);
  [Katten, "FDA Clinical Decision Support Software Guidance Refresh"](https://quickreads.ext.katten.com/post/102mghc/fda-clinical-decision-support-software-guidance-refresh-clearer-rules-broader);
  [CITI Program, "FDA's 2026 Expectations: Clinical Decision Support Compliance"](https://about.citiprogram.org/blog/clinical-decision-support-compliance-fdas-2026-expectations/))
- **Why CDS is the wrong frame for this app anyway:** the exclusion is written for
  software advising clinicians. This app is patient-facing and offers **no
  recommendations about prevention, diagnosis or treatment at all** — it never reaches
  the CDS test. Its safe ground is simpler: no device intended use + general wellness.
- **General Wellness guidance, updated January 6, 2026:** FDA does not intend to
  examine low-risk products intended only for general wellness (maintaining or
  encouraging a healthy lifestyle / general state of health). The 2026 update expressly
  contemplates non-invasive sensing products and sets the conditions; for this app the
  operative rules are the long-standing ones plus the new notification parameters:
  a wellness product's notifications stay in bounds only if they **do not name a
  specific disease or condition, do not characterize output as abnormal/pathological/
  diagnostic, and include no clinical thresholds, diagnoses or treatment
  recommendations**. Claims of screening, diagnosing, monitoring, alerting on, or
  managing a disease end the shelter.
  ([Foley, "Digital Health Policy: FDA Relaxes Restrictions…", Jan 2026](https://www.foley.com/insights/publications/2026/01/digital-health-policy-fda-relaxes-restrictions-over-wearables-and-ai-decision-ma/);
  [JD Supra, "Ringing in the New Year with Digital Health"](https://www.jdsupra.com/legalnews/ringing-in-the-new-year-with-digital-5307049/);
  [AGG, "(Don't Fear) the Regulator"](https://www.agg.com/news-insights/publications/dont-fear-the-regulator-fda-clarifies-when-software-and-wellness-products-are-not-medical-devices/))
- **Tripwires that would pull this app into device territory:** naming bvFTD (or any
  disease) in claims ("helps manage bvFTD symptoms"), medication dosing/timing advice
  framed as treatment, prompting specific clinical action, ingesting/analyzing sensor
  signals or patterns over time, time-critical alerting. Design + copy discipline is
  the compliance mechanism, and it is cheap now and expensive later.
- **FDA silence ≠ no law:** for non-device wellness apps the FTC Health Breach
  Notification Rule and state breach/privacy laws still govern health data handling.
  HIPAA generally does not reach a direct-to-consumer app (not a covered entity).
  ([Troutman Pepper Locke, "Wellness Trackers, 'Medical' Status, and Cybersecurity"](https://www.troutman.com/insights/wellness-trackers-medical-status-and-cybersecurity-how-fda-ftc-and-state-laws-interlock/))

### C. Accessibility and human factors — design guidance, not submission law, for this app

- FDA's human-factors line: **"Applying Human Factors and Usability Engineering to
  Medical Devices"** (final, Feb 3, 2016) is the process anchor; it was **revised
  August 3, 2026** (Appendix A removed; documentation section redirected). The
  companion **"Content of Human Factors Information in Medical Device Marketing
  Submissions"** was **finalized May 29, 2026**, introducing three risk-based HF
  submission categories driven by the use-related risk analysis (URRA) and whether
  critical tasks exist. Both documents govern device *marketing submissions* — neither
  applies to this app unless it becomes a device.
  ([FDA Law Blog, June 2026](https://www.thefdalawblog.com/2026/06/fda-issues-final-guidance-for-content-of-human-factors-information-in-medical-device-submissions/);
  [Jama Software, "What is IEC 62366?" — 2026 HF updates](https://www.jamasoftware.com/requirements-management-guide/medical-devices/iec-62366/);
  [Emergo by UL, "Updates to Final FDA Guidance"](https://www.emergobyul.com/news/key-updates-final-fda-guidance-content-human-factors-information-medical-device-marketing))
- The design content still transfers directly: FDA's HF work repeatedly directs
  designers to the intended users' limitations — including **cognitive decline**,
  varying literacy, decreased vision/hearing — and to minimizing cognitive load,
  clarifying instructions, and making errors recoverable. The app's
  one-thing-per-screen, large-target, confirm-before-act design is exactly this
  discipline, practiced voluntarily.
- The operative accessibility standards for a non-device app are **WCAG 2.2 AA**,
  **Section 508** (relevant if federal grant deliverables are procured/used by the
  government — plausible in the NIA lane), and Apple's accessibility platform
  (VoiceOver, Dynamic Type). FDA imposes no accessibility requirement here.

### D. AI — a watch item, not a current obligation

- FDA's **draft guidance "AI-Enabled Device Software Functions: Lifecycle Management
  and Marketing Submission Recommendations" (January 7, 2025)** and the final PCCP
  guidance address AI that serves a *medical purpose* in a device. Ani is a companion
  interface — she does not analyze, recommend or decide anything clinical — so this
  lane does not bite today. If Ani ever summarizes health records or suggests actions,
  re-screen against the CDS criteria and this draft guidance before shipping.
  ([Faegre Drinker, Jan 2025](https://www.faegredrinker.com/en/insights/publications/2025/1/fda-makes-draft-guidance-available-on-lifecycle-management-and-marketing-submission-recommendations-for-ai-enabled-device-software-functions-and-requests-industry-input);
  [MD+DI, "FDA's AI Device Guidelines Evolve"](https://www.mddionline.com/artificial-intelligence/fda-s-ai-device-regulations-key-updates-compliance-strategies-for-medtech-success))

### Bottom line — where FDA does and doesn't bite

| FDA lane | Bites today? | Why |
|---|---|---|
| §524B cyber-device duties (SBOM, vuln plan, patches) | **No** | App is not a medical device; no premarket submission |
| June 2025 cybersecurity guidance | No (adopted voluntarily in part) | Guidance for device submissions |
| QMSR / ISO 13485 quality system | No | Device manufacturers only |
| CDS four-criteria test | No | No clinical recommendations; patient-facing, not HCP-facing |
| General Wellness policy (Jan 2026) | **Yes — as the shelter** | Stay inside it via claims + notification discipline |
| Human factors guidances (2016 / May 2026) | No (design discipline borrowed) | Submission documents for devices |
| FTC HBNR + state privacy law | Yes | Applies to wellness apps holding health data |
| AI-DSF draft guidance (Jan 2025) | No | Ani has no medical purpose today |


---

## Part 3 — Feature matrix

Status key: **have** = implemented/verified · **buildable-in-VM** = Eve can produce it
on this VM · **needs-Mac-Xcode** = requires the Mac/Xcode build · **needs-Captain** =
a decision, claim, or approval only the Captain can give.

| # | Expectation (source) | App feature | Status |
|---|---|---|---|
| 1 | Threat model + security architecture (June 2025 cyber guidance — voluntary here) | Written threat model for a local-only companion app: assets, attacker models (device theft, tampered data file, guessed code), controls map | **buildable-in-VM** (document) |
| 2 | Machine-readable SBOM (§524B(b)(3) — binding only for cyber devices) | The app has **zero third-party components** — Swift stdlib + Foundation only; SBOM is a one-page SPDX/CycloneDX naming only platform libraries | **buildable-in-VM** |
| 3 | Vulnerability monitoring + coordinated disclosure plan (§524B(b)(1) — voluntary here) | SECURITY.md contact + a stated monitoring/patch cadence for the app | **needs-Captain** (his call on contact + cadence) |
| 4 | Postmarket update/patch path (§524B(b)(2)) | App Store / TestFlight update channel | **have** (platform-provided once shipped) |
| 5 | Traceable system audit trail (QMSR records discipline, §820.35 / ISO 13485; the Captain's "Ship's Log = system processes" rule) | **ShipsLog** — append-only, hash-chained JSON-lines audit log: system events only, tamper-evident, local-only | **have** — implemented + tested 2026-10-21 |
| 6 | Integrity of software/data at rest (June 2025 guidance — authenticity/integrity controls) | **IntegrityCheck** — SHA-256 manifest over bundled data files; verify at launch; reports ok / missing / mismatch | **have** — implemented + tested 2026-10-21 |
| 7 | Authentication aligned to the authenticator standard (Captain's profile: TOTP 30 s / 6 digits / SHA1) | **TOTP/HOTP (RFC 4226/6238) + Base32**, pure Swift, verified against the RFC test vectors; interoperates with Microsoft/Google Authenticator and Apple Passwords | **have** — implemented + tested 2026-10-21 |
| 8 | Session lock with failed-attempt backoff (June 2025 guidance — access control) | **LockSession** — locked by default, TOTP unlock (±1 step window), inactivity auto-lock (5 min), exponential lockout after repeated failures, all transitions written to the Ship's Log | **have** (logic) — implemented + tested 2026-10-21 |
| 9 | Lock-screen UI wiring for #7–8 (keypad, countdown, "locked out" calm state) | SwiftUI views in SecretRoomView/LoginView over LockSession | **needs-Mac-Xcode** |
| 10 | TOTP secret storage (never in code, never in the log) | iOS Keychain (`kSecAttrAccessibleWhenUnlockedThisDeviceOnly`) | **needs-Mac-Xcode** |
| 11 | Encryption at rest for the Ship's Log + private data | iOS Data Protection file attributes on app-support files | **needs-Mac-Xcode** |
| 12 | Xcode target integration of the new core | Add `NimitzFuryApp/Security/` (6 files) to the app target in `project.pbxproj` (explicit file references; no synchronized groups) | **needs-Mac-Xcode** |
| 13 | Security testing evidence (June 2025 guidance — security testing) | VM unit suite: 57 checks (FIPS/RFC vectors + behavioral) — see Part 4 | **have** — this pass; external pen test: **needs-Captain** |
| 14 | Non-device positioning: no diagnosis/treatment claims (§201(h); Jan 2026 General Wellness policy) | Copy discipline across UI, README, store listing: companion/wellness framing only; current copy reviewed — no clinical claims | **have**; any new claim: **needs-Captain** |
| 15 | CDS tripwire guardrail (§520(o)(1)(E); Jan 2026 CDS guidance) | Standing rule: any future "recommendation," signal analysis, or clinician-facing feature is re-screened against the four criteria before build | **have** (rule adopted); applying it to a new feature: **needs-Captain** |
| 16 | Notification discipline (Jan 2026 General Wellness — notifications must not name disease, declare abnormality, or use clinical thresholds) | Screen all future reminders/notifications against the three tests before they ship | **needs-Captain** (adopt as a product rule) |
| 17 | Human factors for cognitive limitations (2016 HF guidance; May 2026 HF-content guidance — borrowed discipline) | One-thing-per-screen, large targets, confirm-before-act, recoverable errors — already the design language of the SwiftUI views | **have** (design); formative test sessions with patient zero: **needs-Captain** |
| 18 | Accessibility conformance (WCAG 2.2 AA; Section 508 for grant deliverables; Apple accessibility) | VoiceOver labels, Dynamic Type, contrast + target-size audit of the running UI | **needs-Mac-Xcode** |
| 19 | Privacy beyond FDA (FTC Health Breach Notification Rule; state breach/privacy laws) | Plain-language privacy note + breach-response paragraph for the app (local-only data keeps exposure minimal) | **needs-Captain** |
| 20 | AI transparency/lifecycle (Jan 2025 AI-DSF draft guidance) | Not applicable while Ani has no medical purpose; re-screen if Ani ever summarizes records or suggests actions | **needs-Captain** (if scope changes) |
| 21 | Quality system if a device path is ever chosen (QMSR, eff. Feb 2 2026; ISO 13485/14971, IEC 62304) | Stand up a lightweight QMS only on a deliberate pivot to a device function; for the SBIR, cite rows 5–13 as the security story | **needs-Captain** |

---

## Part 4 — What was implemented and tested in the VM (2026-10-21)

New Foundation-only Swift core in `~/workspace/native/NimitzFuryApp/NimitzFuryApp/Security/`
(6 files, no third-party dependencies, no networking, no secrets in code):

| File | Contents |
|---|---|
| `SHA256.swift` | Pure-Swift SHA-256 (FIPS 180-4) + hex helpers + constant-time compare |
| `SHA1.swift` | Pure-Swift SHA-1 + HMAC-SHA1 (RFC 2104) — used only for TOTP interop |
| `TOTP.swift` | Base32 (RFC 4648), HOTP (RFC 4226), TOTP (RFC 6238): 30 s / 6 digits / SHA1 |
| `ShipsLog.swift` | Append-only, hash-chained audit log (system events only) with `verify()` |
| `IntegrityCheck.swift` | SHA-256 manifest generate / save / load / verify for bundled data files |
| `LockSession.swift` | Lock state machine: TOTP unlock, inactivity auto-lock, exponential lockout, Ship's Log hooks |

Test harness: `~/workspace/native/NimitzFuryApp/SecurityTests/main.swift` (not part of
the Xcode target). Reproduce with:

```bash
export PATH=~/workspace/swift/swift-6.2.3-RELEASE-ubuntu24.04/usr/bin:$PATH
cd ~/workspace/native/NimitzFuryApp
swiftc -O NimitzFuryApp/Security/*.swift SecurityTests/main.swift -o /tmp/security-tests
/tmp/security-tests
```

**Result: 57 passed, 0 failed** (Swift 6.2.3, x86_64 Linux; compile clean, zero warnings;
the core also typechecks together with the scaffold's existing Foundation-only
`Models/ShipContent.swift`). Coverage: FIPS 180-4 SHA-1/SHA-256 vectors (incl. the
1,000,000-byte vector), RFC 2202 HMAC-SHA1 cases 1–2, RFC 4226 HOTP counters 0–9,
RFC 6238 TOTP vectors (8- and 6-digit), TOTP window accept/reject, Ship's Log chain
verify + resume + tamper detection, integrity ok/mismatch/missing, and the full
LockSession story (unlock, inactivity lock, lockout, refusal during lockout, recovery).

One research note from the test bench: the RFC 6238 T=20000000000 SHA-1 value is
misprinted as `35313082` in some secondary sources; the RFC's own table prints
`65353130`, which this implementation reproduces and which was independently
cross-checked against Python/OpenSSL HMAC-SHA1 on the VM.

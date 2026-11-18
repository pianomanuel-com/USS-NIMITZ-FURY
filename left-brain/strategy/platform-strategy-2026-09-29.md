# Platform Strategy — USS Phoenix Ascendant
## DRAFT — for Robert's correction. Nothing here is approved, public, or shipped.

**Date:** 2026-09-29
**Status:** DRAFT (every section below is a proposal awaiting Robert's tap)
**Product:** USS Phoenix Ascendant — patient-centered beta (memory/life-archive app for patients and end users). Test-only. Nothing public.
**Order behind this document:** Robert, Sep 29, 2026 — "Use all resources to leverage Microsoft for eventual [launch/scale], aim for Open Source, Google and Microsoft shop compatibility, also connect UPMC."

---

## DRAFT 1. Microsoft leverage plan

### 1.1 Where Microsoft stands today (DRAFT — verify with Robert)
- Robert holds a Microsoft/live.com saved login (Secure Vault). **DRAFT assumption:** the account is active and in good standing — needs his confirmation, not a login attempt by Eve.
- OneDrive: Jira PMC-126 ("Unblock OneDrive personal sign-in") shows **Done**, but OneDrive access was **never verified from Eve's side**. **DRAFT:** treat OneDrive as unverified until Robert confirms he completed the sign-in himself.
- **Azure reversal on record:** Robert ordered "Drop azure" on Sep 21, 2026 (four commands after standing it up). This Sep 29 order puts Microsoft back in play. **DRAFT position:** Azure is back on the table *only* for re-evaluation — no Azure resources get created until Robert explicitly re-approves, given he killed it once.
- Microsoft's security posture: broad security sentinel remains disabled under Robert's "no security" instruction; narrow unfamiliar-login watch covers Microsoft among six providers.

### 1.2 DRAFT Microsoft leverage layers (cheapest first)
1. **Microsoft 365 (already in hand):** use the existing Microsoft account for the Partner Center developer account (Store publishing), OneDrive as one leg of the big-three backup copies (Google Drive / OneDrive / iCloud — Robert's standing storage boundary), and Office file compatibility (Word/PDF deliverables already ship in Office formats).
2. **OneDrive verification (Robert's tap):** Robert confirms personal sign-in works on his side; Eve then runs a read-only inventory. OneDrive becomes the verified second backup leg. No deletions ever without his Time Machine backup first (standing rule).
3. **Microsoft Store path:** publish the beta shell as a PWA packaged to MSIX via PWABuilder (details in §3). Store presence is the cheapest "Microsoft shop" win — no Azure needed.
4. **Azure re-entry decision (explicit Robert decision required):** IF the beta outgrows static hosting, re-evaluate Azure for: Static Web Apps (front-end hosting), Azure SQL / Cosmos DB (if a server database is ever needed), Key Vault (secret management), and Entra ID (real authentication — replacing today's mock sign-in). **DRAFT recommendation:** stay off Azure until a concrete scaling need appears; the current posture is static, private, and staged, which costs nothing and risks nothing. Revisit only on Robert's word.
5. **GitHub (Microsoft-owned) alignment:** ManuelOps repo already lives on GitHub. Standing trunk-push boundary holds: **contacts and databases never go to GitHub** — only code that Robert approves.

### 1.3 DRAFT guardrails for Microsoft work
- No Azure spend without Robert's explicit per-item approval (he killed it once; the bar is high).
- No Microsoft sign-in automation by Eve — existing sessions only, check-only; Robert taps every auth card.
- OneDrive stays read-only from Eve's side until Robert says otherwise.

---

## DRAFT 2. Open-source scoping

### 2.1 The carve-out (non-negotiable, Robert's standing rule)
Robert's five-level Monopoly cosmology is **© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.** It is proprietary, permanently. The open-source strategy must **exclude**:
- All Monopoly board content, rules text, square names, cosmology writings.
- The autobiography, life resume, quotes book, TTS stories, and all personal creative works.
- All personal data, contacts, health data, and databases.

### 2.2 DRAFT: what CAN be open-sourced
- The app shell / UI scaffolding of USS Phoenix Ascendant (generic patient-memory UI patterns, no personal content).
- SDLC tooling built in ManuelOps: SQA scripts, database integrity checkers, export builders, PWA packaging scripts.
- The Automation SDLC framework itself (process, not personal data).
- **Never:** any database containing real personal data, any contact set, any health data.

### 2.3 DRAFT license recommendation: **Apache-2.0**
**Recommended: Apache License 2.0** for the open-source layers, because:
- Permissive: allows commercial use and remixing, which suits Robert's "help people suffering like me" mission — maximum adoption, including by clinics and patient groups.
- Patent grant: contributors grant patent rights, reducing lawsuit risk — matters for a health-adjacent project.
- Enterprise/Microsoft-ecosystem friendly: Apache-2.0 is the lingua franca of the Microsoft/GitHub open-source world (VS Code, .NET Core), aligning with the Microsoft leverage strategy.
- Compatible with app-store distribution (both Google Play and Microsoft Store accept Apache-2.0 code).

**Considered and DRAFT-rejected:**
- *MIT:* simpler, but no patent grant — weaker protection for a health-adjacent project.
- *AGPL-3.0:* strong copyleft would force anyone running the beta server-side to publish their changes. Philosophically attractive, but it complicates Microsoft Store distribution and discourages clinic/hospital adoption — the exact users Robert wants to reach. **DRAFT:** keep AGPL in reserve only if Robert later decides he wants copyleft enforcement.
- *Proprietary "source-available":* contradicts the open-source aim.

**DRAFT action:** Robert picks the license (default Apache-2.0 if he says "yes"). Eve then adds LICENSE files and copyright headers (© 2026 Joseph Robert Manuel, IV) to the open-sourced repos only.

---

## DRAFT 3. Google Play + Microsoft Store compatibility checklist

**DRAFT architecture decision:** build once as an installable PWA (web app manifest + service worker + HTTPS), then package per store with PWABuilder. One codebase, two shops. Native wrappers (TWA/APK) only if a store demands it.

### 3.1 Microsoft Store (via PWABuilder → MSIX)
- [ ] App served on a **public HTTPS URL** (required; the current bridge is private — a public URL comes only on Robert's launch tap).
- [ ] Valid web app manifest: `id`, `name`, `short_name`, `description`, `start_url`, `scope`, `display: standalone`, `theme_color`, `background_color`, icons at **192px and 512px** (any + maskable), screenshots (narrow + wide), `categories`.
- [ ] Service worker registered (network-first during development; bump cache version on changes).
- [ ] Microsoft **Partner Center** developer account — one-time fee (~$19 individual; verify current fee at registration — it has been free for individuals at times).
- [ ] Reserve the app name in Partner Center; copy Package ID, Publisher ID, Publisher display name into PWABuilder.
- [ ] Generate the MSIX via PWABuilder; upload the **`.msixbundle`** (not the `.sideload.msix`, which is for local testing only).
- [ ] Justify the `runFullTrust` restricted capability at submission (normal for PWABuilder packages — it is how the hosted-app model runs; do not remove it).
- [ ] Store listing: description, ≥1 screenshot, pricing (Free), category, **privacy policy URL**, age rating questionnaire.
- [ ] Certification: typically hours to ~3 days. No device verification, no tester quota, no annual fee.
- [ ] Note: real server-side authentication (Entra ID or equivalent) must replace the mock sign-in before any store submission — the current client-side gate is honest only as a demo.

### 3.2 Google Play (via PWA → TWA/AAB, or PWABuilder Android package)
- [ ] Google Play Console developer account — **$25 one-time fee** (Robert's tap; his card).
- [ ] Package as **AAB** (Android App Bundle); signing via Play App Signing (Google holds the signing key; keep the upload keystore offline and out of Git).
- [ ] **Health apps declaration** — mandatory in Play Console for **every** app, even with no health features; for USS Phoenix Ascendant (a patient app touching health data) it must be completed accurately, not as "no health features."
- [ ] **Medical Device declaration:** the app does not diagnose, treat, or prevent any condition — declare as **not a medical device** and display the disclaimer in-app and in the listing: *"This app is not a medical device and does not diagnose, treat, or prevent any condition."*
- [ ] **Data safety form:** enumerate every data type collected/shared, encryption in transit, and account-deletion path (in-app deletion + public web URL if accounts exist). Must match the privacy policy exactly.
- [ ] **Privacy policy URL** — mandatory, reachable, app-specific.
- [ ] **Health Connect:** if the app reads Health Connect data, justify each data type in the declaration; high-sensitivity types carry extra review. (DRAFT: prefer manual/synced import paths first; add Health Connect only with Robert's explicit approval.)
- [ ] **AI-generated content declaration** — required for apps with AI-generated content (TTS narration, generated text); needs in-app reporting/flagging of offensive output.
- [ ] Content rating via the IARC questionnaire — answer honestly; mismatches cause removal.
- [ ] Target audience: adults only (no Families policy; the beta is a patient app for adults).
- [ ] Ads declaration ("no ads"); App access credentials for reviewers (demo account — **synthetic data only**, never Robert's real data).
- [ ] **Account type warning:** as of Jan 2026, apps in the Health category can no longer publish under an Individual developer account — a verified **Organization** account is required. New personal accounts also face a 14-day / 12-tester closed-testing requirement. **DRAFT:** plan for an Organization account from the start; this is a Robert decision (legal entity TBD — ManuelOps legal entity is still TBD per charter).
- [ ] Target API level: verify current Play requirement at build time (it rises annually).

### 3.3 Shared / both stores
- [ ] Privacy policy page (app-specific, hosted, versioned).
- [ ] Terms & Conditions finalized by Robert's lawyer (current bridge terms are DRAFT pending counsel review).
- [ ] Age rating / content rating completed on both.
- [ ] No real PHI in any store build, screenshot, or demo video — synthetic data only (standing rule).
- [ ] Nothing submitted to either store without Robert's explicit tap per submission.

---

## DRAFT 4. UPMC connection plan

### 4.1 What "connect UPMC" means (DRAFT scope)
Read-only pull of **Robert's own** health data from his UPMC patient portal (my.upmc.com — Epic/MyChart) into the beta, so the patient app can walk with his real care data. **Not** a provider integration, **not** write-back, **not** anyone else's data.

### 4.2 DRAFT technical approach (in order of preference)
1. **SMART on FHIR patient-facing app (recommended):** UPMC's portal is Epic-based; every modern Epic org exposes CMS-mandated FHIR R4 patient-access APIs with OAuth 2.0 / SMART on FHIR. Eve registers a patient-audience app at Epic's developer portal (fhir.epic.com, free), sandbox-tests it, then Robert completes the OAuth consent **himself in his own browser** against my.upmc.com (his tap — Eve never touches his portal credentials). Read-only scopes only: `patient/Patient.read`, `patient/Observation.read`, `patient/Condition.read`, `patient/MedicationRequest.read`, `patient/AllergyIntolerance.read`, `patient/DiagnosticReport.read`, `patient/DocumentReference.read`, `patient/Encounter.read`, plus `openid`, `fhirUser`, `offline_access` (for refresh tokens). Tokens stored encrypted; refresh handled server-side only after real auth exists.
2. **Manual export fallback (always available):** Robert downloads his records from MyChart himself (CCD / FHIR bundle export) and hands the file to Eve for import into his local databases. Zero integration risk; works today.
3. **What is NOT on the table:** screen-scraping MyChart, programmatic login with his credentials, or any credential handling by Eve. Epic does not permit programmatic portal logins; the sanctioned route is SMART on FHIR with his own consent.

### 4.3 DRAFT Robert's action items (his tap, his hands)
- [ ] Confirm he wants his UPMC data in the beta at all (privacy decision — his call).
- [ ] Decide scope: which data (labs, meds, conditions, visit notes?) — start narrow (e.g., labs + meds) is the DRAFT recommendation.
- [ ] Complete the MyChart OAuth consent in his own browser when Eve stages the authorization URL (5 minutes, his tap).
- [ ] OR: do a one-time manual MyChart export and hand Eve the file.
- [ ] Confirm his PCP (Dr. Gordon Gold, UPMC Pittsburgh) stays the clinical point of contact — no outreach to UPMC by Eve without his word.

### 4.4 DRAFT Eve's action items
- [ ] Register the SMART on FHIR patient app (sandbox first); document client ID and scopes.
- [ ] Build the read-only sync path: portal → encrypted local store → beta; no third-party intermediaries (PHI moves provider → Robert's box only).
- [ ] Keep the manual-export import path working as the fallback.
- [ ] Never store UPMC credentials; store only OAuth tokens, encrypted, with his knowledge.

---

## DRAFT 5. Sequenced next steps (owners)

| # | Step | Owner | DRAFT status |
|---|------|-------|--------------|
| 1 | Robert confirms OneDrive sign-in completed on his side | **Robert** | Awaiting him (PMC-126) |
| 2 | Eve runs read-only OneDrive inventory once access is verified | Eve | Blocked on #1 |
| 3 | Robert decides: Azure stays dead or re-enters for a named need | **Robert** | Awaiting him |
| 4 | Robert picks open-source license (DRAFT default: Apache-2.0) and confirms cosmology carve-out | **Robert** | Awaiting him |
| 5 | Eve adds LICENSE + headers to approved open-source repos (code only — never contacts/databases) | Eve | Blocked on #4 |
| 6 | Eve brings the-bridge to PWA-installable (manifest, service worker, icons) | Eve | Ready when he says go |
| 7 | Robert creates Partner Center account (~$19) and Play Console account ($25) — his cards, his taps | **Robert** | Awaiting him |
| 8 | Eve packages via PWABuilder (MSIX for Microsoft Store; AAB/TWA for Play) — staged, not submitted | Eve | Blocked on #6 + #7 |
| 9 | Robert's lawyer reviews finalized Terms + Privacy Policy | **Robert** | Awaiting lawyer contact |
| 10 | Robert decides UPMC scope (or manual export); completes MyChart OAuth consent himself | **Robert** | Awaiting him |
| 11 | Eve builds the read-only UPMC sync (SMART on FHIR) against sandbox, then Robert's consented connection | Eve | Blocked on #10 |
| 12 | Store submissions (Microsoft Store first — fastest/cheapest; Play second) | **Robert taps**, Eve executes | Blocked on #8 + #9 |
| 13 | Beta stays test-only and private until Robert orders launch | **Robert** | Standing |

**Standing rules restated (not DRAFT — these are Robert's orders):** nothing public or shipped without his tap; his data encrypted end-to-end; contacts and databases never go to GitHub; his tap on all authorization cards; no real PHI in demos or store assets — synthetic data only.

---
*End of DRAFT. Every section needs Robert's correction before it becomes a plan.*

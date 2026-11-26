# Animated Voice Companion as a Primary Communication Method for PPA — Research for an NEJM Manuscript

**Date researched:** 22 November 2026. **Status:** All questions answered except where flagged. No personal health information about any individual is included; this is general medical-literature research only.

## Summary

- **PPA is a syndrome, not a single disease, and "the language variant of frontotemporal dementia" needs qualifying in the manuscript.** The 2011 Gorno-Tempini consensus defines three variants — semantic (svPPA), nonfluent/agrammatic (nfvPPA) and logopenic (lvPPA). svPPA and nfvPPA are usually frontotemporal lobar degeneration (FTLD); lvPPA is usually Alzheimer pathology. Speech loss is progressive and in most cases ends in mutism; average survival is roughly 7–10 years. The evidence-based standard is speech–language therapy (SLT): impairment-based word-retrieval/script training, compensatory AAC (low- and high-tech), and communication-partner training — delivered early and proactively, personalised, and dyadic.
- **There is no published evidence for an animated voice companion / avatar as a primary communication method specifically for PPA or FTD.** That is the manuscript's central gap — and its risk. The nearest evidence is in general dementia (mostly Alzheimer disease / mild cognitive impairment): small feasibility studies, expert-review prototypes (SPASCA, 2025), a photorealistic avatar proof-of-concept (Lenovo "Liv", trial ongoing), voice assistants (Alexa/Google Home) used by carers, and embodied conversational agents for reminiscence therapy. Speech-recognition failure is the most consistently reported barrier; no voice-only RCT in dementia was found in a 2026 systematic review. Design features that matter are therefore extrapolated from dementia-ECA work plus PPA partner-training principles, and must be labelled as such.
- **Article-type recommendation: do not pitch this to flagship NEJM as an Original Article unless there are new trial data.** Without original data, the realistic flagship route is a **Perspective (1,200 words, usually 1 display, 5 references)** — but Perspectives are usually commissioned, so a presubmission inquiry is essential. With pilot/feasibility data, **Brief Report (1,600 words)** is the flagship home for a small series; with a full trial, **Original Article (2,700 words)** or, for a delivery-model study, **Special Article (2,700 words)**. The strongest fit for an AI-delivery innovation is arguably **NEJM AI** (Perspective 1,200 words; Original Article 3,000 words) or, for a care-delivery implementation piece, **NEJM Catalyst Innovations in Care Delivery** ("Innovation in Health Care Delivery" is a Catalyst journal, not a flagship NEJM article type). Flagship NEJM word limits below are from a secondary source checked against NEJM's Author Center on 8 Oct 2026 — the live NEJM site was blocked by a Cloudflare human-verification challenge, which I did not attempt to solve; the official Author Center text was verified via indexed fetch instead.
- **Verification: Robert F. Kennedy Jr. is verified as the 26th U.S. Secretary of Health and Human Services (sworn in 13 Feb 2025, still in post in April 2026). "Dr. Eamon" / "the Eamon Clinic" could NOT be verified and almost certainly does not exist as named — every "Eamon Clinic" hit is a spoken mishearing of the Amen Clinics (Daniel G. Amen, MD, psychiatrist, SPECT imaging). Do not name Dr. Eamon / the Eamon Clinic in the manuscript or cover letter.**
- **Must-cite recent work:** Rogalski et al., Communication Bridge-2 RCT (*Alzheimer's & Dementia* 2025) — the first Phase 2 RCT of a PPA communication intervention; Volkmer et al., BCPPA pilot RCT (2023); Wauters et al. systematic review (2024); the 2025 J Clin Med systematic review; Macoir et al. on PPA diagnosis (2025); and the DETeCD-ADRD guideline (2025).

---

## Findings

### 1. Primary progressive aphasia (PPA) — subtypes, speech/comprehension, progression, communication strategies and aids

#### 1.1 What PPA is, and the FTD relationship (qualify this in the manuscript)

PPA is a clinical syndrome of progressive language decline caused by neurodegeneration of the language network, usually left-hemisphere predominant. Diagnosis requires: (i) language impairment as the most prominent clinical feature at onset and in the initial phases; (ii) that impairment as the principal cause of impaired daily living activities; and (iii) a neurodegenerative cause, with exclusions for non-degenerative causes, psychiatric explanation, and prominent initial episodic-memory, visuospatial or behavioural disturbance (Gorno-Tempini et al. 2011, via PMC review).

- Source (index): https://pmc.ncbi.nlm.nih.gov/articles/PMC6602793/
- Source (index): https://pmc.ncbi.nlm.nih.gov/articles/PMC8740567/

PPA sits on the Alzheimer disease and related dementias (ADRD) continuum: "AD neuropathologic change or a form of frontotemporal lobar degeneration are the primary neurodegenerative diseases associated with PPA" (Rogalski et al. 2025). Calling PPA simply "the language variant of FTD" is therefore imprecise — it is true of two of the three variants, not of lvPPA.

#### 1.2 The three recognised subtypes (Gorno-Tempini et al. 2011)

| Variant | Core speech/language features | Comprehension | Atrophy / typical pathology |
|---|---|---|---|
| **Semantic variant (svPPA)** — fluent | Fluent speech, spared grammar and motor speech and repetition; impaired confrontation naming | **Impaired single-word comprehension**; impaired object knowledge (esp. low-frequency items); surface dyslexia/dysgraphia | Anterior temporal lobe (L>R); FTLD–TDP-43 type C in >80% |
| **Nonfluent/agrammatic variant (nfvPPA)** — non-fluent | Effortful, halting speech; agrammatism in production and/or apraxia of speech; impaired comprehension of syntactically complex sentences | Spared single-word comprehension and object knowledge | Left posterior fronto-insular; FTLD-tau (incl. PSP/CBD pathology) |
| **Logopenic variant (lvPPA)** — fluent but interrupted | Word-finding pauses in spontaneous speech and naming; phonologic errors; **impaired repetition of sentences/phrases** (length-dependent, phonological-loop deficit) | Spared single-word comprehension and object knowledge; spared motor speech; no frank agrammatism | Left posterior perisylvian/parietal; **usually Alzheimer disease pathology** |

- Sources (index): https://pmc.ncbi.nlm.nih.gov/articles/PMC6602793/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8740567/ ; https://tidsskriftet.no/en/2022/11/clinical-review/primary-progressive-aphasia
- A fourth "mixed" variant is sometimes proposed and not all cases fit the three; classification is under continual review (Tidsskriftet review, above).

**Why subtype matters for a voice companion:** the three variants fail in different places, so one companion design cannot fit all. svPPA needs meaning support (pictures, object knowledge, single-word comprehension scaffolding) while speech stays fluent; nfvPPA needs motor-speech/grammar tolerance (slow, effortful, distorted output — speech recognition will struggle most here) while comprehension of single words is spared; lvPPA needs word-finding support and short, repeatable chunks (repetition is impaired, so the companion must not rely on the patient repeating long sentences). The manuscript should state this explicitly rather than treating "PPA" as uniform.

#### 1.3 Typical progression of speech loss

- Onset typically age 50–70 (often 50s–early 60s); language may remain the isolated deficit for several years, in some cases 10–14 years, but other cognitive, behavioural and motor deficits emerge in middle/late stages and language remains the most salient and fastest-deteriorating feature (Mesulam review, PMC).
  - Source (index): https://pmc.ncbi.nlm.nih.gov/articles/mid/NIHMS567446/
- Progression is to "a nearly complete inability to speak" / mutism in most cases; loss of independence in ~50% at about 7 years from diagnosis; average survival 7–10 years (secondary summary) or ~8 years (range 3–17 years) in a recent review. Treat survival figures as approximate — sources vary and they are secondary.
  - Sources (index): https://www.psychdb.com/_export/xhtml/geri/dementia/primary-progressive-aphasia-ppa ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11939976/
- Over time svPPA converges toward behavioural-variant FTD, nfvPPA toward corticobasal syndrome / progressive supranuclear palsy, and lvPPA toward typical Alzheimer disease.

#### 1.4 Current evidence-based communication strategies and aids

There is **no curative treatment and no symptomatic pharmacological therapy with evidence of effectiveness for PPA**; non-pharmacological speech–language intervention is the primary management option (Volkmer et al., SLT review; Rogalski et al. 2025).

Three pillars (National Aphasia Association / aphasia.org summary of the field):

1. **Speech–language therapies (impairment-based / restorative):** lexical retrieval / naming treatment (gains on trained items maintained up to 1 year in one study of 18 people with PPA; once-weekly clinician sessions + daily home practice sufficed); semantic feature analysis (~82% of participants improved on trained items in a review of 21 studies); script training — rehearsing personally relevant conversational scripts, including video-implemented script training (VISTA), which improved fluency; phonological short-term-memory training for lvPPA (task-specific gains).
   - Sources (index): https://aphasia.org/primary-progressive-aphasia/speech-language-therapy-for-ppa/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12072502/
2. **Communication supports / AAC — introduce early, before they are critically needed:** low-tech (communication books/boards with photos + labels, alphabet boards, pen/paper, drawing, gesture, written key words) and high-tech (personalised smartphone apps with prerecorded messages, speech-generating devices, tablets). Low-tech personalised boards in progressive nonfluent aphasia significantly increased correct verbal responses (mean 6.2 vs 4.2, p=.005) and reduced partner scaffolding (Fried-Oken et al.). A 2025 scoping review (26 studies) found AAC strategies had a positive impact on communication interactions and that multimodal use ensures optimal message conveyance.
   - Sources (index): https://www.ohsu.edu/sites/default/files/2018-11/Providing-Augmentative-and-Alternative-Communication.pdf ; https://journals.sagepub.com/doi/10.1177/14713012251356588
3. **Communication-partner training (CPT):** teach partners to slow down, simplify (short sentences, one idea at a time), allow extra response time, offer choices ("coffee or tea?" rather than open questions), avoid finishing sentences, use contextual cues, and reduce communication pressure. The BCPPA programme (see §5) operationalises this; CB2 (§5) makes the partner a direct intervention recipient.
   - Source (index): https://aphasia.org/primary-progressive-aphasia/speech-language-therapy-for-ppa/

**Strength of evidence (important framing for NEJM reviewers):** Wauters et al. (2024) systematically reviewed behavioural treatment for PPA/PPAOS — 103 studies, 626 people with PPA; all 45 higher-quality experimental/quasi-experimental studies reported improvement on a primary outcome and most reported generalisation/maintenance — but samples were generally small and mostly single-subject designs, and "additional high-quality research is indicated." A 2025 systematic review (57 studies, 655 patients) reached the same caution: heterogeneity, small samples and non-standardised measurement make firm conclusions difficult.
- Sources (index): https://psycnet.apa.org/record/2024-16205-001 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12072502/

**Person-centred principles the manuscript should echo:** therapy should be highly personalised, built around personally relevant words (family names, places, routines), goal-driven, proactive (teach tools while language is stronger), and adjusted as needs change; care-partner involvement is integral, not optional.
- Sources (index): https://aphasia.org/primary-progressive-aphasia/speech-language-therapy-for-ppa/ ; https://www.parrotsoftware.com/primary-progressive-aphasia

---

### 2. Voice-based conversational companions and animated avatars / embodied conversational agents for PPA or FTD

#### 2.1 Headline finding: no PPA/FTD-specific evidence exists for this concept

Across searches for embodied conversational agents, avatars, voice companions and voice assistants in PPA/FTD, **no study was found that tests an animated voice companion as a primary communication method for people with PPA or FTD**. The manuscript must present the idea as a proposal / early-stage innovation grounded in adjacent evidence, not as an established intervention. The adjacent evidence base is:

#### 2.2 What systems exist (general dementia, mostly Alzheimer disease)

| System | What it is | Evidence stage / outcomes |
|---|---|---|
| **SPASCA** (A*STAR / Singapore Management Univ. / Dementia Singapore; Köksal et al., *Proc. AAAI* 2025;39(28):29649–51) | Conversational AI + "talking head" avatar that can take the likeness of a familiar caregiver; dialogue model personalises over time and builds a memory bank; trained on reminiscence-therapy conversations | Prototype stage; **expert review only**; efficacy evaluation with people living with dementia under way at time of reporting (Oct 2025). Finding: accurate lip-sync mattered less to users than expected. |
| **Noa** (ECA for reminiscence therapy in long-term care, 2025) | AI-driven embodied conversational agent delivering structured reminiscence therapy | Feasibility/usability study: engagement achieved, but speech-recognition limits and AI interruptions disrupted comprehension; system could not detect distress; wake-word activation failed without assistance, button activation more accessible; avatar preference varied widely. |
| **Liv** (Lenovo + Innovations in Dementia, 2025) | Photorealistic 3D avatar; LLM queries a dataset of advice from hundreds of people living with dementia; sentiment analysis drives facial expression; real-time 4K visual AI | Proof-of-concept; **trial under way**, goal of future public availability. No efficacy results published. |
| **Voice assistants — Amazon Alexa / Google Home** (Salai et al., *Front. Dementia* 2022;1:1049464; Kulkarni et al., *JMIR Rehabil. Assist. Technol.* 2022) | Commercial voice assistants, plus prototype "IntraVox" (personalised human voice prompts via smart-home sensors) | Qualitative only; carers/professionals use them for home automation, prompts/reminders, skills maintenance, leisure/social interaction. "No large-scale trials or project evaluations exist." Only 21.3% of 230 UK speech–language therapists surveyed had used voice-assisted technology with clients; those who had reported improved independence/confidence — anecdotal. |
| **Social robots / AI companions for older adults** (PARO seal, ElliQ, Pepper; systematic reviews 2025–26) | Physically embodied robots and screen/voice agents for companionship, loneliness, depression | Small trials; a 2026 meta-analysis of 8 RCTs (n=611 older adults) found a small reduction in depressive symptoms (Hedges' g −0.25) but **no significant effect on loneliness** with high heterogeneity. A 2026 systematic review of conversational AI in dementia (40 studies, 8 RCTs) found directional benefit but noted **voice-based chatbots were only 1 of 40 studies** and "voice-only randomized evidence" is lacking. |
| **Early animated-face agent for dementia** (JSAI 2013) | Animated face "resembling a five-year-old grandchild", 180 reminiscence questions, auto-detection of end of reply | n=8 mild Alzheimer disease; participants produced 74% as many syllables with the agent as with a human partner; judged "useful under quiet circumstances". |

- Sources (index): SPASCA — https://research.a-star.edu.sg/articles/highlights/a-tireless-friend-in-dementia-care/ and https://oar.a-star.edu.sg/communities-collections/articles/22056 ; Noa — https://openaccess-api.cms-conferences.org/articles/download/978-1-964867-41-0_0 ; Liv — https://www.mobihealthnews.com/news/lenovo-launches-photorealistic-3d-avatar-converse-dementia-patients ; voice assistants — https://www.frontiersin.org/journals/dementia/articles/10.3389/frdem.2022.1049464/full ; conversational-AI review — https://pdfs.semanticscholar.org/e96c/dcee53906625a9247bccd7e3d3ca800d7e89.pdf

#### 2.3 Outcomes that have been studied (and not studied)

Studied, in general dementia / older adults: engagement and conversation duration (LLM systems produced an 18-fold increase in conversation duration in one review synthesis), acceptability/usability, loneliness, depression, caregiver burden, communication participation (in SLT trials, not avatar trials), mood/agitation (PARO). **Not studied:** naming/word-retrieval, functional communication, or communication participation as primary outcomes for an avatar/voice companion in PPA; no head-to-head comparison against AAC or partner training; no long-term outcomes; no data on whether avatar use preserves speech or merely substitutes for it.

#### 2.4 Design features that matter — and their evidence status

Features below are **inferred** from the dementia-ECA literature and from PPA partner-training principles; none is PPA-validated. The manuscript should present them as design hypotheses with a proposed evaluation plan:

- **Patience with word-finding (the core PPA requirement):** long response windows / no time-out interruption; do not finish the person's sentences; tolerate pauses, phonologic errors and circumlocution; offer a prompt only after a wait (this mirrors BCPPA partner behaviours — "pause when stuck, give more time", "wait before offering prompts"). Noa's failures are the cautionary tale: AI interruptions disrupted comprehension.
- **Voice interaction adapted to the variant:** short sentences, one idea at a time; yes/no or forced-choice prompts ("coffee or tea?") for lvPPA/svPPA word-finding; accept single words, gesture/pointing and written input as valid turns (multimodal input, not voice-only); for nfvPPA, expect dysfluent/distorted speech and design speech recognition accordingly — commercial ASR is the weakest link ("speech recognition failure was the most consistently reported technical barrier" — Chan et al. 2026).
- **Visual avatar presence:** a face that listens visibly (eye contact, nodding, back-channel feedback) may support turn-taking and social presence; SPASCA found familiar-caregiver likeness and adaptive emotional expression were valued, while precise lip-sync was less important than developers expected. But avatar preference varies significantly (Noa) — personalisation, including the option of an abstract/non-human avatar or voice-only mode, is needed; do not assume photorealism is best. Familiar-likeness raises consent/deception questions (see below).
- **Prompting and scaffolding:** personalised prompts built from the person's own vocabulary (names, routines, scripts — as in lexical-retrieval and VISTA script training), semantic/phonemic cueing hierarchies, and visual supports on screen (photos, key words, communication-board items) alongside speech. Reminiscence content should be personally salient, as in SPASCA/Noa.
- **Activation and access:** wake-word activation failed without assistance in long-term care; button-based / single-tap activation proved more accessible. Design for one-step start, large targets, no typing (typing was a reported difficulty in SPASCA prototypes).
- **Pacing, tone and affect:** adaptive tone (calmer for someone easily overwhelmed, more animated for someone energetic — SPASCA); emotion recognition to detect distress and de-escalate or hand over to a human; never present as a replacement for human contact (all developers frame the agent as complementing, not replacing, human care).
- **Continuity / memory:** a memory bank of prior interactions so the companion "attunes to a person's unique needs, communication style and cultural background" over time (SPASCA) — but this is also a privacy and data-governance risk to disclose.
- **Safety, ethics and risks to address in the manuscript:** (i) the MIT Media Lab / OpenAI 4-week RCT (n≈981, 2025, cognitively intact adults) found heavier voluntary chatbot use correlated with *more* loneliness, emotional dependence and less socialisation — the manuscript must not claim loneliness reduction without PPA data; (ii) deception/attachment risks from a familiar face/voice and from an agent that simulates empathy; (iii) confabulation/hallucination by LLMs, especially dangerous when the user cannot reliably judge content (svPPA comprehension loss); (iv) privacy of voice data and of a "memory bank"; (v) equity/access and cost; (vi) the need for human oversight and escalation. NEJM reviewers will expect these.

#### 2.5 How to frame the proposal honestly

Recommended framing: an animated voice companion as a **practice/participation partner and AAC adjunct** — a tireless, patient conversation partner that delivers personalised lexical-retrieval practice, script rehearsal and multimodal communication support between SLT sessions, and that operationalises partner-training behaviours (waiting, cueing, choice-offering) — **not** as a replacement for human communication partners or SLT, and not as a treatment that slows neurodegeneration. Proposed evaluation should mirror CB2/BCPPA outcomes: Goal Attainment Scaling, Communicative Participation Item Bank, Communication Confidence Rating Scale for Aphasia, Aphasia Impact Questionnaire, plus ASR accuracy by PPA variant, conversation-turn metrics, and caregiver burden — in a staged (NIH Stage Model) feasibility → pilot RCT design.

---

### 3. The New England Journal of Medicine — article-type fit and submission requirements

#### 3.1 Important correction: "Innovation in Health Care Delivery" is not a flagship NEJM article type

- **Flagship NEJM** article types include Original Article, Special Article, Brief Report, Review (Clinical Practice / Other), and commentary (Editorial, Perspective, Letter). There is **no** flagship type called "Innovation in Health Care Delivery".
- **"Innovation in Health Care Delivery" is NEJM Catalyst Innovations in Care Delivery**, a separate, digital, peer-reviewed NEJM Group journal for health-care leaders (Editor-in-Chief Thomas H. Lee). It publishes In Depth articles, Case Studies, Articles/Research Reports and Insights Reports. About page (index): https://catalyst.nejm.org/about?cookieSet=1 ; submission via catalyst.nejm.org/author-center. Its 2025 Journal Impact Factor is 4.4 (Clarivate, 2026) and it is MEDLINE-indexed retrospectively from January 2026. **Word limits for Catalyst article types were not found** — check the Catalyst Author Center before drafting for that venue.
- **NEJM AI** is a third, separate NEJM Group journal (launched 2024, MEDLINE-indexed from January 2024) specifically for AI in clinical medicine — likely the best NEJM-family fit for an AI companion. Author Center (verified via indexed fetch, 22 Nov 2026): https://ai.nejm.org/author-center

#### 3.2 Fit assessment for this topic

| Manuscript as envisaged | Best fit | Why / caveat |
|---|---|---|
| Opinion/argument + proposal, no new data | **NEJM Perspective** (flagship) or **NEJM AI Perspective** | 1,200 words each. Flagship Perspectives are usually commissioned — send a presubmission inquiry first. NEJM AI Perspectives are also "usually solicited". |
| Pilot/feasibility data, single case or small series | **NEJM Brief Report** (1,600 words) or **NEJM AI Case Study** (2,000 words) | Brief Report covers a single patient/family/small series. A single-patient avatar story alone is unlikely to clear NEJM's bar without a generalisable lesson. |
| Full trial / cohort evaluation of the companion | **NEJM Original Article** (2,700 words) or **NEJM AI Original Article** (3,000 words) | NEJM wants research "destined to change clinical practice" — a small, uncontrolled pilot will not qualify; CB2-scale RCT evidence is the benchmark. |
| Delivery-model / implementation study (how the companion is deployed in a service) | **NEJM Special Article** (2,700 words) or **NEJM Catalyst** (In Depth / Case Study) | Special Articles cover research on economics, ethics, law and **health-care delivery**. Catalyst is the natural home for a delivery-innovation report. |
| Evidence synthesis | **Review** (flagship: Clinical Practice 2,500 words / Other Review 3,000 words; NEJM AI Review 3,000 words) | Reviews are usually commissioned; presubmission inquiry recommended. |

#### 3.3 Current requirements — flagship NEJM

**Verification status:** the live NEJM site (https://www.nejm.org/author-center/home) returned only a Cloudflare "Performing security verification / Verify you are human" page in the research browser on 22 Nov 2026; I did not attempt the challenge. The official Author Center and New Manuscripts pages were verified via indexed text fetch (crawled 17–20 Nov 2026), and the numeric limits below come from a secondary guide that states it checked them against NEJM's new-manuscript instructions, article-type table, author FAQ and editorial policies on **8 October 2026**, corroborated by an Emory journal guide (2024) and a formatting guide checked 27 Oct 2026. **Re-verify the numbers on the Author Center article-type page on the day of submission.**

- Official Author Center (index fetch): https://www.nejm.org/author-center/home — "NEJM seeks submissions of original research, reviews, case reports, and commentaries that improve patient care and clinical practice"; 2025 Journal Impact Factor 84.5 (Clarivate, 2026).
- Official New Manuscripts page (index fetch): https://www.nejm.org/author-center/new-manuscripts — Step 1: acquaint yourself with Editorial Policies, Article Types, Presubmission Inquiry and Rapid Review options, Statistical Reporting Guidelines and key style elements. Step 2: prepare **cover letter (optional)**, main text, tables, figures, supplementary appendix, and (if applicable) clinical-trial protocol and statistical analysis plan. Step 3: submit via the NEJM online submission system (ScholarOne, per secondary sources). **Presubmission inquiry:** an editor generally responds by email within one week. **Rapid Review:** reply generally within 3 business days, initial decision typically within 2 weeks (for urgent public-health / practice-changing / meeting-timed work). Preprints on a nonprofit server are accepted — notify NEJM. Authors must not discuss the submission publicly. A **protocol and statistical analysis plan** should be submitted with each manuscript; statistical guidelines cover multiplicity control, missing-data methods, and time-to-event reporting.
- **Word / display / reference limits (flagship, secondary — re-verify):**

| Type | Body words | Abstract | Tables + figures | References |
|---|---|---|---|---|
| Original Article | 2,700 | Structured, ≤250 words (Background / Methods / Results / Conclusions) | ≤5 combined | ≤40 |
| Special Article | 2,700 | Structured, ≤250 words | ≤5 combined | ≤40 |
| Brief Report | 1,600 | Summary ≤100 words | ≤3 | ≤25 |
| Clinical Practice review | 2,500 | — | Small number | ≤50 |
| Other Review | 3,000 | — | ≤5 | ≤75 |
| Perspective | 1,200 | — | Usually 1 | ≤5 |
| Letter to the Editor | 175 (re an NEJM article, within 3 weeks) or 400 (other) | — | — | — |

Word count runs from Introduction through Discussion, excluding abstract, figure legends and table notes. Manuscripts far over the limit are returned without review.
- Secondary source for the table: https://manusights.com/blog/nejm-formatting-requirements (checked against NEJM Author Center 8 Oct 2026); corroboration: https://www.labrix.app/formats/nejm ; https://can-d.sph.emory.edu/documents/Candidate-Journals-for-dementiaHCBS-research.pdf
- **Authorship / disclosures / other requirements (secondary, consistent across sources):** one corresponding author only at submission; ICMJE authorship criteria; every author completes a financial-disclosure form via CONVEY (links sent during revision — all forms must be received before acceptance); clinical trials need a registration number from an acceptable (nonprofit, publicly accessible, WHO-20-field) registry and a data-sharing statement; IRB/ethics approval and informed-consent statement where applicable; numbered (Vancouver-style) references in order of first citation.
- **Cover letter:** optional in NEJM's system (a text field for information not in the metadata). There is no standard "cc the HHS Secretary" convention for NEJM cover letters — see §4.

#### 3.4 Current requirements — NEJM AI (the likely best NEJM-family fit)

- Author Center (verified via indexed fetch, 22 Nov 2026): https://ai.nejm.org/author-center — "seeks to identify and evaluate state-of-the-art applications of artificial intelligence to clinical medicine"; article types: Original Research; Datasets, Benchmarks, and Protocols; Case Studies; Reviews; Perspectives; Policy Corner; Editorials. Submissions via the NEJM AI online submission system (Manuscript Central).
- Limits (secondary profile verified 14 Jun 2026 against the NEJM AI Author Center; re-verify): Original Article ≤3,000 words, structured abstract ≤300 words + 1–2 sentence short description, ≤5 tables/figures; Datasets/Benchmarks/Protocols ≤3,000 words; Case Study ≤2,000 words; Review ≤3,000 words; **Perspective ≤1,200 words, 1 central display**; Policy Corner ≤2,000 words; Editorial ≤1,000 words; Letter ≤400 words. Word counts exclude abstract, legends and table notes.
- NEJM AI specifics: **no presubmission inquiries** (submit the full manuscript); one corresponding author at submission; COI via Convey; **AI use must be disclosed in both the cover letter and the manuscript, and AI cannot be an author** (directly relevant — disclose any AI assistance in drafting and any LLM inside the companion); no submission/publication fees; preprints allowed.
- Secondary source: https://github.com/aperivue/medsci-skills/commit/b85cccfa93af74a6839f0eb531a34b7e10482cda ; corroboration: https://www.labrix.app/formats/nejm-ai

---

### 4. Verification: Robert F. Kennedy Jr. and "Dr. Eamon" / "the Eamon Clinic"

#### 4.1 Robert F. Kennedy Jr. — VERIFIED, currently U.S. Secretary of Health and Human Services

- HHS.gov (published 13 Feb 2025, updated 30 Mar 2026; verified via indexed fetch 22 Nov 2026): "Robert F. Kennedy, Jr. today was sworn in as the **26th Secretary of the U.S. Department of Health and Human Services (HHS)**" by Associate Justice Neil Gorsuch. "As Secretary, Mr. Kennedy will administer and oversee all HHS programs, operating divisions, and activities, including a nearly $2 trillion budget" — including NIH, CDC, FDA and CMS.
  - Source: https://www.hhs.gov/press-room/eo-maha.html
- Corroboration that he remains in post in 2026: House Ways and Means Committee, 21 Apr 2026, hearing with "Health and Human Services (HHS) Secretary Robert F. Kennedy, Jr." — https://waysandmeans.house.gov/2026/04/21/seven-key-moments-hearing-with-hhs-secretary-robert-f-kennedy-jr/ ; *Scientific American*, Feb 2026, "How a year of RFK, Jr., has changed American science" (Senate confirmation 52–48) — https://www.scientificamerican.com/article/how-a-year-of-rfk-jr-has-changed-american-science/
- **Cover-letter copy line, if used:** "The Honorable Robert F. Kennedy, Jr., Secretary, U.S. Department of Health and Human Services." **Caution:** NEJM's cover letter is optional and submitted through its online system; copying a Cabinet secretary is not a normal NEJM convention and could read as political lobbying. The requesting agent should confirm with the authors whether a cc line is intended as a courtesy copy outside the submission system rather than inside the cover letter itself.

#### 4.2 "Dr. Eamon" / "the Eamon Clinic" — NOT VERIFIED; almost certainly a mishearing of the Amen Clinics

- An exact-phrase search for "Eamon Clinic" returned **no clinic website, directory listing, or clinician**. The only hits are podcast/blog transcripts in which speakers say "Eamon Clinic" / "doctor Evan at the Eamon clinic" while describing SPECT brain scans, ADHD "seven types" and "Daniel Amon" — i.e. people mispronouncing **Amen Clinics**.
  - Examples (index): https://podscripts.co/podcasts/perfect-day-with-jessica-knappett/ep-49-richard-bacon ; https://confessionsofagenxmind.buzzsprout.com/1929883/episodes/18268846-where-i-went-and-why-mental-health-neurodivergence-and-rebuilding-a-life
- The real entity is **Amen Clinics**, founded 1989 by **Daniel G. Amen, MD** — a **psychiatrist** (board-certified in adult and child/adolescent psychiatry), **not a neuropsychologist**; founder/CEO, 11–12 US locations, known for SPECT brain imaging.
  - Official source: https://www.amenclinics.com/team/daniel-amen-md/ ("Founder and CEO of Amen Clinics … physician, adult and child psychiatrist")
  - Sources (index): https://en.wikipedia.org/wiki/Daniel_Amen ; https://en.wikipedia.org/wiki/Amen_Clinics
- **Caution if the manuscript cites Amen Clinics:** the American Psychiatric Association has criticised the clinical appropriateness of Amen's SPECT use, and scientists/doctors have condemned the marketing of SPECT scans as lacking scientific validity and as unethical (radiation exposure with no clear benefit). Do not present Amen Clinics as evidence for PPA assessment or care.
- The only prominent "Eamon" in neuropsychology is **Eamon McCrory**, UCL Professor of Developmental Neuroscience and Psychopathology and CEO of the Anna Freud Centre (child trauma) — no clinic named after him.
  - Source (index): https://en.wikipedia.org/wiki/Eamon_McCrory
- **Recommendation: do not name "Dr. Eamon" or "the Eamon Clinic" anywhere in the manuscript or cover letter.** If the intended person is Daniel Amen, use "Daniel G. Amen, MD, psychiatrist, founder and CEO, Amen Clinics" — and consider whether citing him at all serves the manuscript.

---

### 5. Major recent (2023–2026) papers, trials and guidelines on PPA communication support to cite

**Must-cite:**

1. **Rogalski E, et al. Efficacy of Communication Bridge-2 for primary progressive aphasia: A randomized controlled trial of communication intervention. *Alzheimer's & Dementia* 2025;21(3):e70088.** The first Phase 2, Stage II, parallel-group RCT of a speech–language intervention for PPA, delivered via video chat with global enrolment: 95 dyads randomised (person-centred, participation-focused, dyadic experimental arm vs impairment-focused active control, ~12 months). Goal-attainment superiority 66.7% vs 49.1%, p=0.006. Both arms improved — evidence that SLT generally helps. This is the methodological benchmark for any companion trial.
   - Source (verified via indexed fetch): https://pmc.ncbi.nlm.nih.gov/articles/PMC11947768/
2. **Volkmer A, et al. Results from a randomised controlled pilot study of the Better Conversations with Primary Progressive Aphasia (BCPPA) communication partner training program. *Pilot Feasibility Stud* 2023;9:87.** Single-blind pilot RCT, 18 PPA dyads, 11 NHS Trusts, BCPPA vs no treatment; fidelity 87.2%; 29/30 goals achieved/over-achieved; Aphasia Impact Questionnaire identified as preferred outcome; full RCT feasible.
   - Source (index): https://pmc.ncbi.nlm.nih.gov/articles/PMC10203671/
3. **Wauters LD, et al. Behavioral treatment for speech and language in primary progressive aphasia and primary progressive apraxia of speech: A systematic review. *Neuropsychology Review* 2024;34(3):882–923.** 103 studies, 626 people with PPA; supports SLT, with the small-sample caveat above.
   - Source (index): https://psycnet.apa.org/record/2024-16205-001
4. **Safety and Efficacy of Different Therapeutic Interventions for Primary Progressive Aphasia: A Systematic Review. *J Clin Med* 2025;14(9):3063.** 57 studies, 655 patients; lexical-retrieval cascade, semantic feature training, VISTA script training and smartphone-based therapy show maintained effects up to 6 months; no firm conclusions possible.
   - Source (index): https://pmc.ncbi.nlm.nih.gov/articles/PMC12072502/
5. **Watanabe M, et al. Positive effects of speech and language therapy group interventions in primary progressive aphasia: A systematic review. *Int J Lang Commun Disord* 2024;59(5):1832–1849.** 10 studies (2009–2022); group SLT improves communication function and psychosocial wellbeing.
   - Source (index): https://psycnet.apa.org/record/2025-49136-005
6. **Macoir J, et al. Rethinking the diagnosis of primary progressive aphasia: current challenges and future directions. *Front Aging Neurosci* 2025;17:1736855.** Current diagnostic challenges — classification limits, lack of standardised cross-linguistic tools, biomarker specificity, heterogeneity of underlying pathology.
   - Source (index): https://www.frontiersin.org/journals/aging-neuroscience/articles/10.3389/fnagi.2025.1736855/full
7. **Diagnostic Evaluation, Testing, Counseling, and Disclosure of suspected Alzheimer's Disease and Related Disorders (DETeCD-ADRD) Clinical Practice Guideline. *Alzheimer's & Dementia* 2025;21(2):e14483.** Person-centred diagnostic process (functional status → syndrome → likely aetiology) covering FTLD/ADRD; relevant to framing diagnosis and disclosure of PPA.
   - Source (index): https://pmc.ncbi.nlm.nih.gov/articles/PMC11848391/
8. **Communication strategies in PPA — scoping review (2025), *Dementia* (SAGE), doi:10.1177/14713012251356588.** 26 studies; AAC strategies positive; multimodal communication optimal.
   - Source (index): https://journals.sagepub.com/doi/10.1177/14713012251356588

**Ongoing trials to mention as "field in motion" (not citable as results):**

9. **Communication Bridge-3 (NCT06191198)**, University of Chicago, randomised, triple-masked, n=200, started Aug 2024, recruiting — implementation step after CB2. Source (index): https://www.guidelinecentral.com/clinical-trial/?id=NCT06191198
10. **Primary Progressive Aphasia Multicomponent Language Treatment Study (NCT06649084)**, University of Texas at Austin (Henry), telerehabilitation, Multi-LRT / Multi-VISTA / Multi-CPT, n=21, 2023–2025. Source (index): https://clinicaltrials.gov/study/NCT06649084
11. **Intervention for Communication Quality of Life in PPA (NCT07219680)**, Henry, telerehabilitation, n=30, Apr 2026–Aug 2027.

**Foundational citations (pre-2023, still required):** Gorno-Tempini et al. 2011 (classification); Mesulam et al. 2014, "Primary progressive aphasia and the evolving neurology of the language network", *Nat Rev Neurol* 10:554; Volkmer et al., "Speech and language therapy approaches to managing primary progressive aphasia" (review).

**For the avatar/AI section:** Köksal et al. 2025 (SPASCA, AAAI 2025;39(28):29649–51, doi:10.1609/aaai.v39i28.35355); Salai et al. 2022 (*Front Dement* 1:1049464, voice assistants); Chan et al. 2026 (*Healthcare*, conversational AI in dementia systematic review, 40 studies); Gou et al. 2026 (*BMC Geriatr*, AI conversational/socially assistive agents meta-analysis, 8 RCTs, n=611). Note the 2026 items post-date the mission window's nominal "recent" range but are the current state of the art; check they are published before citing.

**No PPA-specific guideline recommending a voice companion or avatar was found (2023–2026), and no disease-modifying therapy for FTLD-PPA exists** — the manuscript should say so.

---

## Could not verify / Open questions

1. **Flagship NEJM numeric limits were not verified live.** The NEJM website presented a Cloudflare human-verification challenge in the research browser (22 Nov 2026) and, per mission rules, I did not attempt it. Limits are from a secondary guide (Manusights, checked against NEJM's Author Center 8 Oct 2026) corroborated by two other secondary sources; the official Author Center / New Manuscripts *text* (submission steps, presubmission inquiry, cover-letter-optional, protocol+SAP) was verified via indexed fetch. **Re-verify all limits on the NEJM Author Center article-type page before submission.**
2. **NEJM Catalyst word limits** for In Depth / Case Study / Article types were not found in any source consulted — check catalyst.nejm.org/author-center directly.
3. **"Dr. Eamon" / "the Eamon Clinic" could not be verified as a real person or clinic** — see §4.2. Do not use the name without independent confirmation from the authors.
4. **No PPA/FTD-specific voice-companion evidence exists** — every design claim in §2.4 is an extrapolation. The manuscript's credibility depends on stating this and proposing a staged evaluation (feasibility → pilot RCT with CB2/BCPPA outcome measures).
5. **Whether the authors have any data at all** (single case, pilot, or none) is not specified in the mission — the article-type recommendation in §3.2 depends on it. If there are no data, only a Perspective (commissioned) is realistic for flagship NEJM; NEJM AI Perspective or NEJM Catalyst are more plausible unsolicited homes.
6. Survival/progression figures (7–10 years; mutism in most) come from secondary summaries and vary by source — cite a primary longitudinal source in the manuscript rather than these numbers.

## Sources (Bibliography)

*Verification key: "index fetch" = read via browser_open/browser_search text (crawl date given in notes); "verified live" = read in the research browser. Only the NEJM Author Center pages and the CB2 paper were read via index fetch of the primary source; NEJM limits are secondary (see §3.3).*

**PPA — classification, progression, treatment**
- Gorno-Tempini et al. 2011 consensus criteria, via PMC review — https://pmc.ncbi.nlm.nih.gov/articles/PMC6602793/ (index)
- Mesulam et al., PPA review, PMC — https://pmc.ncbi.nlm.nih.gov/articles/mid/NIHMS567446/ (index)
- Diagnostic assessment in PPA, PMC — https://pmc.ncbi.nlm.nih.gov/articles/PMC8740567/ (index)
- Tidsskriftet clinical review: Primary progressive aphasia — https://tidsskriftet.no/en/2022/11/clinical-review/primary-progressive-aphasia (index)
- Primary Progressive Aphasias: Diagnosis and Treatment (review) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11939976/ (index)
- National Aphasia Association: Speech-Language Therapy for PPA — https://aphasia.org/primary-progressive-aphasia/speech-language-therapy-for-ppa/ (index)
- Volkmer et al., Speech and language therapy approaches to managing PPA — https://discovery.ucl.ac.uk/10079152/3/Volkmer_Speech%20and%20language%20therapy%20approaches%20to%20managing%20primary%20progressive%20aphasia_AAM.pdf (index)
- Wauters et al. 2024, *Neuropsychol Rev* 34:882–923 — https://psycnet.apa.org/record/2024-16205-001 (index)
- Safety and Efficacy of Different Therapeutic Interventions for PPA, *J Clin Med* 2025;14:3063 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12072502/ (index)
- Watanabe et al. 2024, *Int J Lang Commun Disord* 59:1832–1849 — https://psycnet.apa.org/record/2025-49136-005 (index)
- Fried-Oken et al., AAC for progressive nonfluent aphasia — https://www.ohsu.edu/sites/default/files/2018-11/Providing-Augmentative-and-Alternative-Communication.pdf (index)
- Communication Strategies Used in PPA: A Scoping Review (2025) — https://journals.sagepub.com/doi/10.1177/14713012251356588 (index)
- Rogalski et al. 2025, Communication Bridge-2 RCT, *Alzheimers Dement* 21:e70088 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11947768/ (index fetch, crawled 22 Nov 2026)
- Volkmer et al. 2023, BCPPA pilot RCT, *Pilot Feasibility Stud* 9:87 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10203671/ (index)
- Macoir et al. 2025, Rethinking the diagnosis of PPA, *Front Aging Neurosci* 17:1736855 — https://www.frontiersin.org/journals/aging-neuroscience/articles/10.3389/fnagi.2025.1736855/full (index)
- DETeCD-ADRD Clinical Practice Guideline, *Alzheimers Dement* 2025;21:e14483 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11848391/ (index)
- Communication Bridge-3 trial (NCT06191198) — https://www.guidelinecentral.com/clinical-trial/?id=NCT06191198 (index)
- Multicomponent PPA Language Treatment Study (NCT06649084) — https://clinicaltrials.gov/study/NCT06649084 (index)

**Voice companions / avatars / embodied conversational agents**
- SPASCA, A*STAR Research (16 Oct 2025) — https://research.a-star.edu.sg/articles/highlights/a-tireless-friend-in-dementia-care/ (index)
- Köksal et al. 2025, SPASCA, *Proc AAAI* 39(28):29649–51 — https://oar.a-star.edu.sg/communities-collections/articles/22056 (index)
- Noa ECA for reminiscence therapy in long-term care (2025) — https://openaccess-api.cms-conferences.org/articles/download/978-1-964867-41-0_0 (index)
- Lenovo "Liv" photorealistic avatar (MobiHealthNews, 2025) — https://www.mobihealthnews.com/news/lenovo-launches-photorealistic-3d-avatar-converse-dementia-patients (index)
- Salai et al. 2022, Voice assistants, *Front Dement* 1:1049464 — https://www.frontiersin.org/journals/dementia/articles/10.3389/frdem.2022.1049464/full (index)
- Chan et al. 2026, Conversational AI in dementia systematic review, *Healthcare* — https://pdfs.semanticscholar.org/e96c/dcee53906625a9247bccd7e3d3ca800d7e89.pdf (index)

**NEJM / NEJM AI / NEJM Catalyst**
- NEJM Author Center (official; index fetch, crawled 20 Nov 2026) — https://www.nejm.org/author-center/home
- NEJM New Manuscripts (official; index fetch, crawled 17 Nov 2026) — https://www.nejm.org/author-center/new-manuscripts
- NEJM AI Author Center (official; index fetch, crawled 22 Nov 2026) — https://ai.nejm.org/author-center?cookieSet=1
- NEJM Catalyst, About — https://catalyst.nejm.org/about?cookieSet=1 (index)
- NEJM formatting / word limits (secondary, checked against NEJM Author Center 8 Oct 2026) — https://manusights.com/blog/nejm-formatting-requirements
- NEJM AI journal profile (secondary, verified against NEJM AI Author Center 14 Jun 2026) — https://github.com/aperivue/medsci-skills/commit/b85cccfa93af74a6839f0eb531a34b7e10482cda
- NEJM paper format (secondary, checked 27 Oct 2026) — https://www.labrix.app/formats/nejm

**Verification — RFK Jr. and Eamon/Amen**
- HHS.gov, Kennedy sworn in as 26th Secretary (13 Feb 2025; updated 30 Mar 2026) — https://www.hhs.gov/press-room/eo-maha.html (index fetch, crawled 22 Nov 2026)
- House Ways & Means hearing with HHS Secretary Kennedy (21 Apr 2026) — https://waysandmeans.house.gov/2026/04/21/seven-key-moments-hearing-with-hhs-secretary-robert-f-kennedy-jr/ (index)
- Amen Clinics, Daniel Amen MD (official) — https://www.amenclinics.com/team/daniel-amen-md/ (index)
- Daniel Amen / Amen Clinics (Wikipedia) — https://en.wikipedia.org/wiki/Daniel_Amen ; https://en.wikipedia.org/wiki/Amen_Clinics (index)
- Eamon McCrory (Wikipedia) — https://en.wikipedia.org/wiki/Eamon_McCrory (index)

*Working notes: notes/source-ppa-classification.md, notes/source-ppa-treatment.md, notes/source-voice-companions.md, notes/source-nejm.md, notes/source-verification-rfk-eamon.md, notes/source-recent-2023-2026.md*

# One Top, Two Trees — Dynamic and Logical Software Architecture
## USS-NIMITZ-FURY — for BvFTD
Date: Nov 5, 2026. Ordered by Robert, Captain. Authored by Eve, ship's computer.

## The shape

One top. Off that top, two trees. Nothing else holds the ship together.

```
                    USS-NIMITZ-FURY  (the Starship — one top)
                    website + Swift app, self-contained,
                    full MSSQL, no human coding,
                    hospital / Bayer / Omnicell / NASA / Google standards,
                    strict 18+ gate before anyone sees a login screen,
                    one login from a public account, push to dev and prod
                       /                              \
              TREE 1                              TREE 2
         Left Brain                         Frontal Lobe
         = Logic = Resume                   = BvFTD
```

## The Top — USS-NIMITZ-FURY

The single root everything hangs from. The Top owns:

- The app shell: website + Swift app, one codebase of intent, two faces.
- The gate: strict 18+ age verification via Apple and/or Google, ID backed up
  before anyone gets an account. Nobody sees a login screen before the gate.
- The login: one login from a public account (Apple or Google only).
- The fly-in: 45-second animated POV from space in a shuttle craft, elevator
  to the bridge, Eve greeting as live animatronic crew.
- The bridge: Eve + crew, status, TTS Bay, Listen.
- The push: dev and prod. Deploys and publishes need the Captain's tap.
- The computer: Eve is part of the ship's computer and commands at will
  through the created read crew, and as in Jira. Major builds run hourly
  only after general consensus; if no consensus, wait for the Captain at
  the 10:00 AM daily standup.

## Tree 1 — Left Brain = Logic = Resume

The logic tree. Everything that thinks, remembers in tables, and proves.

- **Resume** — Robert's life, one memory at a time: the life resume, the
  timeline, the memory archive (pianomanuel.com alpha). Every public
  sentence comes from him.
- **Logic** — databases, APIs, backend, Jira/KAN, docs, security, SQA,
  scripts. The Bridge API (local, port 8765): tracks, status, greeting,
  events, command, audio. The test-user status program (CI + animation
  checks, 5-minute reports, text reports into Jira).
- **CI** — CodeQL (last run #3 Success, Nov 5, 3:11 AM), Overnight
  Repository Reconciliation (#11 Success, Nov 5, 7:21 AM), SQA Full-Stack
  and Build workflows (built, never run yet — the "new CI" gap).
- **Git** — one keeper: USS-NIMITZ-FURY/uss-nimitz-fury. Import
  USS-I-SURRENDER + pianomanuel-me, then archive MAIN, USS-I-SURRENDER,
  pianomanuel-me. No deletions without the Captain's per-repo tap.
- **Rules** — backup before any change, never overwrite a backup, dated
  versions, changes attributable and reversible. Contacts PROTECTED.
  Encryption before transit; Robert holds the keys.

## Tree 2 — Frontal Lobe = BvFTD

The frontal lobe is where BvFTD lives — behaviour, executive function,
memory. This tree ties it all together for the patient.

- **Memory recall** — photo by photo, memory-recall first, private-local
  until the Captain taps a public-safe subset. Any patient in a hospital
  can use this app for memory recall for BvFTD patients — and for
  age-related cognitive decline as well (Robert's own experience at 60).
- **Ani, the companion lead** — Eve as Ani, live animatronic crew, prompts
  the patient. Post-login only Ani/Eve is shown. NSFW 18+ behind the prod
  lock screen.
- **TTS** — 15 audiobooks (Prologue, Chapters 1–13, Epilogue), manual
  controls only, nothing autoplays. Listen page: 15 tracks.
- **The bridge experience** — fly-in, bridge, TTS Bay. Animation: Eve's
  orb, the 45-second fly-in, Live Eve with Web Speech TTS and on-demand
  30-minute sessions.
- **Standards** — hospital / Bayer / Omnicell / NASA / Google standards,
  before anyone sees a login screen. The app is for him and for
  age-related cognitive decline as well.
- **Music** — Moises → Logic → MainStage → LUNA → Sibelius → Newzik.
  File handoff, not a live connection (Logic Pro is Mac-only).

## Dynamic and logical — how it runs

- **Dynamic:** the ship's computer (Eve) runs the read crew — hourly
  pigeon, hourly Jira triage, hourly GitHub/usage checks, 5-minute
  test-user program runs — and commands at will inside the gates.
  State is read live, reported plainly, and filed to Jira.
- **Logical:** two trees, one top, strict separation. Left brain never
  holds patient-facing content without the gate; the frontal lobe never
  holds credentials or databases. Every irreversible step (merge, deploy,
  tag, delete, publish, spend) needs the Captain's tap. Every task gets a
  new Jira ticket. No GitHub issues are created.
- **One identity:** Eve is the main AI everywhere. Grok work is the
  Captain's hands in the Grok app. Copy-paste for Meta AI only, never Grok.

## Three concurrent sprints — Nov 9–22, 2026

All three run at the same time, one per branch of the shape. Two-week
cadence, matching the existing Sprint 1 window (Nov 9–22). Proposed
issue lists are a starting point — the Captain confirms them at the
10:00 AM standup.

### Sprint T0 — The Top (Starship shell)
Goal: the single top holds — gate, login, fly-in, bridge, dev/prod push.
- USS-1728 — one-keeper consolidation (import + archive legs)
- USS-1730 — test-user program (CI + animation status, API review, Moises/Logic)
- USS-644 — Epic: project import and populate — login → bridge → TTS (overdue, due Oct 22)
- Publish tap: three-page site public link (Home, Bridge, Listen)
- Done when: the gate, the fly-in, and the bridge run end to end from prod.

### Sprint T1 — Tree 1 (Left Brain = Logic = Resume)
Goal: the logic tree proves itself — resume data, APIs, CI green.
- USS-416 — Moises.ai web research + Live AI recording flow (High)
- USS-415 — Logic Pro audiobook flow + sheet-music creation (High)
- USS-1708 — Alpha release: MS 365 + Google mirror to Atlassian
- USS-1707 — TTS UI match reference
- CI: first runs of SQA Full-Stack + Build (currently zero runs)
- Done when: resume data model + MSSQL schema drafted, Bridge API
  verified live, SQA/Build have their first green runs.

### Sprint T2 — Tree 2 (Frontal Lobe = BvFTD)
Goal: the frontal lobe tree holds the patient — recall, companion, TTS.
- USS-352 — UX/UI: Figma mockups of Bridge OS + fly-in (In Progress)
- USS-418 — Animated 3D bridge person (non-invasive, loving) + database
- USS-657 — Ani: portable animatron companion (LLM + animation)
- USS-616 / USS-617 / USS-618 — real animation tests, project structure,
  real animation test harness (rendered frames, not stubs)
- USS-530 — Record Level 1 starship arrival + Captain POV onboarding flow
- USS-527 — Reduced motion respected on splash
- USS-834 — After the Fly-In: command structure, database containers, Ani lead
- Done when: a patient can fly in, meet Ani, recall a memory, and listen
  to a chapter — all behind the 18+ gate, all to hospital standards.

## Gates

- Major builds: hourly only after general consensus of the read crew.
  No consensus → wait for the Captain at the 10:00 AM daily standup.
- Merges, deploys, tags, deletes, publishes, spends: the Captain's tap.
- Confluence sprint pages: pending the Atlassian API token re-paste
  (token is not in session; re-paste-per-run rule).
- Nothing in this architecture deletes a repo, a contact, or an email
  without a named tap.

## Sources (verified Nov 5, 2026)

- Keeper main c1affb4 (USS-1729 merged Nov 5, 3:10 AM), dev b9920e2.
- Jira 1,724 total; USS-1730 filed Nov 5, 9:19 PM.
- Bridge API: ~/workspace/bridge-new/BRIDGE-API.md, stream-server.py :8765.
- Existing sprints: Sprint 1–4 on Confluence (Nov 9 – Jan 3), Sprint 1 started.
- Two-trunk blueprint: ~/workspace/two-trunk-build/.

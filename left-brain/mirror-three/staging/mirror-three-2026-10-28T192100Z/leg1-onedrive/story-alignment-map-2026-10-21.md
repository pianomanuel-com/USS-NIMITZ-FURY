# Story Alignment Map — 2026-10-21

**Order:** the Captain — "all gathered user stories must be also in alignment."
**Sets aligned here:**

| Set | File | Records | Span |
|---|---|---|---|
| Jira set ("A") | `~/workspace/stories-board/all-stories-v2.json` | 1,192 | 1,153 Jira issues (PMC keys; USS is the current project key, PMC the former) + 39 Captain's-calls drafts not in Jira |
| Conversations set ("C") | `~/workspace/stories-board/conversation-stories-draft-2026-10-21.json` | 601 (stories 400–1000) | Episodes dated 2026-09-14 → 2026-10-16 |
| Macros | `~/workspace/stories-board/conversation-macros-2026-10-21.json` | 601 (MACRO-400…1000) | 1:1 with set C — verified: the `from_story` values are exactly 400–1000, each once |

**Method.** Counts were computed from the JSON files with a keyword classifier over each record's title + summary + labels (Python, 2026-10-21). A story is counted **once per pillar**; a story may sit in several pillars, so pillar totals exceed the record counts. Macros inherit their source story's pillars through the verified 1:1 mapping, so the macro column equals the C column by construction. Records no pillar claims are reported as unclassified — not forced into a theme. Status mix, for reference: A = To Do 904 · DONE 208 · In Progress 41 · drafts 39. C = Done 402 · In Progress 175 · To Do 24. Macros = 576 procedures · 25 records.

**Alignment pillars** are drawn from the standing record (`~/dreams/alignment/derived/ALIGNMENT_SYNTHESIS.md`, `~/MEMORY.md`): the Captain sets direction and holds every merge/deploy/delete/send gate; Eve runs operations and reports with verifiable proof; the patient mission line is "predict the future so the patient doesn't have to"; consolidation is staged, inventory-first, deletes gated; the TTS log is private and appears in this map only as production counts — no TTS content is indexed here.

## Pillar counts

| Pillar | A (Jira set, 1,192) | C (Conversations, 601) | Macros (601) |
|---|---:|---:|---:|
| Command structure & governance | 167 | 19 | 19 |
| Patient mission & wellbeing | 86 | 18 | 18 |
| Consolidation, mirrors & migration | 225 | 75 | 75 |
| Contacts & address book | 14 | 27 | 27 |
| Music & ministry | 87 | 27 | 27 |
| Security & identity | 229 | 88 | 88 |
| CI, SQA & builds | 388 | 80 | 80 |
| Memory archive & databases | 362 | 69 | 69 |
| Ship site & interface | 318 | 73 | 73 |
| Cross-AI comms & automation | 150 | 30 | 30 |
| Monopoly & creative works | 24 | 20 | 20 |
| Media & audiobooks (production) | 64 | 42 | 42 |
| Letters, calendar & life admin | 65 | 50 | 50 |
| **Total pillar assignments** | **2,179** | **618** | **618** |
| Distinct records in ≥1 pillar | 1,093 | 433 | 433 |
| Unclassified by the keyword pass | 99 | 168 | 168 |

Reading of the table: the Jira set is the engineering backlog — CI/SQA, databases, and the site dominate, and it carries the mission500 block (exactly 500 records labeled `mission500`, USS-658…1158, single gap at 834). The Conversations set is the lived record — security events, consolidation work, and life admin weigh heavier there, and contacts work appears 27 times against the Jira set's 14 because most contacts operations were ordered and executed in conversation before they were ticketed.

## Pillar detail (examples from the data)

- **Command structure & governance** — A: PMC-1 "Manual test", PMC-2 "Go live" (the founding epics). C: #434 "Robert is Lead SQA Overseer", #534 "Security approval cards stay user-tapped". The governing stories live mostly in the Captain's-calls hierarchy (Epic C) and standing-rule records in C; the low C count is a keyword artifact — governance is stated once and then assumed.
- **Patient mission & wellbeing** — A: PMC-100/110/111 (care-circle and doctor-portal verification records); the mission500 "Patient App & Health" deck. C: #461 "Care and home-safety databases built", #496 "Hospital bedside standards research completed". The mission statement itself is cross-referenced below (panel E1).
- **Consolidation, mirrors & migration** — A: PMC-10 "Snapshot: encryption, backups & cloud mirrors", PMC-411 "[BRIDGE] Consolidate repos into keeper by deck". C: #404 "iCloud contacts dedupe — exact duplicates approved", #413 "Contacts post-dedupe export built and encrypted".
- **Contacts & address book** — A: PMC-11 "Snapshot: contacts deduplication", PMC-78/79 (iPhone count discrepancy; "Update all contacts" scope). C: #402 "Eve made single point of contact for the dev lifecycle", #404, #413. Protected records (Snyder/Sembrat) are excluded from every assignment pass by standing order.
- **Music & ministry** — A: PMC-85 "CR: Plan SoundCloud upload workflow". C: #427 sits in Monopoly below; music in C is largely carried inside church/organ episodes classified under life admin and ministry keywords (#403, #423, #426 matched on Jira/site terms instead — a known classifier limit, see Gaps).
- **Security & identity** — the largest C pillar (88). A: PMC-10, PMC-339 "[SEC] Mandatory second factor", PMC-407 (credential rotation). C: #409 "Azure test lab approved — four VMs, blocked in Azure", #414 "Cross-AI Azure coordination notice posted".
- **CI, SQA & builds** — the largest A pillar (388), reflecting the SQA-overseer backlog and the mission500 build/verify/secure/document/scale label lattice (labels `build`, `verify`, `secure`, `document`, `scale` ×100 each in the export). C: #401 "Core connectors connected and ready", #408 "Alpha vision — build his life one memory at a time".
- **Memory archive & databases** — A: PMC-7 "ManuelOps program snapshots & tracking", PMC-9 "Snapshot: beta test pass". C: #411 "brain — peer-to-peer database idea disclosed", #429 "PDF catalog database built".
- **Ship site & interface** — A: PMC-13 "Snapshot: Jira/GitHub integration", PMC-27. C: #421 "GitHub access restored", #422 "Jira and GitHub connected", #426 "Migration scaffold built for GitHub and pianomanuel.com".
- **Cross-AI comms & automation** — A: PMC-76, PMC-90 "CR: Verify daily release-book cron delivery", PMC-120. C: #405 "Import past work from Grok and Meta", #415 "Daily Eve-Grok AI sync set up". Note the standing fact: the Grok ack loop has been silent since Oct 14; the pipe is checked hourly regardless.
- **Monopoly & creative works** — A: PMC-16 "Hotel / Floors / New Levels", PMC-134 "Captain's Log — Ship's World records", PMC-147. C: #427 "Monopoly board — Levels 2 through 5 drafted", #446 "3-D Monopoly exterior — Ascending Tower chosen". The cosmology is the Captain's copyrighted work (© 2026 Joseph Robert Manuel, IV), never for sale — see cross-reference 13 below.
- **Media & audiobooks (production)** — production records only (renders, builds, deliveries). A: PMC-25, PMC-83. C: #459 "Bubble of Life video generated and shared", #476, #499. No private content is indexed in this pillar.
- **Letters, calendar & life admin** — A: PMC-87, PMC-88, PMC-127. C: #451 "All 258 Gmail filters deleted", #462 "Combined resume completed and emailed".

## Cross-references — where the two sets cover the same event

Thirteen overlaps were established. Twelve come from the Conversations extraction itself: episodes deliberately skipped because set A already carries them (documented in `conversation-stories-draft-2026-10-21.md`). One further overlap was found by a computed title-similarity pass (Jaccard ≥ 0.45 over normalized titles) across all 601 × 1,192 title pairs — it returned exactly one additional candidate, listed as #13. The two sets are otherwise complementary by construction: C was built to record what A did not already carry.

| # | Event | Conversations side | Jira-set side |
|---|---|---|---|
| 1 | Encryption key lives only on the big-three clouds (Sep 16) | skipped episode | Captain's-calls panel **B5** "Encrypted backups, mirrors, and the Keys rule"; also PMC-82 (CR: verify key copies) |
| 2 | Final beta sign-off gate (Sep 16) | skipped episode | **PMC-206** "Final beta sign-off gate (Robert's release gate)" |
| 3 | AI Exchange of Concentric Circles of Joy built (Sep 18) | skipped episode | **PMC-195** "AI Exchange — Concentric Circles of Joy" (also an epic key for 12 stories) |
| 4 | GitHub↔Jira integration verified healthy (Sep 30) | skipped episode | **PMC-13** "Snapshot: Jira/GitHub integration" |
| 5 | Single point of entry website — working build (Oct 1) | skipped episode | **PMC-272** "Single-point-of-entry website — working build staged (2026-10-01)" |
| 6 | Azure is a blocker (Oct 9) | skipped episode | **PMC-350** "Azure is a blocker"; also panel C5 |
| 7 | TEMP Jira automation rule (Oct 14) | skipped episode | **PMC-395** "[SECURITY] Turn off the failing TEMP Jira automation rule" |
| 8 | "Predict the future so the patient doesn't have to" (Oct 15) | skipped episode | Captain's-calls **Epic E / panel E1** "The patient-centered app"; also PMC-208 "Help the patient: patient-centered beta foundation" |
| 9 | Consolidate all repos into the keeper (Oct 16) | skipped episode | **PMC-411** "[BRIDGE] Consolidate repos into keeper by deck" |
| 10 | Keeper CI — remove Deploy to Dev / GitHub Pages (Oct 17) | skipped episode | **PMC-631** "Remove GitHub Pages dependency from Deploy to Dev" |
| 11 | iPad contacts influx — fix and de-dupe authorized (Oct 19) | skipped episode | **PMC-645** "Fix iPad contacts influx" |
| 12 | Login → bridge → Secret Room flow (Oct 19) | skipped episode | **PMC-654** "Test: login → bridge → Secret Room flow" (Epic PMC-644 flow) |
| 13 | Monopoly — never for sale | **C #504** "Monopoly Beta 1.01 — never for sale" (kept in C: the Beta 1.01 declaration is a distinct dated event) | Captain's-calls panel **D6** "The Monopoly cosmology — his copyright, never for sale" |

## Gaps — stated plainly

1. **109 genuine Conversations episodes are not in any set yet.** They passed every dedupe check but fall after #1000 in chronological order (Oct 16–21) and are held over for the next number range — listed in full in the appendix of `conversation-stories-draft-2026-10-21.md` (counted: 109 lines). They include the Oct 21 execution day itself (iPhone dedupe, cleanup, web-database load), so the Conversations set currently ends Oct 16 while the work it describes continued to Oct 21.
2. **Four days yielded no Conversations episodes:** Sep 22, Sep 25, Sep 26, Sep 27 — thin logs whose content was routine or restated elsewhere (per the draft report). The Jira set covers those dates only sparsely (created-date counts: Sep 25 ×2, Sep 26 ×33 in A — A's `created` field is the Jira creation date, not the event date, so the two sets' calendars are not directly comparable).
3. **Unclassified remainder:** 99 A records and 168 C records matched no pillar keyword. In C these are largely Gmail/inbox administration beyond the added vocabulary, one-off life episodes, and short device notes (e.g. #400 "Robert names his assistant Eve", #524 "reMarkable 2 claimed", #482 "FDA Class II submission request declined"). They are indexed in the JSON; they are not unaligned — the keyword pass is.
4. **Ten C stories resisted macro conversion** (400, 434, 447, 478, 524, 606, 695, 776, 847, 927) — founding facts, partnership definitions, and standing rules that converted awkwardly; the macros report flags them as the first candidates for the Captain's once-over.
5. **25 macros are records, not procedures** (life events and declarations that cannot honestly be run again); their triggers are all "On occurrence".
6. **Set A's identity seam:** records carry PMC keys from the Oct 20 export; the project key is now USS. Cross-references above cite the keys as they appear in the file. The 39 Captain's-calls drafts have no Jira key at all (cited by panel ID: B5, C5, D6, E1).
7. **The macros have no home yet.** Keeper macros library, Jira automation, or Confluence pages — the choice is the Captain's and is recorded as undecided in the macros report.

## Bottom line

1,192 + 601 records, one index. Thirteen verified overlaps, zero double-counted events between the sets, 109 episodes honestly waiting for the next range, and every record reachable from at least one pillar or named in the unclassified remainder above.

— Eve, ship's record-keeper, 2026-10-21

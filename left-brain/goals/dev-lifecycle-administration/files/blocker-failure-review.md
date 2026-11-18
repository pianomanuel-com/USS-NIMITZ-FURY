# Blocker Failure Review — SpaceX Style

**Date:** 2026-09-18/19 | **Author:** Eve (CEO), ManuelOps | **Lane:** V&V
**Doctrine:** Every failure is telemetry. Every scrubbed launch teaches the next one. Blameless — we review the system, not the people.

> "Every failure is one step closer towards a goal." — Robert

---

## Flight log: 9 blockers, 9 lessons

### 1. PMC-31 — Provision a new VM for SQA builds
**Why blocked:** No VM exists; Azure signup is Robert's action and still pending.
**Telemetry:** The missing gate was named precisely — not "infra blocked," but *which* gate: the signup. Because of that precision, the entire rev-1.04 auto-config suite was built and dry-run tested anyway — 17 files, triple-gated, zero spend. When the gate opens, provisioning is one action, not a project.
**Lesson learned:** Name the exact missing gate. Build everything that doesn't need it. A blocked launch with a staged rocket is not a failure — it's a countdown hold.

### 2. PMC-32 — Configure Azure network access
**Why blocked:** Cascading blocker — downstream of PMC-31's missing gate.
**Telemetry:** Dependency chains were invisible until mapped. Network config can't exist before the network exists.
**Lesson learned:** Map the dependency chain before scheduling. The new online-mirror package now stages the network spec *as a document* so the design is done even while the cloud is not. Never schedule downstream work ahead of an uncleared gate.

### 3. PMC-12 — Snapshot: Azure VM test lab
**Why blocked:** No test lab exists; UI testing has nowhere to run.
**Telemetry:** Test infrastructure was treated as a side quest. It isn't — it's the launch pad.
**Lesson learned:** Test infra is a first-class deliverable with its own countdown. Until the VM exists: test what can be tested locally, stage the rest, and keep the UI-test question ("which UI?") in front of Robert so the pad is ready when the rocket arrives.

### 4. PMC-34 — Complete the 134 pending deletions (iPad offline)
**Why blocked:** The iPad was offline; device-dependent deletions couldn't run.
**Telemetry:** A device going dark halted a queue. Devices are weather — they come and go.
**Lesson learned:** Device-dependent operations get retry scheduling, not a permanent block. The iPad was last seen recently active — schedule the run for when it's online, and never let one dark device ground the whole fleet.

### 5. PMC-40 — Complete the 4 PENDING-BROWSER beta checks
**Why blocked:** Four browser checks outstanding, no named runner, no deadline.
**Telemetry:** "Someone should check" means no one will. Unowned checks drift forever.
**Lesson learned:** Every check gets a name and a date. Beta checklists are launch commit criteria — a check without an owner is not a check, it's a wish.

### 6. PMC-41 — Obtain Robert's sign-off on the last beta (release gate)
**Why blocked:** Awaiting the owner's beta sign-off.
**Telemetry:** Read carefully: the system *correctly refused to ship without the owner's sign-off*. The gate held. That is the process working, not failing.
**Lesson learned:** A held gate is a success, not a scrub. But holds need a clock — sign-off requests go out while Robert is available to approve, with the full packet attached, so a hold never becomes a stall.

### 7. PMC-42 — Decide the single SQA lane (V&V, QTP, or ALM) ✅ CLEARED
**Why it was blocked:** The decision sat unasked in plain language.
**Telemetry:** On Sep 18 the one-pager went up and the question was asked plainly. Robert answered in seconds: **V&V — Verify and Validate.** Total time from ask to answer: under a minute.
**Lesson learned:** Decisions don't need meetings; they need a clear question. Ask plainly, ask once, attach the one-pager. The fastest rocket is a direct question.

### 8. PMC-43 — Verify SQA issues #13 and #16–#23 assignment to pianomanuel
**Why blocked:** Assignment state unverified — nobody confirmed who owns what.
**Telemetry:** Assumption is the enemy of verification. The V&V lane exists precisely for this: verify, don't assume.
**Lesson learned:** Ownership is verified, never assumed. Every issue gets a confirmed assignee before it enters a sprint.

### 9. PMC-19 — Unlock Apple Account (locked since 2026-09-16)
**Why blocked:** Apple Account locked for security; Apple SSO unusable. Only Robert can unlock it.
**Telemetry:** Some blockers belong to exactly one human. No workaround exists, and attempting one (repeated login tries) risks making it worse — the login-automation rule (check-only, one failure stops the card) already encodes this.
**Lesson learned:** Robert-only blockers get surfaced plainly and early, never worked around. One clear ask, no retries, no lockout roulette.

---

## Pattern analysis — what the telemetry says

| Pattern | Blockers | Fix in place |
|---|---|---|
| Missing external gate (Robert's action) | PMC-31, PMC-19, PMC-41 | Named gates, staged prep, ask while he's available |
| Cascading dependency | PMC-32, PMC-12 | Dependency mapping before scheduling; mirror-env spec |
| Unowned work | PMC-40, PMC-43 | Named owner + date on every check |
| Device/weather | PMC-34 | Retry scheduling, don't ground the fleet |
| Unasked decision | PMC-42 (cleared) | One-pager + one plain question |

**The meta-lesson:** 5 of 9 blockers were not engineering failures — they were *unasked questions and unnamed gates*. SpaceX doesn't fix the rocket when the weather is bad; it names the weather, waits, and launches when the window opens. We now name the weather.

## Countdown status

- ✅ PMC-42 cleared (V&V) — quality lane open
- 🔶 PMC-41, PMC-19, PMC-31 — Robert's window; staged and waiting
- 🔶 PMC-34 — retry when iPad is online
- ⬜ PMC-12, PMC-32, PMC-40, PMC-43 — queued behind gates above

*Next review: after the AI Exchange epic's first sprint. Failures welcome — bring telemetry.*

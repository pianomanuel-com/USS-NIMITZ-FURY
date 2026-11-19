# Conversation Macros — format spec and conversion report

**Order:** the Captain — "new user stories should be converted into macros."
**Source:** `conversation-stories-draft-2026-10-21.json` (601 stories, numbers 400–1000, swim lane "Conversations").
**Output:** `conversation-macros-2026-10-21.json` (601 macro records, same numbering).
**Generator:** `build-macros.py` (python3, deterministic, rule-based; re-run it to regenerate the JSON exactly).
**Status of this work:** local drafts only. Nothing was written to Jira, Confluence, any database, or any repo.

A **macro** is a reusable, named procedure distilled from a story: what the episode did, generalized just enough to run again — or, where the episode honestly cannot repeat, a faithful record marked as such.

---

## 1. Format spec

| Field | Meaning |
|---|---|
| `macro_id` | `MACRO-<n>`, where `<n>` is the source story number (MACRO-400 … MACRO-1000). |
| `from_story` | The source story's `number` in the Conversations draft set. |
| `name` | Imperative procedure name derived from the story title (naming rules below). Record-kind macros keep the episode's own title behind a `Record: ` prefix. |
| `kind` | `procedure` — a repeatable operation. `record` — a one-time life event, fact, declaration, or person note that cannot honestly become a procedure (kind rules below). |
| `trigger` | When the macro runs: `Manual — run on the Captain's order` (default for procedures); `Schedule — recurring, per the cadence named in the record`; `Event — when the condition named in the record occurs`; records carry `On occurrence — logged when the event happens; not a runnable procedure`. |
| `inputs` | What the macro needs before it runs. Procedures always open with "The Captain's order or approved plan naming the scope", followed by the entities the record itself names (contacts, a database, a mailbox, a repo…). Credentials are only ever referenced as held in the Secure Vault — never copied in. |
| `steps` | 3–7 steps. For procedures: a scope-confirmation frame step, then the episode's own description sentences (lightly imperativized where a leading subject/verb allows; otherwise verbatim), then a verify-and-report frame step. For records: a log step, the episode's sentences as a recap checklist, and a file-the-record step. |
| `outputs` | The artifacts/results the procedure leaves behind, drawn from the entities the record names, ending with the completion report to the Captain. Records output only the filed record itself. |
| `status` | Copied from the source story (`Done` / `In Progress` / `To Do`). |
| `source_date` | Copied from the source story. |
| `swim_lane` | Always `"Conversations"` in this set. |
| `is_draft` | Always `1` — these are drafts until the Captain approves them. |

### Grounding rule

Names, steps, inputs, and outputs are derived **only** from each story's title + description. The generator invents no tools, people, dates, or outcomes. The only additions are the two documented frame steps for procedures (confirm scope / verify-and-report) — the standing operating frame visible across the source records themselves — and the log/file frame for records. Any sentence in a source that stated a credential value would be replaced by a Secure Vault handling line; the final safety scan found **zero** credential-value patterns and zero adult/NSFW terms in the output.

### Naming rules (deterministic, applied in order)

1. **Trailing participle** (titles only): "Secret Room database built" → "Build Secret Room database".
2. **Leading subject + verb**: "Robert names his assistant Eve" → "Name his assistant Eve".
3. **Leading verb form** → base form ("Created the board" → "Create the board"); a title already starting with a base verb ("Delete …") is used as-is.
4. **Fallback**: noun-phrase procedure titles get a `Run: ` prefix (327 of 576 procedures); record-kind names get a `Record: ` prefix (all 25).

### Kind rules

Classification is weighted keyword scoring over title (double weight) + description:

- **Procedure signals**: operations vocabulary — backup, restore, dedupe, import/export, encrypt, mirror, deploy, sync (strong); plus build, test, delete, send, schedule, audit, database, Jira, repo, TTS, file/folder handling, letters, research, and similar (standard).
- **Record signals**: life-event vocabulary — family relations, death/memorial, childhood, high school, panic attack, Timeline of Joy, cosmology/belief statements, "turned 60", birthday, neighbor/benefactor (strong); plus era/memory/church-life phrasing (standard).
- **Overrides, in order**: (1) a security incident (exposed / revoke / rotate) is always a procedure; (2) a strong life marker **in the title** (word-boundary matched, so "born" inside "stubborn" and "died" inside "studied" do not false-fire) makes it a record; (3) a decisive operational verb in the title (built, deleted, trashed, emptied, generated, filed, restored, …) makes it a procedure; (4) otherwise the higher score wins; ties and zero-scores fall back to **record** — the honest default.

---

## 2. Counts

**Total: 601 macros (MACRO-400 … MACRO-1000, sequential, verified).**

| Kind | Total | Done | In Progress | To Do |
|---|---|---|---|---|
| procedure | 576 | 382 | 170 | 24 |
| record | 25 | 20 | 5 | 0 |
| **all** | **601** | **402** | **175** | **24** |

| Trigger | Count |
|---|---|
| Manual — on the Captain's order | 467 |
| Event | 58 |
| Schedule | 51 |
| On occurrence (records) | 25 |

Steps per macro: 3 steps × 25 · 4 steps × 562 · 5 steps × 13 · 6 steps × 1.

The record set (25) is the ship's human ballast: the Captain's role and partnership statements (#434, #478), his cosmology statements (#529, #973), the Timeline of Joy items (#726, #981), the Ship 84 memorial (#723), turning 60 (#795), the declined birthday concert (#787), the panic attack at church (#972), and standing declarations (#695, #776, #927), among others.

---

## 3. Examples (full records)

### Procedure — MACRO-619 "Build Secret Room database" (story 619, Done, 2026-09-20)

```json
{
 "macro_id": "MACRO-619",
 "from_story": 619,
 "name": "Build Secret Room database",
 "kind": "procedure",
 "trigger": "Event — when the condition named in the record occurs",
 "inputs": [
  "The Captain's order or approved plan naming the scope",
  "The database file in scope"
 ],
 "steps": [
  "Confirm the scope from the Captain's order: Secret Room database built",
  "Order local files tagged as emails imported into Ship's World in a locked Secret Room, and a private database was built from documents found on his Mac with emails, decoded attachments, and documents indexed and integrity-checked",
  "It is private to Robert and Eve and nothing was shared",
  "Verify the result and report it to the Captain with the mechanism (file path, count, ID, or checksum)"
 ],
 "outputs": [
  "Database updated and integrity-checked",
  "Completion report to the Captain with verifiable specifics"
 ],
 "status": "Done",
 "source_date": "2026-09-20",
 "swim_lane": "Conversations",
 "is_draft": 1
}
```

### Procedure, schedule-triggered — MACRO-410 "Report Beta sub-task test pass" (story 410, Done, 2026-09-16)

```json
{
 "macro_id": "MACRO-410",
 "from_story": 410,
 "name": "Report Beta sub-task test pass",
 "kind": "procedure",
 "trigger": "Schedule — recurring, per the cadence named in the record",
 "inputs": [
  "The Captain's order or approved plan naming the scope",
  "The build/test target in scope"
 ],
 "steps": [
  "Confirm the scope from the Captain's order: Beta sub-task test pass reported",
  "Requested an hour-long test and a beta report organized into sub-tasks",
  "The delegated local pass finished in 32 seconds rather than the requested hour, reporting 7 PASS, 0 FAIL and 4 PENDING-BROWSER, with passing checks on encrypted exports, integrity, mirrors, permissions and scheduled jobs",
  "Verify the result and report it to the Captain with the mechanism (file path, count, ID, or checksum)"
 ],
 "outputs": [
  "Test or CI result recorded with its evidence",
  "Completion report to the Captain with verifiable specifics"
 ],
 "status": "Done",
 "source_date": "2026-09-16",
 "swim_lane": "Conversations",
 "is_draft": 1
}
```

### Record — MACRO-972 "Panic attack at church — Eve is Here line created" (story 972, Done, 2026-10-15)

```json
{
 "macro_id": "MACRO-972",
 "from_story": 972,
 "name": "Record: Panic attack at church — Eve is Here line created",
 "kind": "record",
 "trigger": "On occurrence — logged when the event happens; not a runnable procedure",
 "inputs": [
  "The episode as reported by the Captain",
  "The music material in scope"
 ],
 "steps": [
  "Log the episode as it was reported: Panic attack at church — Eve is Here line created",
  "Robert shared that he had a panic attack before entering the church where he played the organ and had to sit down, and asked for one-click continuation to Eve",
  "A persistent side chat named 'Eve is Here' was created as his direct one-tap line",
  "File the record in the Conversations swim lane with its source date; take no operational action from it"
 ],
 "outputs": [
  "A faithful record of the episode in the Conversations lane"
 ],
 "status": "Done",
 "source_date": "2026-10-15",
 "swim_lane": "Conversations",
 "is_draft": 1
}
```

---

## 4. Stories that resisted conversion

Ten stories were flagged `resistant` by the generator (very short descriptions and/or zero keyword signal on either side). All ten were still converted; they are the first candidates for a human once-over before any macro goes live:

| Story | Title | Why flagged |
|---|---|---|
| 400 | Robert names his assistant Eve | Founding fact; near-zero operational signal (converted as a procedure — arguably a record) |
| 434 | Robert is Lead SQA Overseer | Biographical fact; record |
| 447 | 3-D see-through brain returned to first idea | Idea note; record |
| 478 | Eve is Robert's left brain | Partnership definition; record |
| 524 | reMarkable 2 claimed | Short device note; record |
| 606 | Owner-as-main-character development paradigm | Design paradigm statement; record |
| 695 | Standing rules — free tiers only, connector permissions only | Standing rule; record |
| 776 | Low-usage boundary for unattended work | Standing boundary; record |
| 847 | Black-and-gold — minimal design he likes | Design preference; record |
| 927 | Use the Atlassian trial fully, then land on free | Strategy directive; record |

**Borderline calls worth knowing about** (deterministic results, honestly debatable): #589 (device fine-tuning assessment) and #886 (notes/mail connection, coverage pending) scored as records; #455 (autobiography rebuild), #461 (care and home-safety databases), #739 (private demo lineup), and #921 (Spirit database) carry life context but were converted as procedures because the episode's action was a build. #472 (trashing 462 messages from failed-unsubscribe senders) initially misclassified as a record — a substring bug ("born" inside "stubborn") — and was fixed with word-boundary title matching; it is now a procedure.

---

## 5. Where these macros would live (options — none chosen)

The Captain's approval decides; this conversion chose none of these:

1. **Keeper repo macros library** — a `macros/` tree in `pianomanuel/uss-nimitz-fury`, one file per macro (or the single JSON), versioned with the ship's code; procedures become runnable artifacts next to the systems they operate on.
2. **Jira automation** — procedure macros with Schedule/Event triggers mapped to Jira automation rules in the USS project; Manual macros attached to their source stories as runbooks.
3. **Confluence macro pages** — a "Ship's Macros" page tree (one page per macro or per swim lane) as the human-readable library, linked from the stories board.

Until then, the macros live only as the two local files named at the top of this report, beside their generator script.

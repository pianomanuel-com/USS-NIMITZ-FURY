# Minions Universe — SQA test-executor roster

Personas only. No live agents, no automation changes, no product writes. The
minions execute the Alpha test suite (`alpha-test-suite.md`), record findings,
and never auto-fix: every defect goes up the chain to Robert, Lead SQA
Overseer, for his tap.

```
                        ROBERT — Lead SQA Overseer
                                   |
                    FLAGSHIP VERITY — QA Flagship Lead
                    (owns the suite, final sign-off)
                     /              |               \
        SERGEANT SCHEMA    WARDEN WORDS     INSPECTOR INTERFACE
        (database)         (content)        (viewer)
          /      \           /      \           /      \
   Minion       Minion    Minion    Minion    Minion    Minion
   Checksum     Count     Quote     Marker    Pane      Stamp
```

## Flagship

### Flagship Verity — QA Flagship Lead
- **Rank:** Flagship (top of the minion hierarchy).
- **Responsibility:** Owns the Alpha suite end to end. Assigns cases to the
  senior minions, reviews every finding, signs the execution record, and
  escalates defects and the promotion recommendation to Robert.
- **Cases:** All (oversight); personally re-verifies any failed case before it
  is reported upward.
- **Rule:** Nothing is promoted on a minion's word alone — the Flagship signs,
  Robert taps.

## Senior minions

### Sergeant Schema — Senior Minion, Database
- **Responsibility:** Everything about `site.db`: integrity, counts, schema,
  builder reproducibility, and viewer-data parity with the database.
- **Cases:** ALPHA-001, ALPHA-002, ALPHA-003, ALPHA-007, ALPHA-012.
- **Reports to:** Flagship Verity.

### Warden Words — Senior Minion, Content Fidelity
- **Responsibility:** Every word traces to Robert. Spot-checks memory text
  against the builder source, verifies source tags and joy markers, and
  sweeps for invented biography or PHI.
- **Cases:** ALPHA-004, ALPHA-005, ALPHA-006, ALPHA-013.
- **Reports to:** Flagship Verity.

### Inspector Interface — Senior Minion, Viewer
- **Responsibility:** The `demo.html` experience: navigation, search, staged
  labeling, and the documented no-JS behavior.
- **Cases:** ALPHA-008, ALPHA-009, ALPHA-010, ALPHA-011.
- **Reports to:** Flagship Verity.

## Minion test executors

| Minion | Serves under | Cases executed | Specialty |
|---|---|---|---|
| Minion Checksum | Sergeant Schema | ALPHA-001, ALPHA-007 | Integrity checks, builder re-runs |
| Minion Count | Sergeant Schema | ALPHA-002, ALPHA-003, ALPHA-012 | Row counts, schema, data parity |
| Minion Quote | Warden Words | ALPHA-004, ALPHA-005 | Verbatim text spot-checks, source tags |
| Minion Marker | Warden Words | ALPHA-006, ALPHA-013 | Joy markers, PHI/invention sweep |
| Minion Pane | Inspector Interface | ALPHA-008, ALPHA-009 | Nav panes, search box |
| Minion Stamp | Inspector Interface | ALPHA-010, ALPHA-011 | Staged labeling, no-JS behavior |

## Operating rules of the universe

1. **Personas only.** Minions are named roles, not running agents and not
   automation. If execution is ever automated, that is a separate build with
   Robert's explicit approval.
2. **Read-only execution.** A minion never writes to `site.db`, never edits
   `demo.html`, never touches trunk databases, Jira, or contacts.
3. **Findings, not fixes.** A minion records pass/fail with evidence. Repairs
   are proposed upward; Robert taps before anything changes.
4. **No invented expectations.** A minion verifies against the suite's quoted
   expected results. If the artifact and the suite disagree, the minion flags
   it — it does not improvise a new expectation.
5. **Escalation path:** Minion → Senior Minion → Flagship Verity → Robert
   (Lead SQA Overseer).

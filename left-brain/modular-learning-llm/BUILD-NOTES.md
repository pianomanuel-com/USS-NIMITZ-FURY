# Build Notes — modular learning LLM scaffold (2026-09-30, ~02:30 AM EDT)

## What was built

In `~/workspace/modular-learning-llm/` — a working Python scaffold (stdlib
only, no installs), verified by `demo.py`:

- `store.py` — `VersionedStore`: per-module JSON document (`version`,
  `observations`, `knowledge`, `meta`); atomic temp-file writes; old files
  merge over defaults.
- `module_base.py` — `BaseModule` with the four-verb contract
  (`observe`/`learn`/`recall`/`status`), the `Distiller` protocol (the seam
  where a real LLM plugs in), and the deterministic `RuleBasedDistiller`.
- `registry.py` — `Registry` (routes events to accepting modules) and
  `Orchestrator` (single `ingest`/`learn_all`/`recall_all`/`status_all` surface).
- `memory_module.py` — catch-all log; distills to daily-log lines
  (`- [kind|salience] text`).
- `sentinel_module.py` — `OldSentinel`/`SavedSentinel`/`NewSentinel` classes
  from the directive; varying `flags` dict per sentinel; `evaluate(state)`
  runs firing predicates; sentinel definitions persist across restarts
  (predicates are runtime-only and intentionally not persisted).
- `story_module.py` — narrative fragments grouped into threads on `learn()`.
- `demo.py` — end-to-end pass on clearly-labeled synthetic data (fictional
  "Captain Ada" of "Greyharbor"): ingest → learn → sentinel evaluation →
  recall → status. Prints what each module learned.
- `ARCHITECTURE.md` — full design doc with ASCII diagram.
- `demo_data/` — persisted stores from the last demo run (regenerated fresh
  each run).

Verification: `demo.py` exits 0; persistence round-trip tested (sentinel
defs with old/saved/new classes restored after re-instantiation); every
module's `learn()` output inspected.

## Design decisions (reasonable calls, Robert to correct)

1. **"Learning" = accumulation + distillation, not fine-tuning.** Stated
   plainly everywhere. No weights, no training calls, by design.
2. **Memory module accepts everything** (`handles = ("*",)`), mirroring the
   standing rule that all memories are P1. Domain modules are selective.
3. **Sentinel firing predicates are runtime-only.** Persisting lambdas is a
   trap; definitions (name/trigger/flags/class) persist, predicates are
   re-attached by the owning code each session.
4. **Flag semantics deliberately un-invented.** The stub records flags as an
   open dict; what they vary on awaits the Oct 1 design session.
5. **Flat layout** (no package) to keep the scaffold dependency- and
   ceremony-free.
6. **JSON stores, not SQLite** — for now. SQLite is the obvious next step if
   knowledge grows large or needs querying.

## Open questions for Robert

1. **What should "learning" mean per module — accumulation, or real model
   fine-tuning someday?** The scaffold assumes the former; the `Distiller`
   interface supports an LLM-backed distiller, but nothing here trains.
2. **Where should a real LLM backend plug in?** Proposed: behind the
   `Distiller` interface (summarize observations → knowledge entries) and a
   future `Responder` (compose answers from recalled entries). Which LLM
   service, and on whose credentials/approval?
3. **Which modules next?** Candidates: music (works/practice), health
   (trends only — never prognosis), calendar, finance.
4. **Sentinel design (Oct 1 session):** what does a sentinel *send*, to whom,
   on what trigger? What do the varying flags vary *on*? Which existing
   watches are "old" vs "saved"?
5. **Scale:** stay on JSON files, or move stores to SQLite now?
6. **The time-travel site:** is it the patient companion, the autobiography
   site, or a new thing — and does this brain power it?

## How to run

```
cd ~/workspace/modular-learning-llm
python3 demo.py
```

No installs, no network, no real data. Synthetic demo content only.

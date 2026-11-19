# Modular Learning LLM — Architecture

**Status: scaffold (framework), not a trained model.** Nothing here trains,
fine-tunes, or calls any model. "Learning" in this system means *accumulation
plus distillation*: modules collect observations in their domain and distill
them into versioned, durable knowledge. The seams where a real LLM backend
would plug in are defined as interfaces (see "Where the LLM plugs in").

Built from Robert's 2026-09-30 directive ("Create modular learning LLM") and
the sentinel directive (`~/workspace/sentinel-design/DIRECTIVE-2026-09-30.md`).

## The idea in one paragraph

Instead of one monolithic model trying to know everything, the life-events
brain is a **registry of learning modules** — memory, sentinels, stories,
and later music, health, calendar — each learning *within its own domain*,
composed through a **central orchestrator**. Modules are isolated (own store,
own logic, never call each other); composition happens only through the
orchestrator, which routes observations in, fans recall queries out, and runs
learning across all modules.

## Diagram

```
                         +-------------------+
                         |   Orchestrator    |
                         | ingest / learn /  |
                         | recall / status   |
                         +--------+----------+
                                  |
            +---------------------+---------------------+
            |                     |                     |
     +------v------+       +------v------+       +------v------+
     |   memory    |       |  sentinel   |       |    story    |
     |  (catch-all |       | (old/saved/ |       | (fragments  |
     |   log)      |       |  new)       |       |  -> threads)|
     +------+------+       +------+------+       +------+------+
            |                     |                     |
     +------v------+       +------v------+       +------v------+
     | memory.json |       |sentinel.json|       | story.json  |
     +-------------+       +-------------+       +-------------+
        versioned, per-module knowledge stores (JSON)

     +---------------------+
     | Distiller (interface)|
     | RuleBasedDistiller   |  <-- default, deterministic
     | LLMDistiller         |  <-- future: plugs in here, same interface
     +---------------------+
```

## The module contract

Every module implements four verbs (`module_base.py::BaseModule`):

| Verb | Meaning |
|---|---|
| `observe(event)` | Accept one raw observation dict into the input buffer. Returns True if the module handles that event type. |
| `learn()` | Distill buffered observations into durable knowledge entries, bump the store version, clear the buffer. Returns the new entries. |
| `recall(query)` | Keyword search over distilled knowledge. Returns matching entries. |
| `status()` | Health snapshot: pending observations, knowledge count, store version, learn runs. |

A module also declares `handles` — the event types it accepts (e.g.
`("watch", "flag")`). The memory module declares `("*")`: it is the
catch-all durable log, the way a brain records everything.

## Isolation vs. composition

- **Isolation:** each module owns exactly one store file and its domain
  logic. Modules never import or call each other. A bug in the story module
  cannot corrupt sentinel knowledge.
- **Composition:** the `Orchestrator` (`registry.py`) is the only shared
  surface. `ingest(event)` routes to every accepting module; `learn_all()`
  learns everywhere; `recall_all(query)` fans out and tags hits by module
  name. Cross-module insight (e.g. "this story mentions a watched event")
  belongs in the orchestrator or a future composer module — never in
  module-to-module calls.

## The learning cycle

```
observe  ->  [buffered observations]  ->  learn()  ->  [knowledge vN+1]
   ^                                                        |
   | distiller distills              recall(query) searches |
   +--- RuleBasedDistiller today; LLMDistiller later  -----+
```

Knowledge entries are structured dicts (`kind`, `text`, `salience`,
`distiller`, `distilled_at`, ...), versioned per store. History is never
rewritten — `learn()` only appends.

## The sentinel classes (from the directive)

`sentinel_module.py` implements the three classes from Robert's directive:

- **OldSentinel** — watches that already existed (e.g. daily contact-count watch).
- **SavedSentinel** — watches the user explicitly kept (e.g. the morning story nudge).
- **NewSentinel** — watches created from newly learned observations (`learn()`
  turns `watch`-type observations into these).

Each sentinel carries **flags that vary** (a plain dict: cadence, channel,
quiet hours...). What the flags vary *on*, and what a sentinel sends to whom
on which trigger, are open questions queued for the Oct 1 design session —
the stub records the shape honestly instead of inventing answers.

## Where the LLM plugs in (interfaces, not calls)

1. **`Distiller` protocol** (`module_base.py`): `distill(module_name,
   observations) -> [knowledge entries]`. The default `RuleBasedDistiller`
   is deterministic. A future `LLMDistiller` implements the same method
   ("summarize these observations into knowledge entries") and is injected
   via `BaseModule(distiller=...)`. Nothing else changes.
2. **Future `Responder`**: at recall time, compose an answer from retrieved
   entries across modules. Same injection pattern; not built yet.

No training-service calls exist anywhere in this scaffold, and none are
planned for the scaffold itself — the LLM is a *component behind an
interface*, not the system.

## Starter modules

- **memory** (`memory_module.py`) — durable log; distills to daily-log lines
  (`- [kind|salience] text`), matching the existing memory-log format.
- **sentinel** (`sentinel_module.py`) — old/saved/new watches; `evaluate(state)`
  runs firing predicates against a state dict.
- **story** (`story_module.py`) — narrative fragments grouped into threads.

## Roadmap (Robert's call)

Music module (works, practice log), health module (trends only — never
prognosis, per the standing rule), calendar module, finance module. Each is
a new `BaseModule` subclass + registration — no framework changes needed.

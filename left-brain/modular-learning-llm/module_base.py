"""The module contract for the modular learning LLM scaffold.

Every module implements the same four verbs:

    observe(event)  -- accept one raw observation into the input buffer
    learn()         -- distill buffered observations into durable knowledge
    recall(query)   -- keyword search over distilled knowledge
    status()        -- health snapshot for the orchestrator

"Learning" here is explicit and honest: it is *accumulation plus
distillation* — structured observations are distilled by a Distiller into
versioned knowledge entries. It is NOT model fine-tuning. No weights exist,
no training service is called, and none is needed for the scaffold to work.

Where a real LLM plugs in
--------------------------
The ``Distiller`` protocol is the seam. The default ``RuleBasedDistiller``
is fully deterministic (grouping, formatting, keyword extraction). A future
LLM-backed distiller implements the same ``distill(module_name,
observations)`` method — e.g. "summarize these observations into knowledge
entries" — and is injected via ``BaseModule(distiller=...)``. Nothing else
changes. The same pattern would apply to a future ``Responder`` used at
recall time to compose answers from retrieved entries.
"""

from __future__ import annotations

import os
import time
from typing import Any, Dict, List, Protocol, runtime_checkable

from store import VersionedStore


@runtime_checkable
class Distiller(Protocol):
    """The seam where a real LLM backend would plug in."""

    def distill(self, module_name: str, observations: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Turn raw observations into durable knowledge entries."""
        ...


class RuleBasedDistiller:
    """Deterministic default distiller. No LLM involved.

    Normalizes each observation into a knowledge entry. Modules override
    ``BaseModule.distill`` when they need domain-specific shaping.
    """

    def distill(self, module_name, observations):
        entries = []
        for ob in observations:
            entries.append(
                {
                    "kind": ob.get("kind", "fact"),
                    "salience": ob.get("salience", "medium"),
                    "text": str(ob.get("text", "")).strip(),
                    "source": "observation",
                    "distiller": "rule-based",
                    "distilled_at": time.time(),
                }
            )
        return [e for e in entries if e["text"]]


class BaseModule:
    """Base class every learning module extends."""

    name = "base"
    domain = "base domain — override me"
    # Event types this module accepts. "*" means "everything" (the memory
    # module intentionally catches all, the way a brain logs everything).
    handles = ("*",)

    def __init__(self, data_dir="data", distiller=None):
        self.store = VersionedStore(os.path.join(data_dir, self.name + ".json"))
        self.distiller = distiller or RuleBasedDistiller()

    # -- contract ---------------------------------------------------------
    def accepts(self, event):
        event_type = event.get("type", "*")
        return "*" in self.handles or event_type in self.handles or event_type == "*"

    def observe(self, event):
        """Buffer one raw observation. Returns True if accepted."""
        if not self.accepts(event):
            return False
        self.store.append_observation(event)
        self.store.save()
        return True

    def learn(self):
        """Distill buffered observations into durable knowledge.

        Returns the new knowledge entries. The observation buffer is
        cleared only after distillation succeeds.
        """
        observations = self.store.doc["observations"]
        if not observations:
            return []
        entries = self.distill(observations)
        self.store.add_knowledge(entries)
        self.store.clear_observations()
        self.store.save()
        return entries

    def distill(self, observations):
        """Domain-specific shaping hook. Override in subclasses."""
        return self.distiller.distill(self.name, observations)

    def recall(self, query):
        """Keyword search over distilled knowledge. Returns matching entries."""
        q = query.lower()
        hits = []
        for entry in self.store.doc["knowledge"]:
            haystack = " ".join(
                str(entry.get(field, "")) for field in ("text", "kind", "thread", "name")
            ).lower()
            if q in haystack:
                hits.append(entry)
        return hits

    def status(self):
        return {
            "name": self.name,
            "domain": self.domain,
            "pending_observations": len(self.store.doc["observations"]),
            "knowledge_entries": len(self.store.doc["knowledge"]),
            "store_version": self.store.doc["version"],
            "learn_runs": self.store.doc["meta"].get("learn_runs", 0),
        }

"""Memory module — the durable log. Accepts everything, like a brain.

Handles: every event type ("*"). This is intentional: the memory module is
the catch-all durable record, mirroring Robert's standing rule that all
memories are P1. Domain modules (sentinel, story, ...) are selective; memory
keeps the whole tape.

learn() distills observations into daily-log style entries:
    - [kind|salience] text
"""

import time

from module_base import BaseModule


class MemoryModule(BaseModule):
    name = "memory"
    domain = "durable personal knowledge: facts, preferences, commitments, events"
    handles = ("*",)

    def distill(self, observations):
        entries = []
        for ob in observations:
            text = str(ob.get("text", "")).strip()
            if not text:
                continue
            kind = ob.get("kind", "fact")
            salience = ob.get("salience", "medium")
            entries.append(
                {
                    "kind": kind,
                    "salience": salience,
                    # Daily-log line format, matching the existing memory logs.
                    "text": "- [%s|%s] %s" % (kind, salience, text),
                    "event_type": ob.get("type", "*"),
                    "source": "observation",
                    "distiller": "rule-based",
                    "distilled_at": time.time(),
                }
            )
        return entries

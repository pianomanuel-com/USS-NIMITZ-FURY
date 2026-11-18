"""Story module — collects narrative fragments and links them into threads.

Handles: "story", "fragment", "narrative" event types.

learn() groups buffered fragments by their `thread` field and distills one
knowledge entry per thread: fragment count plus the opening line. Threading
is the module's whole "learning" — which fragments belong to which story.
A future LLM-backed distiller could do richer work here (summarizing a
thread, naming it, finding cross-thread links) through the same interface.
"""

import time

from module_base import BaseModule


class StoryModule(BaseModule):
    name = "story"
    domain = "narrative fragments linked into story threads"
    handles = ("story", "fragment", "narrative")

    def distill(self, observations):
        threads = {}
        for ob in observations:
            text = str(ob.get("text", "")).strip()
            if not text:
                continue
            thread = ob.get("thread", "untitled") or "untitled"
            threads.setdefault(thread, []).append(text)

        entries = []
        for thread, fragments in threads.items():
            opener = fragments[0]
            if len(opener) > 90:
                opener = opener[:87] + "..."
            entries.append(
                {
                    "kind": "story",
                    "thread": thread,
                    "fragment_count": len(fragments),
                    "text": "Story '%s': %d fragment(s). Opens: %s"
                    % (thread, len(fragments), opener),
                    "source": "observation",
                    "distiller": "rule-based",
                    "distilled_at": time.time(),
                }
            )
        return entries

    def threads(self):
        """List known story threads from distilled knowledge."""
        seen = {}
        for entry in self.store.doc["knowledge"]:
            if entry.get("kind") == "story":
                seen[entry.get("thread")] = entry.get("fragment_count", 0)
        return seen

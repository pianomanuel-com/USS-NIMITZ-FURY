"""Sentinel module — watches and alerts, in the three classes from Robert's
2026-09-30 directive (see ~/workspace/sentinel-design/DIRECTIVE-2026-09-30.md):

    OldSentinel    -- pre-existing watches already running
    SavedSentinel  -- watches the user explicitly kept
    NewSentinel    -- watches created from newly learned observations

Each sentinel carries *flags that vary* (a plain dict — cadence, channel,
quiet hours, ...). What the flags may vary ON, and what a sentinel sends to
whom on which trigger, are open design questions for the Oct 1 session; the
stub records the shape honestly without inventing the answers.

``check(state)`` evaluates one sentinel against a state dict and returns a
note when it fires, else None. ``evaluate(state)`` runs every registered
sentinel. Predicates (fires_when callables) are runtime-only and are NOT
persisted — only name/trigger/flags/class survive a restart.
"""

import time

from module_base import BaseModule


class Sentinel:
    kind = "base"

    def __init__(self, name, trigger, flags=None, fires_when=None, message=None):
        self.name = name
        self.trigger = trigger
        self.flags = dict(flags or {})
        self.fires_when = fires_when  # runtime-only predicate; not persisted
        self.message = message or ("%s fired: %s" % (name, trigger))

    def check(self, state):
        """Return a human-readable note if this sentinel fires, else None."""
        try:
            if self.fires_when and self.fires_when(state):
                return self.message
        except Exception:
            return None
        return None

    def to_dict(self):
        return {
            "class": self.kind,
            "name": self.name,
            "trigger": self.trigger,
            "flags": self.flags,
        }

    @classmethod
    def from_dict(cls, data):
        kind = data.get("class", "new")
        klass = {"old": OldSentinel, "saved": SavedSentinel, "new": NewSentinel}.get(
            kind, NewSentinel
        )
        return klass(
            name=data.get("name", "unnamed"),
            trigger=data.get("trigger", ""),
            flags=data.get("flags", {}),
        )


class OldSentinel(Sentinel):
    """A watch that already existed before this system (e.g. daily counts)."""

    kind = "old"


class SavedSentinel(Sentinel):
    """A watch the user explicitly asked to keep."""

    kind = "saved"


class NewSentinel(Sentinel):
    """A watch created from newly learned observations."""

    kind = "new"


class SentinelModule(BaseModule):
    name = "sentinel"
    domain = "watches and alerts: old (existing), saved (user-kept), new (learned)"
    handles = ("sentinel", "watch", "flag", "reminder")

    def __init__(self, data_dir="data", distiller=None):
        super().__init__(data_dir=data_dir, distiller=distiller)
        self._sentinels = []
        # Restore persisted sentinel definitions (predicates stay None).
        for definition in self.store.doc.get("sentinel_defs", []):
            try:
                self._sentinels.append(Sentinel.from_dict(definition))
            except Exception:
                continue

    def add_sentinel(self, sentinel):
        self._sentinels.append(sentinel)
        definitions = self.store.doc.setdefault("sentinel_defs", [])
        as_dict = sentinel.to_dict()
        if as_dict not in definitions:
            definitions.append(as_dict)
            self.store.save()

    def distill(self, observations):
        """'watch'/'sentinel' observations become NewSentinel definitions.
        'flag' observations become flag-update notes (flag semantics are an
        open question — recorded, not invented)."""
        entries = []
        for ob in observations:
            ob_type = ob.get("type", "")
            text = str(ob.get("text", "")).strip()
            if ob_type in ("watch", "sentinel") and text:
                sentinel = NewSentinel(
                    name=ob.get("name", "unnamed-watch"),
                    trigger=text,
                    flags=ob.get("flags", {}),
                )
                self.add_sentinel(sentinel)
                entries.append(
                    {
                        "kind": "sentinel-def",
                        "sentinel_class": "new",
                        "name": sentinel.name,
                        "text": "New sentinel '%s': %s (flags=%s)"
                        % (sentinel.name, sentinel.trigger, sentinel.flags),
                        "source": "observation",
                        "distiller": "rule-based",
                        "distilled_at": time.time(),
                    }
                )
            elif ob_type == "flag" and text:
                entries.append(
                    {
                        "kind": "flag-note",
                        "text": "Flag note (semantics open): %s (flags=%s)"
                        % (text, ob.get("flags", {})),
                        "source": "observation",
                        "distiller": "rule-based",
                        "distilled_at": time.time(),
                    }
                )
        return entries

    def evaluate(self, state):
        """Run all registered sentinels against a state dict.

        Returns a list of {"sentinel", "class", "note"} for those that fire.
        In production, `state` would be assembled from real sources; here it
        is whatever the caller passes (the demo uses synthetic state).
        """
        fired = []
        for sentinel in self._sentinels:
            note = sentinel.check(state)
            if note:
                fired.append(
                    {"sentinel": sentinel.name, "class": sentinel.kind, "note": note}
                )
        return fired

    def status(self):
        base = super().status()
        base["registered_sentinels"] = [
            {"name": s.name, "class": s.kind, "flags": s.flags} for s in self._sentinels
        ]
        return base

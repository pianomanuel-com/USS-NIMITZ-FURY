"""Versioned per-module JSON persistence. Standard library only.

Each learning module owns exactly one JSON document on disk:

    {
      "version": 1,            # bumps on every learn() run
      "observations": [...],   # raw, un-distilled input buffer
      "knowledge": [...],      # durable distilled entries
      "meta": {...}            # learn-run counters, timestamps
    }

"Learning" in this scaffold means: accumulate observations, then distill them
into versioned knowledge entries. No model weights are touched anywhere —
there is no training here, by design.
"""

import json
import os
import tempfile
import time


class VersionedStore:
    """A tiny append-and-distill document store for one module."""

    def __init__(self, path):
        self.path = path
        self.doc = {
            "version": 1,
            "observations": [],
            "knowledge": [],
            "meta": {"created": time.time(), "learn_runs": 0},
        }
        self._load()

    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, "r", encoding="utf-8") as fh:
                loaded = json.load(fh)
            # Merge over defaults so older files stay readable.
            self.doc.update(loaded)

    def save(self):
        """Atomic-ish write: temp file + rename, so a crash can't half-write."""
        directory = os.path.dirname(os.path.abspath(self.path))
        os.makedirs(directory, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=directory, suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                json.dump(self.doc, fh, indent=2, ensure_ascii=False)
            os.replace(tmp, self.path)
        except BaseException:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise

    # -- observations (raw input buffer) ----------------------------------
    def append_observation(self, event):
        self.doc["observations"].append(dict(event, _observed_at=time.time()))

    def clear_observations(self):
        self.doc["observations"] = []

    # -- knowledge (distilled, durable) ------------------------------------
    def add_knowledge(self, entries):
        if not entries:
            return
        self.doc["knowledge"].extend(entries)
        self.doc["version"] += 1
        self.doc["meta"]["learn_runs"] = self.doc["meta"].get("learn_runs", 0) + 1
        self.doc["meta"]["last_learn"] = time.time()

"""End-to-end demo of the modular learning LLM scaffold.

SYNTHETIC DATA ONLY. Every person, place, and event below is fictional and
invented for this demo. No real personal data, no PHI, no network calls.

HONEST LABEL: this demo exercises the modular *framework* — observe, learn
(distill), recall, status — across three modules composed through one
orchestrator. No model is trained or fine-tuned anywhere in this scaffold.

Run:  python3 demo.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from registry import Orchestrator
from memory_module import MemoryModule
from sentinel_module import SentinelModule, OldSentinel, SavedSentinel
from story_module import StoryModule

DATA_DIR = os.path.join(HERE, "demo_data")


def banner(text):
    print("\n" + "=" * 64)
    print(text)
    print("=" * 64)


def main():
    # Fresh, deterministic demo run.
    if os.path.isdir(DATA_DIR):
        shutil.rmtree(DATA_DIR)

    banner("MODULAR LEARNING LLM — SCAFFOLD DEMO (synthetic data, no training)")

    orchestrator = Orchestrator()
    orchestrator.register(MemoryModule(data_dir=DATA_DIR))

    sentinels = SentinelModule(data_dir=DATA_DIR)
    # Two pre-existing watches, per the directive's old/saved/new classes.
    sentinels.add_sentinel(
        OldSentinel(
            name="demo-harbor-count",
            trigger="DEMO: harbor vessel count changes",
            flags={"cadence": "daily", "silent_on_unchanged": True},
        )
    )
    sentinels.add_sentinel(
        SavedSentinel(
            name="demo-morning-nudge",
            trigger="DEMO: user-kept morning story reminder",
            flags={"time": "09:00", "channel": "chat"},
        )
    )
    orchestrator.register(sentinels)
    orchestrator.register(StoryModule(data_dir=DATA_DIR))

    # -- 1. INGEST: synthetic observations --------------------------------
    events = [
        {
            "type": "fact",
            "kind": "fact",
            "salience": "high",
            "text": "DEMO: Captain Ada was born in the fictional port of Greyharbor.",
        },
        {
            "type": "preference",
            "kind": "preference",
            "salience": "medium",
            "text": "DEMO: Captain Ada prefers tea over coffee on night watches.",
        },
        {
            "type": "watch",
            "name": "demo-tide-watch",
            "text": "DEMO: watch for tide changes at Greyharbor",
            "flags": {"cadence": "hourly"},
        },
        {
            "type": "fragment",
            "thread": "greyharbor-crossing",
            "text": "DEMO: The spinnaker was quiet at 3am and the harbor lights were few.",
        },
        {
            "type": "fragment",
            "thread": "greyharbor-crossing",
            "text": "DEMO: We rode the tide through the narrows and the harbor opened up before us.",
        },
    ]

    banner("1. INGEST — routing observations to modules")
    for event in events:
        delivered = orchestrator.ingest(event)
        preview = event.get("text", "")[:52]
        print("  -> %-52s accepted by: %s" % (preview, ", ".join(delivered)))

    # -- 2. LEARN: distill observations into durable knowledge ------------
    banner("2. LEARN — each module distills its buffer into knowledge")
    learned = orchestrator.learn_all()
    for name, entries in learned.items():
        print("\n[%s] learned %d entr%s:" % (name, len(entries), "y" if len(entries) == 1 else "ies"))
        for entry in entries:
            print("    - %s" % entry.get("text", ""))

    # -- 3. SENTINEL EVALUATION on synthetic state ------------------------
    banner("3. SENTINEL EVALUATION — against synthetic state")
    # Give the newly learned tide watch a runtime-only firing rule for demo.
    for s in sentinels._sentinels:
        if s.name == "demo-tide-watch":
            s.fires_when = lambda state: state.get("tide") == "rising"
            s.message = "DEMO: tide is rising at Greyharbor"
    state = {"tide": "rising", "vessel_count": 12}
    fired = sentinels.evaluate(state)
    if fired:
        for f in fired:
            print("  FIRED [%s/%s]: %s" % (f["sentinel"], f["class"], f["note"]))
    else:
        print("  no sentinels fired on this state")
    quiet = sentinels.evaluate({"tide": "falling", "vessel_count": 12})
    print("  on quiet state: %d fired" % len(quiet))

    # -- 4. RECALL across all modules -------------------------------------
    banner("4. RECALL — one query fanned out to every module")
    results = orchestrator.recall_all("greyharbor")
    for name, hits in results.items():
        print("\n[%s] %d hit(s):" % (name, len(hits)))
        for hit in hits:
            print("    - %s" % hit.get("text", ""))

    # -- 5. STATUS ---------------------------------------------------------
    banner("5. STATUS — health snapshot per module")
    for name, st in orchestrator.status_all().items():
        print("  %-9s knowledge=%-2d pending=%-2d version=%-2d learn_runs=%d" % (
            name,
            st["knowledge_entries"],
            st["pending_observations"],
            st["store_version"],
            st["learn_runs"],
        ))
    print("\nStory threads known:", orchestrator.registry.modules["story"].threads())

    banner("DEMO COMPLETE — framework exercised, nothing trained (by design)")


if __name__ == "__main__":
    main()

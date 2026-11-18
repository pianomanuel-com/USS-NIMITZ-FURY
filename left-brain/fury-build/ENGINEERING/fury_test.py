"""FURY-TEST: tests for the FURY build on USS-NIMITZ-FURY-MAIN, FURY-DEV.

Runs against a temporary FURY-CORE-DB so no existing data is touched.

Tests:
  1. FURY-CORE-DB creates all four tables.
  2. FURY-PING logs both directions; last ping status shows both.
  3. FURY-PING failure retries once, then logs MISSED, and keeps going.
  4. FURY-PIGEON sends, confirms delivery, and never loses a failed message.
  5. FURY-CROSSTALK rotates speakers, logs every message, and honors off.
  6. FURY-VOICE queues jobs in order, speaks oldest first, logs only when off.

Run: python3 ENGINEERING/fury_test.py
Exit 0 when every test passes.
"""

import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "BRIDGE"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "COMMUNICATIONS"))

import fury_core_db  # noqa: E402
import fury_ping  # noqa: E402
import fury_pigeon  # noqa: E402
import fury_crosstalk  # noqa: E402
import fury_voice  # noqa: E402

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print("%s %s %s" % ("PASS" if ok else "FAIL", name, detail))


def main():
    tmp = tempfile.mkdtemp(prefix="fury-test-")
    db_path = os.path.join(tmp, "fury-core-db.sqlite")
    db = fury_core_db.connect(db_path)

    # 1. FURY-CORE-DB: all four tables exist.
    tables = {r[0] for r in db.execute(
        "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
    check("FURY-CORE-DB tables",
          {"FURY_PING_LOG", "FURY_PIGEON_MESSAGES",
           "FURY_CROSSTALK_LOG", "FURY_VOICE_QUEUE"} <= tables)

    # 2. FURY-PING: both directions log; dashboard shows both.
    fury_ping.ping_both(db, transport=lambda d: (True, 12), retry_delay=0)
    rows = db.execute("SELECT direction, status FROM FURY_PING_LOG").fetchall()
    check("FURY-PING logs both directions",
          len(rows) == 2 and {r[0] for r in rows} ==
          {"SHIP_TO_SHORE", "SHORE_TO_SHIP"})
    status = fury_ping.dashboard_status(db)
    check("FURY-PING dashboard last status",
          status["SHIP_TO_SHORE"]["status"] == "OK" and
          status["SHORE_TO_SHIP"]["status"] == "OK")

    # 3. FURY-PING failure: retry once, then MISSED, watch continues.
    calls = {"n": 0}

    def failing_transport(direction):
        calls["n"] += 1
        return False, 0

    fury_ping.ping_once(db, "SHIP_TO_SHORE", failing_transport, retry_delay=0)
    missed = db.execute(
        "SELECT status FROM FURY_PING_LOG WHERE direction='SHIP_TO_SHORE'"
        " ORDER BY id DESC LIMIT 1").fetchone()
    check("FURY-PING retry then MISSED",
          missed["status"] == "MISSED" and calls["n"] == 2)
    ok_after = fury_ping.ping_both(db, transport=lambda d: (True, 5),
                                   retry_delay=0)
    check("FURY-PING keeps going after a miss", all(ok_after.values()))

    # 4. FURY-PIGEON: send + confirm; failed message kept as DELAYED.
    mid, delivered = fury_pigeon.send(
        db, sender="SHIP", receiver="SHORE", body="FURY-PIGEON test",
        transport=lambda m: True)
    msg = fury_core_db.get_pigeon_message(db, mid)
    check("FURY-PIGEON send and confirm",
          delivered and msg["status"] == "DELIVERED" and
          msg["delivery_confirmed"] == 1)
    mid2, delivered2 = fury_pigeon.send(
        db, sender="SHIP", receiver="SHORE", body="FURY-PIGEON delayed test",
        transport=lambda m: False)
    msg2 = fury_core_db.get_pigeon_message(db, mid2)
    check("FURY-PIGEON failed delivery kept as DELAYED",
          (not delivered2) and msg2["status"] == "DELAYED" and
          msg2["body"] == "FURY-PIGEON delayed test")
    confirmed = fury_pigeon.confirm(db, mid2)
    check("FURY-PIGEON shore confirm works",
          confirmed["status"] == "DELIVERED" and
          confirmed["delivery_confirmed"] == 1)

    # 5. FURY-CROSSTALK: rotation, logging, off switch.
    fury_crosstalk.set_crosstalk_enabled(True)
    first = fury_crosstalk.take_turn(db, channel="BRIDGE", message="All decks report.")
    second = fury_crosstalk.take_turn(db, channel="BRIDGE", message="Acknowledged.")
    speakers = [r[0] for r in db.execute(
        "SELECT speaker FROM FURY_CROSSTALK_LOG ORDER BY id DESC LIMIT 2").fetchall()]
    check("FURY-CROSSTALK rotates speakers", len(set(speakers)) == 2 and first and second)
    fury_crosstalk.set_crosstalk_enabled(False)
    off_result = fury_crosstalk.take_turn(db, channel="BRIDGE", message="Should not log.")
    count = db.execute("SELECT COUNT(*) FROM FURY_CROSSTALK_LOG").fetchone()[0]
    check("FURY-CROSSTALK off blocks speaking",
          off_result is None and count == 2)
    fury_crosstalk.set_crosstalk_enabled(True)

    # Crosstalk speaks through FURY-VOICE, so two voice jobs are queued.
    # Drain them before the FURY-VOICE order test so it starts clean.
    fury_voice.drain_queue(db, backend=lambda *a: None)

    # 6. FURY-VOICE: queue order, speak oldest first, log-only when off.
    fury_voice.set_settings(enabled=True)
    spoken_lines = []
    fury_voice.speak_announcement(db, "First announcement.")
    fury_voice.speak_crosstalk(db, "EVE", "Second line.")
    fury_voice.speak_pigeon_message(db, "Third message.")
    spoken, _logged = fury_voice.drain_queue(
        db, backend=lambda t, v, s, vol: spoken_lines.append(t))
    check("FURY-VOICE speaks queued jobs in order",
          spoken_lines == ["First announcement.", "Second line.",
                           "Third message."] and len(spoken) == 3)
    fury_voice.set_settings(enabled=False)
    fury_voice.speak_announcement(db, "Silent announcement.")
    _spoken, logged_only = fury_voice.drain_queue(db)
    check("FURY-VOICE off logs only, does not speak", len(logged_only) == 1)
    fury_voice.set_settings(enabled=True)

    failed = [r for r in RESULTS if not r[1]]
    print("FURY-TEST: %d passed, %d failed" % (len(RESULTS) - len(failed), len(failed)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

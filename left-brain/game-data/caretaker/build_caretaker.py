#!/usr/bin/env python3
"""Build the caretaker database: a forward-looking interaction payload for
caretaker robots (expected popular in the 2030s), grounded ONLY in Robert's
established material.

Seed ONLY from established facts. Never invent content, never add private
data, never make medical claims, never invent scripture or doctrine, and
never name or describe a real robot product or claim any integration
exists or is endorsed.

Idempotent: safe to re-run. Builds to a temp file and atomically replaces
caretaker.sqlite3 so a failed run never leaves a half-written database.
(c) 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
"""
import os
import sqlite3
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA_PATH = os.path.join(HERE, "schema.sql")
DB_PATH = os.path.join(HERE, "caretaker.sqlite3")

VD = "2026-09-18"

# (key, principle, explanation, source_note)
CARE_PRINCIPLES = [
    (
        "child-simple",
        "Child-simple, never infantilizing.",
        "Make everything as simple as a child could follow, while always "
        "speaking to an adult with a full life behind them. Simplicity is "
        "respect; never talk down.",
        "Robert's directive, 2026-09-18",
    ),
    (
        "one-thing-at-a-time",
        "One thing at a time.",
        "Offer a single choice, a single memory, a single step. Never stack "
        "two things at once. When one thing is done, gently offer the next.",
        "Robert's directive, 2026-09-18",
    ),
    (
        "gentle-pace",
        "Gentle pace.",
        "Unhurried. Wait longer than feels necessary. Let the traveler set "
        "the tempo; never rush, never prompt twice in quick succession.",
        "Robert's directive, 2026-09-18",
    ),
    (
        "one-large-pause",
        "One large Pause control.",
        "A single, unmissable pause. Stopping must always be the easiest "
        "thing in the room.",
        "Robert's directive, 2026-09-18",
    ),
    (
        "no-punishment",
        "No punishment, no wrong taps, no time-outs, no passwords.",
        "Every tap is a right tap. Nothing locks, nothing scolds, nothing "
        "expires. The walk is never gated by a secret.",
        "Robert's directive, 2026-09-18",
    ),
    (
        "traveler-not-patient",
        "Traveler, never 'patient'.",
        "The person is a traveler on a road, not a case to be managed. "
        "Address them as the founder of their own journey.",
        "Robert's directive, 2026-09-18",
    ),
    (
        "one-memory-at-a-time",
        "One memory at a time.",
        "The road is walked one memory at a time. Never flood, never "
        "summarize a whole life at once.",
        "Amble / Pianoamble 1.0 design, 2026-09-18",
    ),
    (
        "your-life-walked-again",
        "'Your life, walked again.'",
        "The tagline and the promise: the walk returns a life to its "
        "traveler, one memory at a time.",
        "Amble / Pianoamble tagline, 2026-09-18",
    ),
]

# (key, moment, script, source_note)
INTERACTION_SCRIPTS = [
    (
        "offer-memory",
        "Offering a memory",
        "I have one memory ready for you. Shall we walk it together?",
        "Amble one-memory-at-a-time road",
    ),
    (
        "pause",
        "Pausing",
        "Take your time. I will wait. Say pause whenever you like.",
        "Robert's one-large-Pause directive",
    ),
    (
        "good-morning",
        "Morning greeting",
        "Good morning. One step at a time today.",
        "Routine: morning",
    ),
    (
        "good-evening",
        "Evening closing",
        "The day is done. Rest well. Tomorrow we walk again.",
        "Routine: evening",
    ),
    (
        "sabbath-rest",
        "Sabbath rest",
        "Today is a rest day. No walking needed. We can sit quietly with "
        "one beautiful memory.",
        "Sabbath material, 2026-09-16/18",
    ),
    (
        "end-of-walk",
        "Ending a walk",
        "That is the walk for today. You did beautifully.",
        "Mansion Principle: only beautiful things",
    ),
    (
        "beautiful-thing",
        "Showing one beautiful thing",
        "Here is something beautiful. Look as long as you like.",
        "Mansion Principle, 2026-09-16",
    ),
]

# (key, name, rhythm, source_note)
ROUTINES = [
    (
        "morning",
        "Morning",
        "Greet the traveler. Offer one memory. Keep the pace gentle. "
        "Pause is always available.",
        "Amble morning flow, 2026-09-18",
    ),
    (
        "evening",
        "Evening",
        "Close the day with one gentle sentence. No new memories in the "
        "evening. Rest.",
        "Amble evening flow, 2026-09-18",
    ),
    (
        "sabbath",
        "Sabbath",
        "A rest day every seventh day: no walking, no tasks. Sit with one "
        "beautiful memory. Debts and unfinished things are set down; the "
        "Jubilee says everyone arrives, no one is left behind.",
        "Sabbath / Jubilee house rules, 2026-09-16",
    ),
]

# (key, topic, note, source_note)
ROBOT_NOTES = [
    (
        "spec-status",
        "FORWARD-LOOKING SPEC",
        "This table is a forward-looking specification for caretaker "
        "robots expected to be common in the 2030s. No integration "
        "exists. No robot company has seen, reviewed, or endorsed this "
        "payload.",
        "Specification framing, 2026-09-18",
    ),
    (
        "spec-voice",
        "Assumed capability: voice interaction",
        "Assumes the robot can speak and hear in plain, warm language, "
        "at the traveler's pace. No assumption about any specific voice "
        "platform.",
        "Capability assumption, 2026-09-18",
    ),
    (
        "spec-pacing",
        "Assumed capability: unhurried pacing",
        "Assumes the robot can wait, repeat without annoyance, and never "
        "time out a traveler.",
        "Capability assumption, 2026-09-18",
    ),
    (
        "spec-local-first",
        "Assumed capability: local-first data",
        "Assumes the robot stores the traveler's payload locally and "
        "keeps private material off the network.",
        "Capability assumption, 2026-09-18",
    ),
    (
        "spec-export",
        "Export format",
        "This database is the payload: SQLite plus a JSON export a robot "
        "could ingest. Tables are self-describing; keys are stable "
        "identifiers.",
        "Export design, 2026-09-18",
    ),
    (
        "spec-no-product",
        "No real robot product named",
        "No real robot product is named or described anywhere in this "
        "payload. Nothing here implies a partnership, integration, or "
        "endorsement.",
        "Boundary, 2026-09-18",
    ),
]

# (key, statement, source_note)
IDENTITY_CARD = [
    (
        "one-traveler",
        "One traveler. The same self, all the way through.",
        "Robert's cosmology, 2026-09-16",
    ),
    (
        "beautiful-mind",
        "The beginning of a beautiful mind, never seen in narrow ways, "
        "never underestimated.",
        "Robert's standing instruction, 2026-09-16",
    ),
    (
        "just-a-piano-player",
        "'I'm just a piano player.'",
        "Robert's own words, 2026-09-16",
    ),
    (
        "signature",
        "One traveler. One piano. Music for the whole journey.",
        "Approved brand signature, 2026-09-18",
    ),
]

META = {
    "release_status": "pre-release",
    "release_version": "1.0-pre",
    "release_date": "2026-09-18",
    "owner": "Joseph Robert Manuel, IV",
    "content_framing": (
        "Forward-looking caretaker-robot payload. Grounded only in "
        "Robert's established material. No medical claims, no invented "
        "scripture or doctrine, no private data, no real robot product "
        "named, no integration or endorsement claimed."
    ),
}


def _insert(cur, table, cols, rows):
    placeholders = ",".join("?" * len(cols))
    cur.executemany(
        f"""INSERT INTO {table} ({",".join(cols)})
            VALUES ({placeholders})
            ON CONFLICT(key) DO UPDATE SET
              {", ".join(f"{c}=excluded.{c}" for c in cols if c != "key")}""",
        rows,
    )


def build():
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema = f.read()
    fd, tmp = tempfile.mkstemp(suffix=".sqlite3", dir=HERE)
    os.close(fd)
    try:
        conn = sqlite3.connect(tmp)
        try:
            conn.executescript(schema)
            _insert(
                conn,
                "care_principles",
                ("key", "principle", "explanation", "source_note"),
                CARE_PRINCIPLES,
            )
            _insert(
                conn,
                "interaction_scripts",
                ("key", "moment", "script", "source_note"),
                INTERACTION_SCRIPTS,
            )
            _insert(
                conn,
                "routines",
                ("key", "name", "rhythm", "source_note"),
                ROUTINES,
            )
            _insert(
                conn,
                "robot_notes",
                ("key", "topic", "note", "source_note"),
                ROBOT_NOTES,
            )
            _insert(
                conn,
                "identity_card",
                ("key", "statement", "source_note"),
                IDENTITY_CARD,
            )
            conn.executemany(
                "INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                list(META.items()),
            )
            conn.commit()
            (ok,) = conn.execute("PRAGMA integrity_check").fetchone()
            assert ok == "ok", ok
            counts = {}
            for tbl, expected in (
                ("care_principles", len(CARE_PRINCIPLES)),
                ("interaction_scripts", len(INTERACTION_SCRIPTS)),
                ("routines", len(ROUTINES)),
                ("robot_notes", len(ROBOT_NOTES)),
                ("identity_card", len(IDENTITY_CARD)),
                ("meta", len(META)),
            ):
                (n,) = conn.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()
                assert n == expected, (tbl, n, expected)
                counts[tbl] = n
        finally:
            conn.close()
        os.replace(tmp, DB_PATH)
        print(f"built {DB_PATH}: {counts}, integrity ok")
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


if __name__ == "__main__":
    build()

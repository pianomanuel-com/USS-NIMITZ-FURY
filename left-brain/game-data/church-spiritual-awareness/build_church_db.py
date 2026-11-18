#!/usr/bin/env python3
"""Build the church-spiritual-awareness database:
~/workspace/game-data/church-spiritual-awareness/church-spiritual-awareness.sqlite3

Content database for church and spiritual-awareness themes in the
Monopoly cosmology project. Seeded ONLY from already-established
project material: the Level 4 "The Spirit" board, the Mansion
Principle, and "Your life, walked again."

Every entry is gentle, non-denominational, and framed as game/story
content -- not religious instruction. No invented scripture
quotations, no doctrinal claims, no medical or therapeutic claims.

Re-runnable: rebuilds the database from scratch each run (idempotent).
The .sqlite3 file is GENERATED -- never hand-edit it.
"""
import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "church-spiritual-awareness.sqlite3"
BUILDER_VERSION = "1.0"
FOOTER = "(C) 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale."

# name, description, board_ref
THEMES = [
    ("Grace",
     "In the game, every lap around the board begins at Grace, where the "
     "traveler collects 200. Unmerited, every time -- the journey starts "
     "with generosity, not effort.",
     "Level 4, square 1 (GO)"),
    ("Rest",
     "Sabbath is the board's free parking: a place to rest. The house rule "
     "says rest brings a clean slate -- when a traveler lands on Sabbath, "
     "all debts between players are forgiven.",
     "Level 4, square 21"),
    ("The Journey",
     "The five levels link into one journey through gates: Boardwalk to "
     "Deploy, the Cloud to Legacy, the Beyond to Grace. Nobody descends. "
     "The journey only goes up.",
     "Level 5 gates"),
    ("Messengers",
     "The four archangels are the board's railroads -- messengers who carry "
     "travelers across the board. Own all four, and no one travels alone.",
     "Level 4, squares 6/16/26/36"),
    ("The Wilderness",
     "The board's jail, reframed: just visiting, or in a season of waiting. "
     "A detour is just a longer way home.",
     "Level 4, square 11"),
    ("The Trial",
     "One card reads 'The Trial refines you.' On the board, the Trial sends "
     "the traveler to the Wilderness -- straight there, not passing Grace. "
     "Hard squares are part of the road.",
     "Level 4, square 31; Providence cards"),
    ("Arrival",
     "The last square is the Presence. There are no losers in the fifth "
     "dimension -- only arrivals. Arrival is the win.",
     "Level 4, square 40; Level 5 win condition"),
    ("Forgiveness",
     "The Jubilee: every debt, every player, a clean slate -- as often as "
     "rest happens. Every 7th year is a Sabbath year across the whole journey.",
     "Level 4 house rule; Level 5"),
    ("Worship",
     "The board's two utilities are Spirit and Truth -- the only two things "
     "worship requires, according to the square text. The board asks for "
     "nothing else.",
     "Level 4, squares 13/29"),
    ("Providence",
     "The Chance cards of Level 4: 'Your steps are ordered -- advance to "
     "Grace.' 'Manna from heaven -- collect 100.' The road provides.",
     "Level 4 Providence cards"),
    ("The Walk",
     "Your life, walked again -- one memory at a time, at a gentle pace. "
     "One thing at a time; no hurry; no wrong turns.",
     "Amble life-timeline app"),
]

# name, role, description, board_ref
FIGURES = [
    ("Michael", "Archangel; messenger",
     "One of the four messengers. Angels are messengers; they carry you "
     "across the board.",
     "Level 4, square 6"),
    ("Gabriel", "Archangel; messenger",
     "One of the four messengers. Angels are messengers; they carry you "
     "across the board.",
     "Level 4, square 16"),
    ("Raphael", "Archangel; messenger",
     "One of the four messengers. Angels are messengers; they carry you "
     "across the board.",
     "Level 4, square 26"),
    ("Uriel", "Archangel; messenger",
     "One of the four messengers. Angels are messengers; they carry you "
     "across the board.",
     "Level 4, square 36"),
]

# theme_name, title, text, board_ref
REFLECTIONS = [
    ("Grace", "Unmerited, every time",
     "In the game, nobody earns the 200 at Grace -- it is collected every "
     "lap, unmerited, every time. A square like that teaches the road's "
     "first lesson without a single sermon: begin with what is given, not "
     "with what is owed.",
     "Level 4, square 1 (GO)"),
    ("Rest", "Rest is repair",
     "Sabbath sits on the board like a deep breath -- free parking, a place "
     "to stop. And the house rule ties rest to mercy: whoever lands there "
     "forgives every debt at the table. In story terms, rest is never just "
     "pause; it is repair.",
     "Level 4, square 21"),
    ("The Journey", "Only upward",
     "Four boards, one traveler, same self all the way through -- and the "
     "gates only open upward. The design refuses the idea of going backward; "
     "whatever square you are on, the road still leads on.",
     "Level 5 gates"),
    ("Messengers", "No one travels alone",
     "The game could have kept railroads. Instead it gave the board four "
     "messengers, because someone on a long road should never travel alone. "
     "Company is not a luxury square -- it is infrastructure.",
     "Level 4, squares 6/16/26/36"),
    ("The Wilderness", "A season of waiting",
     "Every journey has a Wilderness square -- a season of waiting, a longer "
     "way home. The board is honest about it: the square exists, it is just "
     "visiting, and the road continues on the other side.",
     "Level 4, square 11"),
    ("The Trial", "Refined, not punished",
     "The Trial sends the traveler straight to the Wilderness, without "
     "passing Grace. The card that explains it reads, 'The Trial refines "
     "you.' The game does not pretend the hard squares are mistakes; it "
     "counts them as part of the walk.",
     "Level 4, square 31"),
    ("Arrival", "Only arrivals",
     "The final square is not a finish line with losers behind it -- it is "
     "the Presence, and arrival is the win for everyone who gets there. The "
     "game keeps no ranking of the late; it only keeps the road.",
     "Level 4, square 40"),
    ("Forgiveness", "As often as rest happens",
     "Jubilee happens as often as rest happens. All debts, every player, a "
     "clean slate -- and then the game goes on, lighter. Forgiveness here is "
     "not a doctrine; it is a mechanic, and it works every time it is used.",
     "Level 4 house rule"),
    ("Worship", "The two things you already carry",
     "Two utilities, two requirements: Spirit and Truth -- the only two "
     "things worship requires, says the square text. The board asks for "
     "nothing else: no property, no price, just the two things you already "
     "carry.",
     "Level 4, squares 13/29"),
    ("Providence", "The road provides",
     "'Your steps are ordered -- advance to Grace.' The Providence cards read "
     "like small kindnesses dealt from a deck: manna, a guardian, a carried "
     "traveler. The road, the game insists, is not random.",
     "Level 4 Providence cards"),
    ("The Walk", "One memory at a time",
     "Your life, walked again -- one memory at a time, at a gentle pace. No "
     "hurry, no wrong turns, one large Pause whenever it is needed. The road "
     "is built for the traveler as they are, not as the game wishes they were.",
     "Amble life-timeline app"),
]


def main() -> int:
    schema = (HERE / "schema.sql").read_text()
    tmp_path = HERE / "church-spiritual-awareness.sqlite3.tmp"
    if tmp_path.exists():
        tmp_path.unlink()
    con = sqlite3.connect(str(tmp_path))
    try:
        con.executescript(schema)
        theme_ids = {}
        for name, desc, ref in THEMES:
            cur = con.execute(
                "INSERT INTO themes (name, description, board_ref) VALUES (?,?,?)",
                (name, desc, ref),
            )
            theme_ids[name] = cur.lastrowid
        for name, role, desc, ref in FIGURES:
            con.execute(
                "INSERT INTO figures (name, role, description, board_ref)"
                " VALUES (?,?,?,?)",
                (name, role, desc, ref),
            )
        for theme_name, title, text, ref in REFLECTIONS:
            con.execute(
                "INSERT INTO reflections (theme_id, title, text, board_ref)"
                " VALUES (?,?,?,?)",
                (theme_ids[theme_name], title, text, ref),
            )
        built_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        con.executemany(
            "INSERT INTO meta (key, value) VALUES (?,?)",
            [("builder_version", BUILDER_VERSION),
             ("built_utc", built_utc),
             ("copyright", FOOTER),
             ("release_status", "pre-release"),
             ("release_version", "1.0-pre"),
             ("release_date", "2026-09-18"),
             ("content_framing",
              "Game and story content for the Monopoly cosmology project. "
              "Gentle, non-denominational, child-simple without being "
              "childish. Not religious instruction; no invented scripture "
              "or doctrinal claims; no medical or therapeutic claims."),
             ("description",
              "Content database for church and spiritual-awareness themes.")],
        )
        con.commit()
        health = con.execute("PRAGMA integrity_check").fetchone()[0]
        if health != "ok":
            raise RuntimeError("integrity_check failed: %s" % health)
        for table in ("themes", "figures", "reflections"):
            n = con.execute("SELECT COUNT(*) FROM %s" % table).fetchone()[0]
            print("%-12s rows=%d" % (table, n))
    finally:
        con.close()
    os.replace(tmp_path, OUT)
    print("church db written: %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Build the Treasury database: ~/workspace/game-data/treasury/treasury.sqlite3

The Monopoly bank as a database, for the five-level cosmology:
  Level 1 Earth · Level 2 The Cloud · Level 3 Post Mortality
  Level 4 The Spirit · Level 5 The Fifth Dimension

Design laws seeded from Robert's established project material only:
the Mansion Principle, "only beautiful things", Sabbath/Jubilee debt
forgiveness, the same-self traveler, and the standing footer.

The bank never runs dry in this cosmology -- abundance, not scarcity --
so the Treasury opens with generous holdings.

Re-runnable: rebuilds the database from scratch each run (idempotent).
The .sqlite3 file is GENERATED -- never hand-edit it.
"""
import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "treasury.sqlite3"
BUILDER_VERSION = "1.0"
TODAY = "2026-09-18"
FOOTER = "(C) 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale."

# kind, name, statement, source_ref
DESIGN_LAWS = [
    ("law", "The Mansion Principle",
     "One true, beautiful thing outweighs any number of accumulated things. "
     "A mansion is greater than a thousand hotels.",
     "Robert's question, answered yes -- Sep 16, 2026"),
    ("law", "Only beautiful things",
     "Populate the board with only beautiful things -- even Baltic. "
     "On Level 2, Sunrise and Sunset: the most beautiful things are free.",
     "Mansion Principle design law"),
    ("law", "Sabbath and Jubilee debt forgiveness",
     "When any player lands on Sabbath, all debts between players are "
     "forgiven -- every debt, every player, a clean slate. Every 7th year "
     "is a Sabbath year across the whole journey.",
     "Level 4 house rule; Level 5 Sabbath years"),
    ("law", "The same-self traveler",
     "One traveler, same self, all the way through -- splendid in spirit "
     "at the end. Nobody descends; the journey only goes up.",
     "Monopoly cosmology; Level 5 gates"),
    ("law", "The bank never runs dry",
     "Abundance, not scarcity. The Treasury always has funds for the journey.",
     "Treasury design"),
    ("footer", "Standing footer", FOOTER, "Standing project rule"),
]

# name, kind, level_scope, balance_start, notes
ACCOUNTS = [
    ("The Treasury", "bank", "all", 100_000_000,
     "The bank itself. Abundance, not scarcity -- it never runs dry."),
    ("The Traveler", "player", "all", 1500,
     "The founding traveler. Same self, all the way through."),
    ("Sabbath Reserve", "reserve", "all", 0,
     "Jubilee accounting: forgiven debts are recorded here as a clean slate."),
    ("The Mansion Fund", "reserve", "all", 0,
     "Where beautiful things accumulate -- the Mansion Principle in ledger form."),
]

# entry_type, from_name, to_name, amount, level, turn_ref, source, description
LEDGER_SEED = [
    ("opening_balance", "The Treasury", "The Traveler", 1500, None, None, "game",
     "Starting funds for the founding traveler."),
    ("grace_collect", "The Treasury", "The Traveler", 200, 4, None, "example",
     "Example: passing Grace (GO) -- collect 200. Unmerited, every time."),
    ("seed_money", "The Traveler", "The Treasury", 200, 2, None, "example",
     "Example: Seed Money -- paying in to grow (Level 2 income tax, reframed)."),
    ("harvest", "The Traveler", "The Treasury", 100, 2, None, "example",
     "Example: The Harvest -- giving from abundance (Level 2 luxury tax, reframed)."),
    ("detour_fine", "The Traveler", "The Treasury", 50, 2, None, "example",
     "Example: a Detour fine -- a detour is just a longer way home."),
]


def main() -> int:
    schema = (HERE / "schema.sql").read_text()
    tmp_path = HERE / "treasury.sqlite3.tmp"
    if tmp_path.exists():
        tmp_path.unlink()
    con = sqlite3.connect(str(tmp_path))
    try:
        con.executescript(schema)
        for kind, name, statement, source_ref in DESIGN_LAWS:
            con.execute(
                "INSERT INTO design_laws (kind, name, statement, source_ref)"
                " VALUES (?,?,?,?)",
                (kind, name, statement, source_ref),
            )
        acct_ids = {}
        for name, kind, scope, start, notes in ACCOUNTS:
            cur = con.execute(
                "INSERT INTO accounts (name, kind, level_scope, balance_start, notes)"
                " VALUES (?,?,?,?,?)",
                (name, kind, scope, start, notes),
            )
            acct_ids[name] = cur.lastrowid
        for (etype, frm, to, amount, level, turn, source, desc) in LEDGER_SEED:
            con.execute(
                "INSERT INTO ledger (entry_type, from_account_id, to_account_id,"
                " amount, level, turn_ref, source, description, occurred_at)"
                " VALUES (?,?,?,?,?,?,?,?,?)",
                (etype, acct_ids[frm], acct_ids[to], amount, level, turn,
                 source, desc, TODAY),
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
             ("description",
              "The Monopoly bank as a database -- Treasury as the bank.")],
        )
        con.commit()
        health = con.execute("PRAGMA integrity_check").fetchone()[0]
        if health != "ok":
            raise RuntimeError("integrity_check failed: %s" % health)
        for name, kind, bal in con.execute(
                "SELECT name, kind, balance FROM v_account_balances ORDER BY account_id"):
            print("%-16s %-8s balance=%d" % (name, kind, bal))
    finally:
        con.close()
    os.replace(tmp_path, OUT)
    print("treasury written: %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

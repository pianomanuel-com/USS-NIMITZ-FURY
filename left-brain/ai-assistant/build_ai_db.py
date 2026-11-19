#!/usr/bin/env python3
"""Build the AI help-chat database: ~/workspace/ai-assistant/ai.sqlite3

Tables:
  help_topics(id, topic, question_pattern, answer, audience, updated_at)
  chat_logs(id, session_id, asked_at, question, answer_given, helpful_flag)
  cards(id, name, text, effect, priority)   # the AI level card lives here

Re-runnable: rebuilds the database from scratch.
Functional help copy only -- no personal claims about any individual.
"""
import sqlite3
from datetime import date
from pathlib import Path

OUT = Path(__file__).resolve().parent / "ai.sqlite3"
TODAY = date(2026, 9, 18).isoformat()

SCHEMA = """
CREATE TABLE help_topics(
    id INTEGER PRIMARY KEY,
    topic TEXT NOT NULL,
    question_pattern TEXT NOT NULL,
    answer TEXT NOT NULL,
    audience TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE TABLE chat_logs(
    id INTEGER PRIMARY KEY,
    session_id TEXT NOT NULL,
    asked_at TEXT NOT NULL,
    question TEXT NOT NULL,
    answer_given TEXT NOT NULL,
    helpful_flag INTEGER
);
CREATE TABLE cards(
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    text TEXT NOT NULL,
    effect TEXT NOT NULL,
    priority INTEGER NOT NULL
);
"""

# (topic, question_pattern, answer, audience)
HELP_TOPICS = [
    # --- Tree Dimension World (visitor audience) ---
    ("Getting around",
     "walk|move|look around|controls|navigate|first person",
     "You explore in first person, at eye level. Use W A S D or the arrow keys "
     "to walk, and drag (or move the mouse) to look around. You only see what is "
     "in your line of sight -- like walking the world yourself, not looking down "
     "at it from above.",
     "visitor"),
    ("Finding a card",
     "search|find|where is|jump|locate",
     "Use the search box to look for a Work Streams card by name or text. Pick a "
     "result and the view moves you straight to that card in the world.",
     "visitor"),
    ("Houses and hotels",
     "house|hotel|green|red|build|upgrade",
     "Houses are green and hotels are red, just like the classic game. Build "
     "houses on a color set, then upgrade to a hotel -- the hotel is the ending "
     "every traveler builds toward.",
     "visitor"),
    ("The five levels",
     "level|earth|synchronicit|spirit|time|dimension",
     "The world is built in five levels. Level 1 is Earth -- the classic Monopoly "
     "origin board, unchanged. Level 2 is Synchronicities, connecting squares, "
     "cards, and work streams. Levels 3 and above go deeper and more specific, "
     "each one mirroring the levels above it.",
     "visitor"),
    ("Work Streams cards",
     "work stream|deck|draw|WS-",
     "Sixteen Work Streams cards sit on Level 1 Earth. Each names a real work "
     "stream -- SQA sweeps, deploy day, nightly backup, the hotel grand opening -- "
     "and drawing one applies its effect to your game.",
     "visitor"),
    ("Menus",
     "menu|button|priority|angle",
     "Menus run at an angle, low to high, ordered by priority. The sharpest, "
     "highest-priority actions sit at the top.",
     "visitor"),
    ("The Lantern (help)",
     "help|lantern|guide|stuck|question|lost",
     "This is the Lantern -- the world's help guide. Ask about controls, cards, "
     "levels, or anything you see, and you will get a plain answer. No traveler "
     "walks alone.",
     "visitor"),
    # --- Private console (owner audience) ---
    ("File intake",
     "upload|intake|import file|add file",
     "File intake is the first screen: choose files to bring into the console. "
     "Every upload is hashed and stored in your own storage with two mirrored copies.",
     "owner"),
    ("Review and quarantine",
     "review|quarantine|scan|virus|malware|suspicious",
     "The review screen shows each upload with evidence-based checks. Suspicious "
     "files go to quarantine for your decision. Note: the console does not include "
     "a real antivirus engine -- treat quarantine as a holding area, not a clean "
     "bill of health.",
     "owner"),
    ("Verified ZIP bundles",
     "zip|bundle|archive|package|bundle build",
     "The bundle screen builds verified ZIP packages after operations like a "
     "database upload. Each bundle gets an integrity scan, and a success tag is "
     "shown only after the scan passes.",
     "owner"),
    ("Sign-in options",
     "login|sign in|microsoft|google|github|oauth|identity",
     "The identity screen offers Microsoft, Google, and GitHub pathways. These are "
     "interface pathways, not live connections -- signing in requires provider "
     "configuration first.",
     "owner"),
    ("Backups",
     "backup|double-blind|restore|mirror",
     "Backups use double-blind separation: two mirrored copies are kept so that no "
     "single copy alone reveals the whole set. Recovery pulls from the mirrors "
     "after integrity checks.",
     "owner"),
    # --- Music library (owner audience) ---
    ("Adding sheet music",
     "sheet music|score|inbox|add music|dorico|musicxml|midi",
     "Drop your score files into the music-library inbox folder -- MusicXML, MIDI, "
     "PDF, and other standard score formats. Nothing is ingested until you run "
     "the import.",
     "owner"),
    ("Running the import",
     "import|run import|ingest",
     "Run the import script once to ingest everything in the inbox. It records "
     "title, format, size, and file path, skips files already imported, and logs "
     "every run.",
     "owner"),
    ("Getting music into Newzik",
     "newzik|ipad|setlist|airdrop",
     "Newzik steps are manual: prepare files in the inbox, upload through the "
     "Newzik web library for batches (or import on iPad / AirDrop from Dorico), "
     "organize into setlists, then mark each score's Newzik status in the database.",
     "owner"),
    ("Sheet-music OCR",
     "ocr|omr|scan notes|recognize|optical",
     "True optical music recognition is not built in. Scanned scores are marked as "
     "pending real music-recognition -- the pipeline documents where a recognition "
     "engine plugs in, and never fabricates note data.",
     "owner"),
]

# The AI level card -- first-class 3-D-world card, cosmology voice.
AI_CARD = {
    "id": "AI-01",
    "name": "The Lantern",
    "text": (
        "On the road, the traveler finds a lantern that never goes out. "
        "Ask it anything about the journey -- the controls, the cards, the levels -- "
        "and it answers in plain words, right where you stand. "
        "The road is still yours to walk; the light only makes the path clearer. "
        "The same self, all the way through."
    ),
    "effect": "Opens the live help chat on the start page.",
    "priority": 1,
}


def main() -> None:
    if OUT.exists():
        OUT.unlink()
    con = sqlite3.connect(OUT)
    con.executescript(SCHEMA)
    con.executemany(
        "INSERT INTO help_topics(topic, question_pattern, answer, audience, updated_at)"
        " VALUES(?, ?, ?, ?, ?)",
        [(t, p, a, aud, TODAY) for (t, p, a, aud) in HELP_TOPICS],
    )
    con.execute(
        "INSERT INTO cards(id, name, text, effect, priority) VALUES(?, ?, ?, ?, ?)",
        (AI_CARD["id"], AI_CARD["name"], AI_CARD["text"],
         AI_CARD["effect"], AI_CARD["priority"]),
    )
    con.commit()

    n_topics = con.execute("SELECT COUNT(*) FROM help_topics").fetchone()[0]
    n_cards = con.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
    integ = con.execute("PRAGMA integrity_check").fetchone()[0]
    con.close()
    print(f"built: {OUT}")
    print(f"help_topics: {n_topics} rows | cards: {n_cards} rows | chat_logs: 0 rows")
    print(f"integrity_check: {integ}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build the patient-guidance database for Robert (the patient, subject of the beta).

HARD BOUNDARIES (from the Captain's order and the ui-brief):
- Companionship, structure, dignity ONLY.
- No diagnoses, no treatment advice, no medical-outcome promises — in schema or content.
- Synthetic seed content only where his own words don't cover it.
- Nothing here is medical guidance; it is a companion rhythm.
"""
import sqlite3, os, json, datetime

BASE = os.path.expanduser("~/workspace/game-data/patient-guidance")
os.makedirs(BASE, exist_ok=True)
DB = os.path.join(BASE, "patient_guidance.sqlite3")
if os.path.exists(DB):
    os.remove(DB)

con = sqlite3.connect(DB)
cur = con.cursor()

cur.execute("""CREATE TABLE daily_steps (
    id INTEGER PRIMARY KEY,
    date TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    detail TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
)""")
cur.execute("""CREATE TABLE routines (
    id INTEGER PRIMARY KEY,
    slot TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    detail TEXT NOT NULL,
    sort_order INTEGER NOT NULL
)""")
cur.execute("""CREATE TABLE wins_log (
    id INTEGER PRIMARY KEY,
    date TEXT NOT NULL,
    win TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT 'seed',
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
)""")
cur.execute("""CREATE TABLE guidance_notes (
    id INTEGER PRIMARY KEY,
    note_key TEXT NOT NULL UNIQUE,
    note TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
)""")

# --- 7-day starter rhythm, from HIS words first, gentle synthetic filler second ---
# Dates: 2026-09-30 .. 2026-10-06
steps = [
    ("2026-09-30", "Welcome aboard.",
     "One calm check-in to open the walk. How are you feeling today? Good, okay, or rough — one tap. That's the whole step."),
    ("2026-10-01", "One memory.",
     "Take one memory from today and keep it safe — a sound, a face, a small good thing. One memory at a time. That is how we rise."),
    ("2026-10-02", "Drink some water.",
     "A small kindness for the body that carries you. One glass. Slow. Nothing more is asked of you today."),
    ("2026-10-03", "Open a window.",
     "Let some air in, or step outside for one minute. Notice one thing — a bird, a cloud, the light. One thing is enough."),
    ("2026-10-04", "Reach one person you love.",
     "A call, a text, a wave across the room. Companionship is the whole point of this ship. (Your own numbers only — nothing here is ever invented.)"),
    ("2026-10-05", "Play one song.",
     "You are a piano player. Sit down for one song, or play one recording you love. Music is where this whole voyage began."),
    ("2026-10-06", "Rest, and look back.",
     "Evening landing. Look at the small wins you logged this week — each one kept, each one yours. Rise again, one memory at a time."),
]
cur.executemany("INSERT INTO daily_steps (date, title, detail) VALUES (?,?,?)", steps)

routines = [
    ("morning_launch", "Morning launch",
     "One step for today. Just one. Read it here, or tap and Eve will read it aloud for you. You set the pace.", 1),
    ("midday", "Midday check-in",
     "How are you feeling? Good, okay, or rough — one tap. No wrong answer. The ship adjusts to you, not the other way around.", 2),
    ("evening_landing", "Evening landing",
     "One small win, logged. Tell Eve one good thing from today — however small — and it gets kept safe. One memory at a time. That is how we rise.", 3),
]
cur.executemany("INSERT INTO routines (slot, title, detail, sort_order) VALUES (?,?,?,?)", routines)

# One seeded example win, clearly marked as seed — shows the shape of a win.
cur.execute("INSERT INTO wins_log (date, win, source) VALUES (?,?,?)",
            ("2026-09-29", "Seeded example: watched the patient walkthrough all the way through — the first win on the ship.", "seed"))

notes = [
    ("mission", "My mission is to help others."),
    ("like_me", "Helping people that are suffering at 55 like me."),
    ("walk", "A UI that walks with you as a patient."),
    ("pace", "One step at a time, at your pace."),
    ("plain_words", "One thing per screen. Plain words. No walls of buttons."),
    ("safety", "Safety is always within one reach. You are never alone on this ship."),
    ("rise", "Rise again, one memory at a time."),
    ("at_scale", "Companionship. Structure. Dignity. Patients and families, everywhere — rising together."),
]
cur.executemany("INSERT INTO guidance_notes (note_key, note) VALUES (?,?)", notes)

con.commit()

# --- verify ---
assert cur.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
counts = {t: cur.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
          for t in ("daily_steps", "routines", "wins_log", "guidance_notes")}
con.close()
os.chmod(DB, 0o600)

# --- inline text view ---
lines = []
lines.append("PATIENT GUIDANCE — inline view (generated from patient_guidance.sqlite3)")
lines.append("Private. Synthetic seed content; Robert's own words lead. No medical content.")
lines.append("")
con = sqlite3.connect(DB)
lines.append("== DAILY STEPS (7-day starter rhythm) ==")
for d, t, det, s in con.execute("SELECT date, title, detail, status FROM daily_steps ORDER BY date"):
    lines.append(f"[{d}] [{s}] {t}")
    lines.append(f"    {det}")
lines.append("")
lines.append("== ROUTINES ==")
for slot, t, det in con.execute("SELECT slot, title, detail FROM routines ORDER BY sort_order"):
    lines.append(f"[{slot}] {t}")
    lines.append(f"    {det}")
lines.append("")
lines.append("== WINS LOG ==")
for d, w, src in con.execute("SELECT date, win, source FROM wins_log ORDER BY date"):
    lines.append(f"[{d}] ({src}) {w}")
lines.append("")
lines.append("== GUIDANCE NOTES (his words) ==")
for k, n in con.execute("SELECT note_key, note FROM guidance_notes ORDER BY id"):
    lines.append(f"[{k}] {n}")
con.close()
inline = "\n".join(lines) + "\n"
with open(os.path.join(BASE, "patient-guidance-inline.txt"), "w") as f:
    f.write(inline)

# --- embedded JSON for the companion page ---
con = sqlite3.connect(DB)
payload = {
    "daily_steps": [dict(zip(("date","title","detail","status"), r))
                    for r in con.execute("SELECT date, title, detail, status FROM daily_steps ORDER BY date")],
    "routines": [dict(zip(("slot","title","detail"), r))
                 for r in con.execute("SELECT slot, title, detail FROM routines ORDER BY sort_order")],
    "wins": [dict(zip(("date","win","source"), r))
             for r in con.execute("SELECT date, win, source FROM wins_log ORDER BY date DESC LIMIT 30")],
    "notes": {k: n for k, n in con.execute("SELECT note_key, note FROM guidance_notes")},
}
con.close()
with open(os.path.join(BASE, "patient-guidance-data.json"), "w") as f:
    json.dump(payload, f, indent=2)

print("counts:", counts)
print("DB:", DB)
print("inline chars:", len(inline))

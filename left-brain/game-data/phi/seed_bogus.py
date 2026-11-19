#!/usr/bin/env python3
"""seed_bogus.py — build the BOGUS working dataset (Robert's order, 2026-09-18).

Fills patients/encounters/consents with normal, realistic-looking data to use
as the working dataset until real data arrives. EVERY row carries
data_class='BOGUS' (CHECK-enforced alongside SYNTHETIC/REAL), so bogus rows
can never be mistaken for real patient data.

Swap path: `python3 purge_bogus.py` removes every BOGUS row in one command,
leaving the schema untouched and ready for real intake.
"""
import os, sqlite3, random, datetime

BASE = os.path.expanduser("~/workspace/game-data/phi")
DB = os.path.join(BASE, "phi.sqlite3")

random.seed(20260918)  # deterministic: same bogus dataset every run

FIRST = ["Maria", "James", "Linda", "Robert", "Susan", "Michael", "Karen",
         "David", "Nancy", "Daniel", "Lisa", "Mark", "Betty", "Paul", "Helen",
         "George", "Dorothy", "Kenneth", "Ruth", "Steven", "Donna", "Brian",
         "Carol", "Edward", "Michelle"]
LAST = ["Alvarez", "Carter", "Nguyen", "Patel", "Kim", "O'Brien", "Garcia",
        "Muller", "Rossi", "Kowalski", "Haddad", "Novak", "Silva", "Weber",
        "Costa", "Larsen", "Dubois", "Fischer", "Yamamoto", "Okafor",
        "Petrov", "Lindqvist", "Marsh", "Ellis", "Quinn"]

ENCOUNTER_TYPES = ["check-in", "portal-visit", "lab-review", "follow-up",
                   "annual-physical", "care-coordination"]
NOTE_TEMPLATES = [
    "BOGUS: {etype} completed. Vitals stable, no acute concerns noted.",
    "BOGUS: {etype}. Patient reports feeling well; continue current plan.",
    "BOGUS: {etype} via portal. Message exchanged, questions answered.",
    "BOGUS: {etype}. Labs reviewed with patient; follow-up scheduled.",
]

N_PATIENTS = 25

def migrate_schema(con):
    """v1.0 -> v1.1: allow data_class='BOGUS'. Preserve all existing rows."""
    cur = con.cursor()
    tables = ["patients", "encounters", "consents", "focus_group_roster"]
    saved = {}
    for t in tables:
        cols = [c[1] for c in cur.execute(f"PRAGMA table_info({t})")]
        saved[t] = (cols, cur.execute(f"SELECT * FROM {t}").fetchall())
        cur.execute(f"DROP TABLE {t}")
    schema = open(os.path.join(BASE, "schema.sql")).read()
    con.executescript(schema)  # recreates tables with v1.1 CHECK
    for t, (cols, rows) in saved.items():
        if rows:
            ph = ",".join("?" * len(cols))
            cur.executemany(
                f"INSERT INTO {t}({','.join(cols)}) VALUES ({ph})", rows)
    cur.execute("INSERT OR REPLACE INTO meta(key,value) VALUES ('schema_version','1.1')")
    cur.execute("INSERT OR REPLACE INTO meta(key,value) VALUES "
                "('policy.bogus_dataset','BOGUS working dataset per Robert 2026-09-18; "
                "swap with purge_bogus.py before real intake')")

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def main():
    con = sqlite3.connect(DB)
    migrate_schema(con)
    cur = con.cursor()

    # Idempotent: clear prior BOGUS rows before reseeding.
    for t in ("encounters", "consents", "patients"):
        cur.execute(f"DELETE FROM {t} WHERE data_class='BOGUS'")

    names = random.sample(
        [f"{f} {l}" for f in FIRST for l in LAST], N_PATIENTS)

    for i, name in enumerate(names, 1):
        token = f"B-{i:04d}"
        dob_year = random.randint(1938, 1998)
        age = 2026 - dob_year
        band = "90+" if age >= 90 else f"{(age//10)*10}-{(age//10)*10+9}"
        cur.execute(
            "INSERT INTO patients(patient_ref, data_class, dob_band, contact_mask,"
            " notes_mask, created_at) VALUES (?,?,?, 'STRIPPED-BOGUS', ?, ?)",
            (f"{token} [{name}]", "BOGUS", band,
             f"BOGUS record for {name}; all identifiers fictitious.",
             now()))
        pid = cur.lastrowid

        n_enc = random.randint(2, 3)
        for j in range(n_enc):
            etype = random.choice(ENCOUNTER_TYPES)
            d = (datetime.date(2024, 1, 5) +
                 datetime.timedelta(days=random.randint(0, 620))).isoformat()
            cur.execute(
                "INSERT INTO encounters(patient_id, encounter_type, date_shifted,"
                " summary_mask, data_class, recorded_at) VALUES (?,?,?,?, 'BOGUS', ?)",
                (pid, etype, d,
                 random.choice(NOTE_TEMPLATES).format(etype=etype), now()))

        ctype = random.choice(["treatment", "research", "focus_group"])
        granted = random.choice([1, 1, 1, 0])
        cur.execute(
            "INSERT INTO consents(patient_id, consent_type, scope, granted,"
            " granted_at, data_class, recorded_at)"
            " VALUES (?,?, 'BOGUS working-dataset scope', ?, ?, 'BOGUS', ?)",
            (pid, ctype, granted,
             now() if granted else None, now()))

    con.execute(
        "INSERT INTO audit_log(at, actor, action, object_type, object_id, detail)"
        " VALUES (?,?,?,?,?,?)",
        (now(), "eve-ceo", "seed_bogus", "dataset", None,
         f"seeded BOGUS working dataset: {N_PATIENTS} patients"))
    con.commit()

    # Report + guardrail verification.
    print("=== BOGUS seed report ===")
    for t in ("patients", "encounters", "consents", "focus_group_roster"):
        rows = cur.execute(
            f"SELECT data_class, COUNT(*) FROM {t} GROUP BY data_class").fetchall()
        total = sum(n for _, n in rows)
        mix = ", ".join(f"{dc}={n}" for dc, n in rows) or "0 rows"
        print(f"{t}: total={total} [{mix}]")
    unstamped = cur.execute(
        "SELECT COUNT(*) FROM patients WHERE data_class NOT IN ('SYNTHETIC','BOGUS','REAL')").fetchone()[0]
    print("unstamped/unknown-class rows:", unstamped)
    assert unstamped == 0
    ok = con.execute("PRAGMA integrity_check").fetchone()[0]
    print("integrity:", ok)
    con.close()

if __name__ == "__main__":
    main()

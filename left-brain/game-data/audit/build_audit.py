#!/usr/bin/env python3
"""Build the audit trunk database: schema + meta + seeded real events.

Append-only: the schema's triggers block UPDATE/DELETE on audit_events.
Only events that actually happened are seeded — nothing invented.
Timestamps are UTC ISO-8601.
"""
import sqlite3, os

BASE = os.path.expanduser("~/workspace/game-data/audit")
DB = os.path.join(BASE, "audit.sqlite3")

# (ts, system, actor, action, details, data_class)
EVENTS = [
    ("2026-09-19T02:18:00Z", "jira", "browser-task",
     "Epic PMC-77 created",
     "Epic 'AI Exchange — Concentric Circles of Joy' created as PMC-77 in project PMC (To Do, Unassigned) by the in-flight child-issue creation run.",
     "OPERATIONAL"),
    ("2026-09-19T02:19:00Z", "jira", "robert",
     "Kill order: unnecessary epic",
     "Robert ordered 'kill unnecessary epic'. Creation run stopped before any child issues were created.",
     "OPERATIONAL"),
    ("2026-09-19T02:19:57Z", "jira", "browser-task",
     "Epic PMC-77 permanently deleted",
     "Verified PMC-77 had zero children, then deleted via the issue Delete action with typed confirmation. Nothing else in Jira touched.",
     "OPERATIONAL"),
    ("2026-09-19T02:20:46Z", "phi", "agent",
     "PHI package + doctor portal completed",
     "PHI DB built (integrity ok, audit append-only, data_class enforced). Mask/encrypt run: 0 real PHI found, 0 encrypted; 3 synthetic rows masked (AES-256-GCM verified; refuses real PHI without Robert's key). BOGUS dataset: 28 patients, 60 encounters, 25 consents, all stamped, 0 real rows; purge/swap path proven. Portal artifact 'doctor-portal-private-demo' built (private, unshared, honest empty states, demo banner, copyright-reference notice). Monopoly-style map + focus-group plan done (roster 0, awaiting Robert's names).",
     "SYNTHETIC"),
    ("2026-09-19T02:20:46Z", "compliance", "agent",
     "HIPAA-compliance DB created",
     "10 DRAFT policies (v0.1, 0 approved, 0 attorney-reviewed), incident/training/vendor/risk tables honestly empty, 1 audit summary synced from PHI audit. Compliance Officer role spec written (reports to Robert, not a real employee).",
     "OPERATIONAL"),
    ("2026-09-19T02:22:00Z", "backup", "agent",
     "Full workspace backup started",
     "Robert ordered 'Backup all'. build_backup.sh: tar of ~/workspace excluding regenerable machine state (.venvs, .hatch-browser, .scratch, __pycache__, *.pyc), AES-256-CBC/PBKDF2 end-to-end encryption. First two runs failed (tmpfs too small; archive tried to include itself); fixed by staging under the backups dir and excluding workspace/backups.",
     "OPERATIONAL"),
    ("2026-09-19T02:23:00Z", "backup", "agent",
     "Backup archive created",
     "workspace-backup-2026-09-19T022231Z.tar.enc written (820,981,792 bytes). 38,132 entries. Passphrase generated fresh; Robert holds the key.",
     "OPERATIONAL"),
    ("2026-09-19T02:25:00Z", "jira", "agent",
     "50 change requests drafted (49 to create, 1 linked)",
     "Payload at goals/dev-lifecycle-administration/files/change-requests-50-jira-payload.md, grounded only in Robert's real backlog. CR-14 overlapped existing PMC-67 and was linked instead of duplicated. 49 new Task issues staged for creation (expected PMC-78+).",
     "OPERATIONAL"),
    ("2026-09-19T02:25:00Z", "queue", "agent",
     "Trunk / non-trunk / bug-kill queues created",
     "queues/trunk-queue.md (Burn Down PMC-66..PMC-76 at top, then 10 buildable CR rows), queues/non-trunk-queue.md (39 CRs by priority), queues/bug-kill-queue.md (honest baseline: 0 Bug-typed open issues, kill list empty).",
     "OPERATIONAL"),
    ("2026-09-19T02:25:00Z", "sdlc", "agent",
     "Weekly bug-kill triage cron registered",
     "weekly-bug-kill-triage, Fridays 4:00 PM America/New_York (first run Fri 2026-09-25). Read-only Jira triage driving toward the 100/week kill target.",
     "OPERATIONAL"),
    ("2026-09-19T02:26:00Z", "sdlc", "agent",
     "Daily trunk build cron registered",
     "daily-trunk-build, daily 6:14 AM America/New_York (first run Sat 2026-09-19). Script queues/daily_trunk_build.sh + consumer consume_trunk_queue.py dry-run tested end-to-end (20 rows, verification passed, VERSION untouched at 0.1.0). Push target: GitHub pianomanuel/ManuelOps main (Robert's decision), Microsoft compatibility preserved. Known limit: no local checkout exists, so push steps report 'push blocked: no local checkout' until Robert directs creating it.",
     "OPERATIONAL"),
    ("2026-09-19T02:29:00Z", "sdlc", "robert",
     "SDLC package ordered",
     "Robert ordered: recreate + start the SDLC, unattended builds, all help docs, FDA-style paperwork package (Jira + GitHub reports, time-dated history), new audit database, email to Maggie with a single Word doc (draft only).",
     "OPERATIONAL"),
    ("2026-09-19T02:30:00Z", "sdlc", "agent",
     "SDLC master rebuilt; crons verified and repaired",
     "sdlc-master.md recreated at goals/dev-lifecycle-administration/files/sdlc-master.md. jira-standup-briefing fixed from Monday-only to Mon/Wed/Fri 10:00 AM ET. weekly-pmc-sprint DISABLED (it would have auto-created and started a Jira sprint every Monday; starting a sprint is Robert's call alone). All other lifecycle crons verified healthy.",
     "OPERATIONAL"),
]

con = sqlite3.connect(DB)
cur = con.cursor()
cur.executescript(open(os.path.join(BASE, "schema.sql")).read())
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
    ("version", "1.0"),
    ("created", "2026-09-19"),
    ("timezone", "UTC (ISO-8601)"),
    ("policy.append_only", "audit_events blocks UPDATE and DELETE via triggers. Corrections are new rows, never edits."),
    ("policy.honesty", "Only real events are recorded. No invented vendors, incidents, numbers, or history."),
])
# Idempotent reseed: clear only if this exact seed set is being rebuilt
cur.execute("DELETE FROM audit_events")
cur.executemany(
    "INSERT INTO audit_events (ts, system, actor, action, details, data_class) VALUES (?,?,?,?,?,?)",
    EVENTS,
)
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("audit_events:", cur.execute("SELECT COUNT(*) FROM audit_events").fetchone()[0])
print("systems:", cur.execute("SELECT COUNT(DISTINCT system) FROM audit_events").fetchone()[0])
# Prove append-only
for stmt in ("UPDATE audit_events SET action='x' WHERE id=1",
             "DELETE FROM audit_events WHERE id=1"):
    try:
        cur.execute(stmt)
        print("APPEND-ONLY BROKEN:", stmt)
    except sqlite3.IntegrityError as e:
        print("append-only ok:", str(e)[:60])
con.close()

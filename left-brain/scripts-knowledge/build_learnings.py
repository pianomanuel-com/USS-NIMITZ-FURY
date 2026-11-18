#!/usr/bin/env python3
"""Build learnings.sqlite3 — durable learnings extracted from Robert's prior
work: standing rules, decisions made, mistakes and their fixes, conventions.

One-memory-at-a-time rule: every statement below records something that
actually happened, with its real source and date. Nothing is invented.
Functions are importable so the test suite can exercise the real pipeline.
"""
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

COPYRIGHT = "© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale."

SCHEMA = """
CREATE TABLE learnings(
  id INTEGER PRIMARY KEY,
  category TEXT NOT NULL,      -- standing-rule | decision | mistake-fix | convention | fact
  statement TEXT NOT NULL,
  source TEXT,                 -- where this was learned (file/log), never invented
  learned_date TEXT,           -- YYYY-MM-DD or 'unknown'
  confidence TEXT              -- high | medium | low
);
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
"""

# (category, statement, source, learned_date, confidence)
LEARNINGS = [
    ("standing-rule",
     "Automated login checks are check-only: verify existing sessions, never submit login forms. If one login fails, stop that card immediately and move to the next — no retries, no lockout risk. Apple SSO is excluded (account locked since 2026-09-16).",
     "memory/2026-09-16.md (login-automation runbook)", "2026-09-16", "high"),
    ("standing-rule",
     "All encryption exports must be end-to-end encrypted before transit; Robert holds the keys.",
     "MEMORY.md", "2026-09-16", "high"),
    ("standing-rule",
     "Contacts-encryption key copies may live only on Google Drive, OneDrive, and iCloud — no other platforms. One copy per platform.",
     "memory/2026-09-16.md", "2026-09-16", "high"),
    ("standing-rule",
     "Security approval cards are tapped by Robert by design; requests to auto-approve them are declined. Outward sends (email etc.) should be fired while he is awake to approve.",
     "MEMORY.md / alignment synthesis", "2026-09-18", "high"),
    ("standing-rule",
     "Never create, modify, or delete events on the iCloud Family Calendar — Robert manages it manually; it is shared with Maggie. Eve's calendar is Google 'Google cal'.",
     "MEMORY.md", "2026-09-18", "high"),
    ("standing-rule",
     "Monopoly Level 2 is beta release 1.01 and is CLOSED, not shipped. Permanent rule: never sell it — ever. Repository stays private; PUBLIC_DNS=off.",
     "MEMORY.md / memory/2026-09-18.md", "2026-09-18", "high"),
    ("standing-rule",
     "Every public sentence about Robert must come from him; his public footprint is zero by design. Never conflate him with unrelated Manuel pianists or J. Robert Manuel III.",
     "MEMORY.md", "2026-09-16", "high"),
    ("standing-rule",
     "Default login everywhere is pianomanuel@gmail.com. Check Secure Vault before asking for credentials; never store, display, or repeat credential values.",
     "MEMORY.md", "2026-09-16", "high"),
    ("standing-rule",
     "iPhone is the authoritative contacts source; the iPad is ignored for contacts decisions.",
     "memory/2026-09-18.md", "2026-09-18", "high"),
    ("decision",
     "Robert is the Lead SQA Overseer across his development lifecycle (stated 2026-09-16). Eve acts as dev-lifecycle administrator 'within normal development parameters'.",
     "memory/2026-09-16.md", "2026-09-16", "high"),
    ("decision",
     "Mansion Principle (Robert's design law): one true, beautiful thing outweighs any number of accumulated things — 'even Baltic' must be beautiful. Level 2 browns became Sunrise and Sunset; taxes became Seed Money and the Harvest; Go-to-Jail became The Detour.",
     "MEMORY.md / memory/2026-09-16.md", "2026-09-16", "high"),
    ("decision",
     "Social follow effort: Robert first capped it at 200 people, then answered 'All', lifting the cap — 1,546 pending Instagram/Threads targets and 1,958 already-connected Facebook friends.",
     "memory/2026-09-18.md", "2026-09-18", "high"),
    ("decision",
     "AI sync runs three times daily (morning ~7:14, midday ~1:14, evening ~7:14 America/New_York). Each run emails Robert, so each costs one approval tap.",
     "memory/2026-09-18.md", "2026-09-18", "high"),
    ("decision",
     "TTS preference: adult NSFW synthesis allowed on request; nothing involving minors, ever. Public profiles and posts stay clean/professional: plain text, no emoji, no NSFW.",
     "MEMORY.md / memory/2026-09-18.md", "2026-09-18", "high"),
    ("decision",
     "Daily release-documentation book builds at 8:00 AM America/New_York and is emailed to pianomanuel@gmail.com (cron daily-release-book; edition 1 sent 2026-09-18 16:32 EDT).",
     "MEMORY.md", "2026-09-18", "high"),
    ("mistake-fix",
     "A Sep 17 iPad sync spike restored previously deleted duplicate contacts with NEW ids. Fix: the re-clean matched restored contacts by content fingerprint (normalized name + phones + emails), not by old ids, and deleted 255 restored duplicates; Aaron Wharton was restored from the preserved keeper snapshot.",
     "MEMORY.md / memory/2026-09-17.md", "2026-09-17", "high"),
    ("mistake-fix",
     "Gmail API filter deletion failed with 403 insufficient scopes despite the connector claiming users.filters.manage. Fix: deleted all 258 filters through the Gmail Settings UI in the live browser instead; verified zero remained.",
     "memory/2026-09-18.md", "2026-09-18", "high"),
    ("mistake-fix",
     "AI sync emails to pianomanuel@gmail.com were landing in Trash because of an existing self-mail-to-Trash filter. Fix: purged all Gmail filters, so the 3x-daily syncs now land in the Inbox.",
     "memory/2026-09-18.md", "2026-09-18", "high"),
    ("mistake-fix",
     "On detached runs, Gmail sends stall on pending_user_confirmation and get killed in security review. Lesson: fire approval-gated outward sends while Robert is awake; never assume a send completed.",
     "memory/2026-09-16.md", "2026-09-16", "high"),
    ("mistake-fix",
     "device.invoke contacts.search ignores the offset parameter, making paginated live pulls impossible. Fix: bulk-pull the device-data daemon store instead (same source, verified identical first 200 records).",
     "TOOLS.md", "2026-09-18", "high"),
    ("mistake-fix",
     "A claim that auto_tag.py tagged memories automatically was corrected: it only applies hashtags when explicitly run with --apply; there is no insert trigger or scheduled invocation. Verify automation claims before stating them.",
     "memory/2026-09-18.md", "2026-09-18", "high"),
    ("mistake-fix",
     "A test contact named PLACEHOLDER was accidentally created during schema testing; it was immediately deleted with deletion confirmed. Clean up test artifacts the moment they are found.",
     "memory/2026-09-18.md", "2026-09-18", "medium"),
    ("convention",
     "Every database ships with a repeatable builder script plus README; builds are idempotent and verified with PRAGMA integrity_check before being treated as done.",
     "control-plane/README.md, social-two-way/DATABASE.md", "2026-09-18", "high"),
    ("convention",
     "Builder scripts open source databases read-only and rebuild outputs from scratch; nothing is written back to source directories (e.g. Monopoly src/ JSONs untouched).",
     "monopoly databases README, control-plane builder", "2026-09-18", "high"),
    ("convention",
     "Destructive actions need Robert's explicit approval, are executed in small batches with device confirmations, and never touch protected groups (Aaron Wharton, Christopher Snyder pair, Lindsay Sembrat records, held ambiguous groups).",
     "MEMORY.md / memory/2026-09-15.md", "2026-09-15", "high"),
    ("convention",
     "Never modify a revision in place: the normalized VM package became a new rev-1.04-normalized directory, leaving rev-1.03 untouched.",
     "vm-environments / memory/2026-09-18.md", "2026-09-18", "medium"),
    ("convention",
     "Unsubscribe/delete sweeps never touch borderline, phishing/scam, or operational senders (Grok automation, Google security, FAA, health, individual recruiters). Trash is recoverable for 30 days.",
     "memory/2026-09-18.md", "2026-09-18", "high"),
    ("fact",
     "pianomanuel@gmail.com has zero Azure subscriptions in its only directory (verified 2026-09-16); the approved four-VM lab cannot be provisioned until Robert completes subscription signup with card verification.",
     "memory/2026-09-16.md", "2026-09-16", "high"),
    ("fact",
     "xAI/Grok API was declined (requires $5 prepaid credit); Grok stays app-only via the SuperGrok subscription — do not re-offer the API setup.",
     "MEMORY.md", "2026-09-17", "high"),
    ("fact",
     "Fresh contacts state after the 2026-09-18 Facebook import: 2,638 contacts / 676 emails / 198 phones, with round-trip-verified encrypted backups; some imported entries are pages/joke names needing a future cleanup pass.",
     "memory/2026-09-18.md", "2026-09-18", "high"),
]


def add_learning(cur, category, statement, source, learned_date, confidence):
    """Insert one learning. Raises ValueError on empty statement — never silently drops."""
    if not (statement or "").strip():
        raise ValueError("learning statement must not be empty")
    date = (learned_date or "").strip() or "unknown"
    cur.execute(
        "INSERT INTO learnings(category,statement,source,learned_date,confidence)"
        " VALUES(?,?,?,?,?)",
        (category, statement.strip(), source, date, confidence))


def build(db_path, learnings=None):
    """Write learnings DB. Returns number of rows inserted."""
    learnings = LEARNINGS if learnings is None else learnings
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.executescript("DROP TABLE IF EXISTS learnings; DROP TABLE IF EXISTS meta;" + SCHEMA)
    n = 0
    for cat, stmt, src, date, conf in learnings:
        add_learning(cur, cat, stmt, src, date, conf)
        n += 1
    cur.execute("INSERT INTO meta(key,value) VALUES('copyright',?)", (COPYRIGHT,))
    cur.execute("INSERT INTO meta(key,value) VALUES('built_at',?)",
                (datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),))
    con.commit()
    con.close()
    return n


def main():
    out = Path.home() / "workspace" / "scripts-knowledge" / "learnings.sqlite3"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    n = build(str(out))
    print(f"learnings.sqlite3: {n} learnings recorded")


if __name__ == "__main__":
    main()

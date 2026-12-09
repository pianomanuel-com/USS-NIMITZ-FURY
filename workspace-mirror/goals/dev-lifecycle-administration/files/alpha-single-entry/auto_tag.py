#!/usr/bin/env python3
"""Auto-assign hashtags to memories in personal-memories.sqlite3.

Convention: the `tags` column holds comma-separated hashtags (#site, #research).
Run: python3 auto_tag.py [--apply]   (without --apply it only prints what would change)
"""
import sqlite3, sys, re
from pathlib import Path

DB = Path(__file__).with_name("personal-memories.sqlite3")

# Controlled hashtag vocabulary: hashtag -> list of keyword/phrase triggers
# (matched case-insensitively against title + summary)
VOCAB = {
    "#site": ["pianomanuel.com", "website", "web presence", "site"],
    "#research": ["search", "footprint", "public presence", "found no", "returned only"],
    "#music": ["music", "piano", "pianist", "gloria", "score", "dorico", "newzik"],
    "#gloria-2201": ["gloria 2201", "gloria-2201"],
    "#alpha": ["alpha", "single-entry", "single point of entry", "blueprint"],
    "#identity-guard": ["obituary", "lookalike", "same-named", "j. robert manuel iii", "unrelated manuel"],
    "#dev": ["manuelops", "dev lifecycle", "sprint", "jira", "github", "deploy"],
    "#sqa": ["sqa", "v&v", "qtp", "alm", "beta release", "beta sign-off"],
    "#monopoly": ["monopoly"],
    "#family": ["family", "maggie", "relative"],
    "#health": ["health", "medical", "upmc", "doctor", "clinic", "cognitive test"],
    "#finance": ["finance", "bank", "payment", "subscription", "trial"],
    "#contacts": ["contacts", "address book", "dedupe"],
    "#calendar": ["calendar", "event"],
    "#azure": ["azure", "vm"],
}

def auto_tags(title, summary):
    text = f"{title} {summary}".lower()
    tags = []
    for h, keys in VOCAB.items():
        for k in keys:
            # word-boundary match so "piano" doesn't fire inside "pianomanuel"
            if re.search(r"\b" + re.escape(k) + r"\b", text):
                tags.append(h)
                break
    return tags

def normalize(existing):
    """Merge existing manual tags into hashtag form."""
    if not existing:
        return []
    out = []
    for t in re.split(r"[,\s]+", existing.strip()):
        t = t.strip().lower()
        if not t:
            continue
        if not t.startswith("#"):
            t = "#" + t
        if t not in out:
            out.append(t)
    return out

def main():
    apply = "--apply" in sys.argv
    con = sqlite3.connect(DB)
    rows = con.execute("SELECT id, title, summary, tags FROM memories").fetchall()
    changes = []
    for mid, title, summary, tags in rows:
        auto = auto_tags(title or "", summary or "")
        manual = normalize(tags)
        merged = manual + [t for t in auto if t not in manual]
        new_tags = ", ".join(merged)
        if new_tags != (tags or ""):
            changes.append((mid, tags, new_tags))
    if not changes:
        print("no changes needed")
        return
    for mid, old, new in changes:
        print(f"{mid}\n  - {old}\n  + {new}")
    if apply:
        for mid, old, new in changes:
            con.execute("UPDATE memories SET tags=? WHERE id=?", (new, mid))
        con.commit()
        print(f"applied {len(changes)} updates")
    else:
        print("(dry run — pass --apply to write)")
    con.close()

if __name__ == "__main__":
    main()

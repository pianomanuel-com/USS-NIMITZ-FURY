#!/usr/bin/env python3
"""Read-only mirror of Robert's iPhone contacts into the pianomanuel-hub.

Authoritative source: iPhone ONLY (device id below). iPad is never read.
This script never writes to the device: no creates, updates, deletes, merges,
or restores. It only pulls and upserts locally.

Strategy:
  - Bulk-pull via the device-data daemon store, paged with --limit/--offset
    (device.invoke contacts.search ignores offset, so the daemon store is the
    only working bulk path).
  - First run: seed from the integrity-verified baseline encrypted backup
    (contacts-post-fbimport-2026-09-18.sql.enc: 2,638 contacts / 676 emails /
    198 phones, pulled 2026-09-18T20:54:30Z), decrypted with the standing
    passphrase file. Plaintext is shredded immediately after load.
  - Every run: upsert each pulled contact by contact_id
    (INSERT ... ON CONFLICT DO UPDATE); child email/phone rows are replaced
    for upserted ids so the mirror reflects the device's current values.
  - Rows are NEVER hard-deleted. last_seen_utc marks the most recent sync
    whose pull contained the id; rows absent from the latest pull stay in the
    DB as history (query last_seen_utc < last_sync_utc to find them).
  - Watermark = max provider synced_at observed in the pull. Stored in
    sync_state; used for drift/change detection between runs.
  - sync_state is updated only after a fully successful pass, then
    PRAGMA integrity_check must return 'ok'.

Usage:
    python3 sync_contacts.py          # seed (first run) + pull + upsert
    python3 sync_contacts.py --pull-only   # print pull stats, write nothing
"""
import json, os, re, sqlite3, subprocess, sys, tempfile, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "contacts.sqlite3")
SCHEMA = os.path.join(HERE, "schema.sql")

DEVICE_ID = "82fd0b18-8708-47a6-95f2-b1779a433077"  # Robert's iPhone (authoritative)
BUILDER_VERSION = "sync_contacts/1.0.0"

HOME = os.path.expanduser("~")
KEY_FILE = os.path.join(HOME, "workspace/Root/All my Files Robert/contacts-encryption-key.txt")
BASELINE_ENC = os.path.join(HOME, "workspace/Root/All my Files Robert/contacts-post-fbimport-2026-09-18.sql.enc")
BASELINE_SEEN_UTC = "2026-09-18T20:54:30Z"  # provider synced_at of the baseline pull
PAGE_LIMIT = 500

EMAIL_TAG_MAP = {"home": "home", "work": "work", "other": "other", "icloud": "other"}
PHONE_TAG_MAP = {"home": "home", "mobile": "mobile", "iphone": "mobile", "work": "work",
                 "other": "other", "phone": "other",
                 "other fax": "fax", "work fax": "fax", "fax": "fax"}

def now_utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def norm_tag(kind, label):
    m = EMAIL_TAG_MAP if kind == "email" else PHONE_TAG_MAP
    return m.get((label or "").strip().lower(), "other")

def get_state(con, key, default=None):
    row = con.execute("SELECT value FROM sync_state WHERE key=?", (key,)).fetchone()
    return row[0] if row else default

def set_state(con, key, value):
    con.execute("INSERT INTO sync_state(key,value) VALUES(?,?) "
                "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, value))

def pull_pages():
    """Yield (page_index, contact_dicts) from the daemon store, iPhone only."""
    offset, page = 0, 0
    while True:
        r = subprocess.run(
            ["device-data", "contacts", "search", "--match-mode", "literal",
             "--device", DEVICE_ID, "--limit", str(PAGE_LIMIT), "--offset", str(offset)],
            capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError("device-data pull failed: " + r.stderr[:500])
        d = json.loads(r.stdout)
        contacts = d.get("contacts", [])
        yield page, contacts
        offset += len(contacts)
        page += 1
        if len(contacts) < PAGE_LIMIT:
            break

def seed_from_baseline(con, seen_utc):
    """First-run seed from the verified encrypted baseline backup. Read-only
    w.r.t. the backup; plaintext is shredded after load."""
    if not os.path.exists(BASELINE_ENC):
        raise RuntimeError("baseline backup missing: " + BASELINE_ENC)
    if not os.path.exists(KEY_FILE):
        raise RuntimeError("passphrase file missing: " + KEY_FILE)
    tmp = tempfile.NamedTemporaryFile(prefix="baseline-seed-", suffix=".sql", delete=False)
    tmp.close()
    try:
        r = subprocess.run(
            ["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2",
             "-in", BASELINE_ENC, "-out", tmp.name, "-pass", "file:" + KEY_FILE],
            capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError("baseline decrypt failed: " + r.stderr[:300])
        n = 0
        with open(tmp.name) as f:
            for line in f:
                if line.startswith("INSERT INTO contacts "):
                    m = re.match(
                        r"INSERT INTO contacts \(contact_id, display_name, organization, job_title, synced_at\) "
                        r"VALUES \('((?:[^']|'')*)', '((?:[^']|'')*)', (?:'((?:[^']|'')*)'|NULL), "
                        r"(?:'((?:[^']|'')*)'|NULL), '((?:[^']|'')*)'\);", line)
                    if m:
                        con.execute(
                            "INSERT OR IGNORE INTO contacts(contact_id,display_name,organization,"
                            "job_title,synced_at,source,first_seen_utc,last_seen_utc) "
                            "VALUES (?,?,?,?,?,'iphone',?,?)",
                            (m.group(1), m.group(2).replace("''", "'"),
                             m.group(3).replace("''", "'") if m.group(3) else None,
                             m.group(4).replace("''", "'") if m.group(4) else None,
                             m.group(5), seen_utc, seen_utc))
                        n += 1
                elif line.startswith("INSERT INTO contact_emails"):
                    m = re.match(
                        r"INSERT INTO contact_emails \(contact_id, tag, label_raw, email\) "
                        r"VALUES \('((?:[^']|'')*)', '((?:[^']|'')*)', (?:'((?:[^']|'')*)'|NULL), "
                        r"'((?:[^']|'')*)'\);", line)
                    if m:
                        con.execute(
                            "INSERT INTO contact_emails(contact_id,tag,label_raw,email) VALUES (?,?,?,?)",
                            (m.group(1), m.group(2),
                             m.group(3).replace("''", "'") if m.group(3) else None,
                             m.group(4).replace("''", "'")))
                elif line.startswith("INSERT INTO contact_phones"):
                    m = re.match(
                        r"INSERT INTO contact_phones \(contact_id, tag, label_raw, phone\) "
                        r"VALUES \('((?:[^']|'')*)', '((?:[^']|'')*)', (?:'((?:[^']|'')*)'|NULL), "
                        r"'((?:[^']|'')*)'\);", line)
                    if m:
                        con.execute(
                            "INSERT INTO contact_phones(contact_id,tag,label_raw,phone) VALUES (?,?,?,?)",
                            (m.group(1), m.group(2),
                             m.group(3).replace("''", "'") if m.group(3) else None,
                             m.group(4).replace("''", "'")))
        con.commit()
        print(f"seeded {n} contacts from verified baseline backup", file=sys.stderr)
    finally:
        # shred the plaintext no matter what
        subprocess.run(["shred", "-u", tmp.name], capture_output=True)

def upsert_contact(con, c, seen_utc):
    cid = c.get("contact_id")
    if not cid:
        return None
    synced = (c.get("contact_synced_at") or {}).get("utc") or c.get("synced_at")
    con.execute(
        "INSERT INTO contacts(contact_id,display_name,organization,job_title,synced_at,"
        "source,first_seen_utc,last_seen_utc) VALUES (?,?,?,?,?,'iphone',?,?) "
        "ON CONFLICT(contact_id) DO UPDATE SET display_name=excluded.display_name,"
        "organization=excluded.organization,job_title=excluded.job_title,"
        "synced_at=excluded.synced_at,last_seen_utc=excluded.last_seen_utc",
        (cid, c.get("display_name") or c.get("displayName"),
         c.get("organization"), c.get("job_title"), synced, seen_utc, seen_utc))
    con.execute("DELETE FROM contact_emails WHERE contact_id=?", (cid,))
    con.execute("DELETE FROM contact_phones WHERE contact_id=?", (cid,))
    seen_e, seen_p = set(), set()
    for e in (c.get("emails") or []) + (c.get("labeled_emails") or []):
        v = e.get("value") if isinstance(e, dict) else e
        lbl = e.get("label") if isinstance(e, dict) else None
        if v and v not in seen_e:
            seen_e.add(v)
            con.execute("INSERT INTO contact_emails(contact_id,tag,label_raw,email) VALUES (?,?,?,?)",
                        (cid, norm_tag("email", lbl), lbl, v))
    for p in (c.get("phones") or []) + (c.get("labeled_phones") or []):
        v = p.get("value") if isinstance(p, dict) else p
        lbl = p.get("label") if isinstance(p, dict) else None
        if v and v not in seen_p:
            seen_p.add(v)
            con.execute("INSERT INTO contact_phones(contact_id,tag,label_raw,phone) VALUES (?,?,?,?)",
                        (cid, norm_tag("phone", lbl), lbl, v))
    return synced

def main():
    pull_only = "--pull-only" in sys.argv
    if pull_only:
        total = 0
        for _, contacts in pull_pages():
            total += len(contacts)
        print(json.dumps({"device_id": DEVICE_ID, "pulled": total}))
        return

    con = sqlite3.connect(DB_PATH)
    try:
        with open(SCHEMA) as f:
            con.executescript(f.read())
        if con.execute("SELECT COUNT(*) FROM contacts").fetchone()[0] == 0:
            seed_from_baseline(con, BASELINE_SEEN_UTC)

        seen_utc = now_utc()
        pulled, watermark = 0, get_state(con, "watermark", "")
        for _, contacts in pull_pages():
            for c in contacts:
                s = upsert_contact(con, c, seen_utc)
                pulled += 1
                if s and s > watermark:
                    watermark = s
        con.commit()

        set_state(con, "last_sync_utc", seen_utc)
        set_state(con, "watermark", watermark)
        set_state(con, "builder_version", BUILDER_VERSION)
        set_state(con, "device_id", DEVICE_ID)
        set_state(con, "last_pull_count", str(pulled))
        con.commit()

        check = con.execute("PRAGMA integrity_check").fetchone()[0]
        if check != "ok":
            raise RuntimeError("integrity_check failed: " + check)
        total = con.execute("SELECT COUNT(*) FROM contacts").fetchone()[0]
        stale = con.execute(
            "SELECT COUNT(*) FROM contacts WHERE last_seen_utc < ?", (seen_utc,)).fetchone()[0]
        print(json.dumps({"ok": True, "pulled": pulled, "total_rows": total,
                          "stale_rows": stale, "watermark": watermark,
                          "integrity": check, "sync_utc": seen_utc}))
    finally:
        con.close()

if __name__ == "__main__":
    main()

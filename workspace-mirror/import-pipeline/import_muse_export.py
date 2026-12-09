#!/usr/bin/env python3
"""One-time chunked import of the Oct 14, 2026 Muse main-chat export
(all-past-conversations.md, 95,078 lines) into conversations.sqlite3.

Why a dedicated script: the stock import_conversations.py stores a .md file
as ONE conversation. This export holds FOUR real conversations (metadata
blocks with `- Conversation ID:`) and 5,676 messages; every other `# ...`
heading in the file is message content (pasted documents), not a boundary.

Design:
  - Streams the file line by line; never loads it whole (chunked parsing).
  - A new conversation starts ONLY at a `# ` heading followed within 8
    non-empty lines by a `- Conversation ID:` metadata block.
  - Messages are `### [user|assistant] <ISO timestamp>` headers; body runs
    until the next message header, conversation boundary, or EOF.
  - Dedupe: file SHA-256 in `sources`; conversations UNIQUE(source,
    source_id); messages UNIQUE(conversation_id, text_hash) — same rules as
    import_conversations.py, source name `muse_export`.
  - Secrets: the export is pre-redacted ([REDACTED:...]); a high-confidence
    pattern scan skips (and counts) any message body that still looks like a
    live credential instead of storing it.
  - Commits every 500 messages; per-run report written to reports/.

Usage: python3 import_muse_export.py [--dry-run] [--file PATH] [--backup NAME]
Re-runnable: a second run registers the same SHA-256 and stops (no dupes).

Append mode (Dec 2, 2026): when a conversation in the file already exists
in the store (same source + source_id), its messages are APPENDED to the
existing conversation instead of being swallowed. Message dedup by
(conversation_id, text_hash) prevents duplicates, and finish_conversation
recomputes message_count from the full message set. Use --file to import
an export other than the Oct 14 one.
"""
import hashlib
import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

PIPE_DIR = Path(__file__).resolve().parent
DB = PIPE_DIR / "conversations.sqlite3"
EXPORT = (Path.home() / "workspace" / "nimitz-fury-naming" /
          "conversations-export-2026-10-14" / "all-past-conversations.md")
# Overridden by --file / --backup in main(); Importer methods read these
# globals at call time.
BACKUP_NOTE = "none"
REPORTS = PIPE_DIR / "reports"
SOURCE = "muse_export"
COMMIT_EVERY = 500
PROGRESS_EVERY = 10000

SCHEMA = """
CREATE TABLE IF NOT EXISTS sources (
    id INTEGER PRIMARY KEY,
    source TEXT NOT NULL,
    origin_path TEXT NOT NULL,
    sha256 TEXT NOT NULL UNIQUE,
    imported_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS conversations (
    id INTEGER PRIMARY KEY,
    source TEXT NOT NULL,
    source_id TEXT NOT NULL,
    title TEXT,
    created_at TEXT,
    message_count INTEGER DEFAULT 0,
    UNIQUE(source, source_id)
);
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    conversation_id INTEGER NOT NULL REFERENCES conversations(id),
    sender TEXT NOT NULL,
    text TEXT NOT NULL,
    created_at TEXT,
    model TEXT,
    text_hash TEXT NOT NULL,
    UNIQUE(conversation_id, text_hash)
);
"""

# High-confidence live-credential shapes only (the export is pre-redacted;
# this is a backstop, not a content filter). Anything matching is skipped
# and counted, never stored.
SECRET_RES = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----"),
    re.compile(r"\bsk-(?:live|proj)-[A-Za-z0-9]{16,}"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}"),
    re.compile(r"\bgho_[A-Za-z0-9]{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
]

MSG_RE = re.compile(r"^### \[(user|assistant)\]\s+(\S+)\s*$")
CONV_ID_RE = re.compile(r"^- Conversation ID:\s*`([^`]+)`\s*$")
STARTED_RE = re.compile(r"^- Started:\s*(\S+)\s*$")
SOURCE_RE = re.compile(r"^- Source:\s*(\S+)\s*$")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def looks_secret(text: str) -> bool:
    return any(rx.search(text) for rx in SECRET_RES)


class Importer:
    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        self.con = sqlite3.connect(DB)
        self.con.executescript(SCHEMA)
        self.stats = {
            "lines": 0, "conversations": 0, "messages": 0,
            "appended_conv": 0,
            "skipped_dup_conv": 0, "skipped_dup_msg": 0,
            "skipped_empty": 0, "skipped_secret": 0,
        }
        self.per_conv = []
        self._pending = 0  # uncommitted message inserts

    def register_source(self, digest):
        cur = self.con.execute(
            "INSERT OR IGNORE INTO sources (source, origin_path, sha256, imported_at, parser)"
            " VALUES (?,?,?,?,?)",
            (SOURCE, str(EXPORT), digest,
             datetime.now(timezone.utc).isoformat(), "muse_export_md"),
        )
        self.con.commit()
        return bool(cur.rowcount)

    def add_conversation(self, source_id, title, created_at, origin_source):
        cur = self.con.execute(
            "INSERT OR IGNORE INTO conversations (source, source_id, title, created_at)"
            " VALUES (?,?,?,?)",
            (SOURCE, source_id, title, created_at),
        )
        if not cur.rowcount:
            # Duplicate conversation: APPEND to the existing row instead of
            # swallowing its messages. Message dedup by (conversation_id,
            # text_hash) still prevents duplicates; finish_conversation
            # recomputes message_count from the full message set.
            row = self.con.execute(
                "SELECT id FROM conversations WHERE source=? AND source_id=?",
                (SOURCE, source_id)).fetchone()
            self.stats["appended_conv"] += 1
            return row[0] if row else None
        return cur.lastrowid

    def add_message(self, cid, sender, text, created_at):
        if not text.strip():
            self.stats["skipped_empty"] += 1
            return
        if looks_secret(text):
            self.stats["skipped_secret"] += 1
            return
        th = hashlib.sha256(f"{sender}|{text}".encode()).hexdigest()
        cur = self.con.execute(
            "INSERT OR IGNORE INTO messages"
            " (conversation_id, sender, text, created_at, model, text_hash)"
            " VALUES (?,?,?,?,?,?)",
            (cid, sender, text, created_at, None, th),
        )
        if cur.rowcount:
            self.stats["messages"] += 1
            self._pending += 1
            if self._pending >= COMMIT_EVERY:
                self.con.commit()
                self._pending = 0
        else:
            self.stats["skipped_dup_msg"] += 1

    def finish_conversation(self, cid, title, source_id):
        self.con.execute(
            "UPDATE conversations SET message_count="
            "(SELECT COUNT(*) FROM messages WHERE conversation_id=?) WHERE id=?",
            (cid, cid))
        self.con.commit()
        self._pending = 0
        n = self.con.execute(
            "SELECT message_count FROM conversations WHERE id=?", (cid,)).fetchone()[0]
        self.per_conv.append((title, source_id, n))
        self.stats["conversations"] += 1

    def run(self):
        digest = sha256_file(EXPORT)
        if self.dry_run:
            print(f"file sha256: {digest} (dry run — source NOT registered)")
        elif not self.register_source(digest):
            return f"already imported (sha256 {digest[:16]}...) — nothing to do"
        print(f"file sha256: {digest}")
        print(f"lines: {sum(1 for _ in open(EXPORT, encoding='utf-8', errors='replace'))} "
              f"(streamed, not loaded)")

        cur_title = cur_id = cur_started = cur_origin = None
        cur_cid = None
        msg_sender = msg_ts = None
        msg_lines = []

        def flush_message():
            nonlocal msg_sender, msg_ts, msg_lines
            if msg_sender is not None and cur_cid is not None and cur_cid != -1:
                body = "\n".join(msg_lines).strip()
                # strip lone separator lines inside the body
                body = "\n".join(l for l in body.split("\n") if l.strip() != "---").strip()
                self.add_message(cur_cid, msg_sender, body, msg_ts)
            msg_sender = msg_ts = None
            msg_lines = []

        def start_conversation(title, cid, started, origin):
            nonlocal cur_title, cur_id, cur_started, cur_origin, cur_cid
            flush_message()
            if cur_cid is not None and cur_cid != -1:
                self.finish_conversation(cur_cid, cur_title, cur_id)
            cur_title, cur_id, cur_started, cur_origin = title, cid, started, origin
            if self.dry_run:
                cur_cid = -1
                self.stats["conversations"] += 1
                self.per_conv.append((title, cid, 0))
            else:
                cur_cid = self.add_conversation(cid, title, started, origin)
                if cur_cid is None:
                    # Should not happen (append looks the id up); guard only.
                    cur_cid = -1

        with open(EXPORT, encoding="utf-8", errors="replace") as f:
            pending_heading = None  # (title, lines_since)
            meta = {}
            for raw in f:
                self.stats["lines"] += 1
                if self.stats["lines"] % PROGRESS_EVERY == 0:
                    print(f"  ... {self.stats['lines']} lines, "
                          f"{self.stats['messages']} messages stored")
                line = raw.rstrip("\n")

                # If we are watching a `# ` heading for its metadata block:
                # collect id/started/origin, then start the conversation when
                # the block ends (`---` separator or a message header). The
                # id line comes FIRST, so starting on it would lose started/.
                if pending_heading is not None:
                    title, age = pending_heading
                    m = CONV_ID_RE.match(line)
                    if m:
                        meta["id"] = m.group(1)
                        pending_heading = (title, age + 1)
                        continue
                    m = STARTED_RE.match(line)
                    if m:
                        meta["started"] = m.group(1)
                        pending_heading = (title, age + 1)
                        continue
                    m = SOURCE_RE.match(line)
                    if m:
                        meta["origin"] = m.group(1)
                        pending_heading = (title, age + 1)
                        continue
                    if "id" in meta and (line.strip() == "---" or MSG_RE.match(line)):
                        start_conversation(title, meta["id"],
                                           meta.get("started"), meta.get("origin"))
                        pending_heading = None
                        meta = {}
                        # fall through: process this line normally below
                    elif line.strip() == "" or line.startswith("- "):
                        if age < 8:
                            pending_heading = (title, age + 1)
                            continue
                        # Aged out without an id: not a conversation heading.
                        pending_heading = None
                        meta = {}
                        if msg_sender is not None:
                            msg_lines.append(f"# {title}")
                        # fall through and process `line` normally below
                    else:
                        # Content line before any id: not a conversation.
                        pending_heading = None
                        meta = {}
                        if msg_sender is not None:
                            msg_lines.append(f"# {title}")
                        # fall through and process `line` normally below

                if line.startswith("# ") and not line.startswith("## "):
                    pending_heading = (line[2:].strip(), 0)
                    meta = {}
                    continue

                m = MSG_RE.match(line)
                if m:
                    flush_message()
                    msg_sender, msg_ts = m.group(1), m.group(2)
                    msg_lines = []
                    continue

                if msg_sender is not None:
                    msg_lines.append(line)

        flush_message()
        if cur_cid is not None and cur_cid != -1:
            self.finish_conversation(cur_cid, cur_title, cur_id)
        self.con.commit()

        # If the last conversation was a dry-run/dup placeholder, fix counts.
        s = self.stats
        summary = (f"imported {s['conversations']} conversations, {s['messages']} messages "
                   f"from {s['lines']} lines; appended to {s['appended_conv']} existing "
                   f"conversations; skipped: {s['skipped_dup_conv']} dup "
                   f"conversations, {s['skipped_dup_msg']} dup messages, "
                   f"{s['skipped_empty']} empty, {s['skipped_secret']} secret-pattern")
        return summary

    def report(self, summary):
        REPORTS.mkdir(exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
        cur = self.con.execute(
            "SELECT source, COUNT(*), COALESCE(SUM(message_count),0) "
            "FROM conversations GROUP BY source")
        lines = [f"# Muse export import report — {stamp}", "",
                 f"Source file: {EXPORT}",
                 f"Run summary: {summary}", "",
                 "## Store totals after this run", ""]
        for src, nconv, nmsg in cur.fetchall():
            lines.append(f"- {src}: {nconv} conversations, {nmsg} messages")
        lines += ["", "## Conversations in this export", ""]
        for title, cid, n in self.per_conv:
            lines.append(f"- {title} (`{cid}`): {n} messages")
        lines += ["", "## Notes",
                  "- Chunked streaming parse: file read line by line, never loaded whole.",
                  "- Boundaries are `# ` headings followed by a `- Conversation ID:` block;",
                  "  all other `# ` headings are message content (pasted documents).",
                  "- Dedupe: file SHA-256 in sources; (source, source_id) per conversation;",
                  "  (conversation_id, text_hash) per message.",
                  "- Secret backstop: high-confidence live-credential patterns are skipped,",
                  "  never stored (export itself is pre-redacted).",
                  "- Backup before this run: " + BACKUP_NOTE]
        rp = REPORTS / f"muse-export-import-{stamp}.md"
        rp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return rp


def main():
    global EXPORT, BACKUP_NOTE
    args = sys.argv[1:]
    dry = "--dry-run" in args
    if "--file" in args:
        i = args.index("--file")
        if i + 1 < len(args):
            EXPORT = Path(args[i + 1])
    if "--backup" in args:
        i = args.index("--backup")
        if i + 1 < len(args):
            BACKUP_NOTE = args[i + 1]
    imp = Importer(dry_run=dry)
    summary = imp.run()
    rp = imp.report(summary)
    print(summary)
    print(f"report: {rp}")
    print(f"db: {DB}")


if __name__ == "__main__":
    sys.exit(main())

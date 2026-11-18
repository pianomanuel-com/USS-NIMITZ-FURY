#!/usr/bin/env python3
"""
get-all-past-conversations.py — copy-paste exporter for Robert's past conversations.

WHAT THIS IS
------------
A single-file, stdlib-only program. Copy this one file anywhere, put
MEMORY-USS-NIMITZ-FURY.db next to it (or pass --db), and run:

    python3 get-all-past-conversations.py

It reads the LOCAL database file that was built earlier from accessible
Muse conversation records (main chat, WhatsApp side chat, unattributed
cron/subagent runs, and one imported document). It does NOT call any live
Muse/Anthropic API and does NOT claim standalone access to private Muse
records — it only exports what is already in the local .db file.

WHAT IT EXPORTS
---------------
* Every conversation in the `conversations` table
* Every message in the `messages` table, in order
* Per-conversation Markdown files + an INDEX.md, or one combined file

REDACTION (always on by default)
--------------------------------
The database is known to contain a historically pasted Anthropic API key
(Sep 17, 2026 — treat as compromised). The exporter redacts:
  - Anthropic keys      sk-ant-...
  - OpenAI keys         sk-... (careful form)
  - GitHub PATs         ghp_..., github_pat_...
  - Tailscale keys      tskey-...
  - Slack tokens        xox[baprs]-...
  - Generic long tokens labeled as api_key / bearer
Redacted values become [REDACTED:ANTHROPIC_KEY] etc. Use --no-redact
only if you fully understand the risk (not recommended).

NEVER send the database or its exports to GitHub, Jira, email, or any
public surface. Exports are written with mode 0600.

USAGE
-----
    python3 get-all-past-conversations.py [--db PATH] [--out DIR] [--format md|txt]
                                          [--single-file] [--no-redact]
                                          [--skip-unattributed]

EXAMPLES
--------
    # Default: ./conversations-export/ with one .md per conversation
    python3 get-all-past-conversations.py

    # One big file instead of many
    python3 get-all-past-conversations.py --single-file --out ./all.txt

    # Custom db location
    python3 get-all-past-conversations.py --db /path/to/MEMORY-USS-NIMITZ-FURY.db
"""

import argparse
import os
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DB = Path.home() / "workspace" / "nimitz-fury-naming" / "MEMORY-USS-NIMITZ-FURY.db"

# ---------------------------------------------------------------------------
# Redaction
# ---------------------------------------------------------------------------
# Order matters: most specific first.
REDACT_PATTERNS = [
    ("ANTHROPIC_KEY", re.compile(r"sk-ant-[A-Za-z0-9\-_]{8,}")),
    ("GITHUB_PAT",    re.compile(r"github_pat_[A-Za-z0-9_]{10,}")),
    ("GITHUB_TOKEN",  re.compile(r"\bghp_[A-Za-z0-9]{10,}")),
    ("TAILSCALE_KEY", re.compile(r"tskey-[A-Za-z0-9\-_]{8,}")),
    ("SLACK_TOKEN",   re.compile(r"xox[abprs]-[A-Za-z0-9\-]{8,}")),
    # OpenAI-style sk- keys: require a reasonably long body to avoid
    # false positives on short fragments. Placed after sk-ant-.
    ("OPENAI_KEY",    re.compile(r"\bsk-[A-Za-z0-9]{20,}")),
    # Bearer tokens in headers
    ("BEARER_TOKEN",  re.compile(r"(?i)(bearer\s+)[A-Za-z0-9\-_\.~\+/=]{20,}")),
    # Generic "api_key = <long secret>" assignments
    ("API_KEY_VALUE", re.compile(r"(?i)(api[_-]?key\s*[:=]\s*['\"]?)([A-Za-z0-9\-_]{20,})(['\"]?)")),
]

def redact(text: str) -> tuple[str, int]:
    """Redact secrets from text. Returns (redacted_text, count)."""
    count = 0
    for label, rx in REDACT_PATTERNS:
        def _sub(m, label=label):
            # Preserve prefix groups for BEARER_TOKEN / API_KEY_VALUE
            if label in ("BEARER_TOKEN", "API_KEY_VALUE"):
                # group(1) is the prefix like "Bearer " or "api_key: '"
                prefix = m.group(1)
                return f"{prefix}[REDACTED:{label}]"
            return f"[REDACTED:{label}]"
        text, n = rx.subn(_sub, text)
        count += n
    return text, count


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def safe_filename(name: str, fallback: str) -> str:
    name = (name or "").strip() or fallback
    name = re.sub(r"[^\w\-. ]+", "_", name).strip()
    name = re.sub(r"\s+", "_", name)
    return name[:80] or fallback


def fmt_header(title: str, started_at: str, source: str, conv_id: str) -> str:
    return (
        f"# {title}\n\n"
        f"- Conversation ID: `{conv_id}`\n"
        f"- Started: {started_at}\n"
        f"- Source: {source}\n"
        f"- Exported: {datetime.now(timezone.utc).isoformat()}\n"
        f"- Redaction: secrets replaced with [REDACTED:...]\n\n"
        f"---\n\n"
    )


def write_private(path: Path, text: str) -> None:
    """Write text file and force mode 0600."""
    path.parent.mkdir(parents=True, exist_ok=True)
    # Open with O_CREAT|O_WRONLY|O_TRUNC and mode 0o600 so the file is
    # private even under a permissive umask.
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
    except BaseException:
        try:
            os.close(fd)
        except OSError:
            pass
        raise
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


# ---------------------------------------------------------------------------
# Export
# ---------------------------------------------------------------------------
def export_conversations(db_path: Path, out_dir: Path, fmt: str,
                         single_file: bool, do_redact: bool,
                         skip_unattributed: bool) -> dict:
    if not db_path.exists():
        sys.exit(f"ERROR: database not found: {db_path}\n"
                 f"Put MEMORY-USS-NIMITZ-FURY.db next to this script or pass --db PATH.")

    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    try:
        # Integrity + tables
        ok = con.execute("PRAGMA integrity_check").fetchone()[0]
        if ok != "ok":
            sys.exit(f"ERROR: integrity_check failed: {ok}")
        tables = {r[0] for r in con.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        if not {"conversations", "messages"} <= tables:
            sys.exit(f"ERROR: expected tables missing. Found: {sorted(tables)}")

        q = "SELECT id, title, started_at, source FROM conversations ORDER BY started_at"
        conversations = list(con.execute(q))
        if skip_unattributed:
            conversations = [c for c in conversations if c["id"] != "unattributed"]

        total_messages = 0
        total_redactions = 0
        index_lines = [
            "# Past conversations export",
            "",
            f"- Source DB: `{db_path}`",
            f"- Exported: {datetime.now(timezone.utc).isoformat()}",
            f"- Conversations: {len(conversations)}",
            f"- Redaction: {'ON' if do_redact else 'OFF (NOT RECOMMENDED)'}",
            "",
            "## Conversations",
            "",
        ]

        out_dir.mkdir(parents=True, exist_ok=True)

        if single_file:
            ext = "md" if fmt == "md" else "txt"
            single_path = out_dir / f"all-past-conversations.{ext}"
            # Stream to disk in chunks to stay memory-light on large DBs.
            fd = os.open(str(single_path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as fh:
                    fh.write("# All past conversations\n\n")
                    fh.write(f"Exported: {datetime.now(timezone.utc).isoformat()}\n\n---\n\n")
                    for conv in conversations:
                        cid = conv["id"]
                        title = conv["title"] or cid
                        fh.write(fmt_header(title, conv["started_at"], conv["source"], cid))
                        cur = con.execute(
                            "SELECT sent_at, role, text FROM messages "
                            "WHERE conversation_id = ? ORDER BY id", (cid,))
                        n = 0
                        for row in cur:
                            text = row["text"] or ""
                            if do_redact:
                                text, rc = redact(text)
                                total_redactions += rc
                            if fmt == "md":
                                fh.write(f"### [{row['role']}] {row['sent_at']}\n\n{text}\n\n---\n\n")
                            else:
                                fh.write(f"[{row['sent_at']}] {row['role']}:\n{text}\n\n"
                                         f"{'=' * 60}\n\n")
                            n += 1
                        total_messages += n
                        index_lines.append(f"- {title} (`{cid}`) — {n} messages")
            except BaseException:
                try:
                    os.close(fd)
                except OSError:
                    pass
                raise
            try:
                os.chmod(single_path, 0o600)
            except OSError:
                pass
            print(f"Wrote {single_path} ({total_messages} messages)")
        else:
            for conv in conversations:
                cid = conv["id"]
                title = conv["title"] or cid
                fname = f"{safe_filename(title, cid)}__{safe_filename(cid, 'conv')}.{fmt}"
                fpath = out_dir / fname
                fd = os.open(str(fpath), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
                try:
                    with os.fdopen(fd, "w", encoding="utf-8") as fh:
                        if fmt == "md":
                            fh.write(fmt_header(title, conv["started_at"], conv["source"], cid))
                        else:
                            fh.write(f"{title}\nID: {cid}\nStarted: {conv['started_at']}\n"
                                     f"Source: {conv['source']}\n\n{'=' * 60}\n\n")
                        cur = con.execute(
                            "SELECT sent_at, role, text FROM messages "
                            "WHERE conversation_id = ? ORDER BY id", (cid,))
                        n = 0
                        for row in cur:
                            text = row["text"] or ""
                            if do_redact:
                                text, rc = redact(text)
                                total_redactions += rc
                            if fmt == "md":
                                fh.write(f"### [{row['role']}] {row['sent_at']}\n\n{text}\n\n---\n\n")
                            else:
                                fh.write(f"[{row['sent_at']}] {row['role']}:\n{text}\n\n"
                                         f"{'=' * 60}\n\n")
                            n += 1
                    total_messages += n
                    index_lines.append(f"- [{title}]({fname}) — {n} messages")
                except BaseException:
                    try:
                        os.close(fd)
                    except OSError:
                        pass
                    raise
                try:
                    os.chmod(fpath, 0o600)
                except OSError:
                    pass
                print(f"Wrote {fname} ({n} messages)")

            index_lines.append("")
            index_lines.append(f"Total messages: {total_messages}")
            index_lines.append(f"Total redactions: {total_redactions}")
            write_private(out_dir / "INDEX.md",
                          "\n".join(index_lines) + "\n")

        return {"conversations": len(conversations),
                "messages": total_messages,
                "redactions": total_redactions}
    finally:
        con.close()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Export all past conversations from the local "
                    "MEMORY-USS-NIMITZ-FURY.db with secret redaction.")
    ap.add_argument("--db", type=Path, default=DEFAULT_DB,
                    help="Path to MEMORY-USS-NIMITZ-FURY.db")
    ap.add_argument("--out", type=Path, default=Path("./conversations-export"),
                    help="Output directory (default: ./conversations-export)")
    ap.add_argument("--format", choices=["md", "txt"], default="md",
                    help="Output format (default: md)")
    ap.add_argument("--single-file", action="store_true",
                    help="Write one combined file instead of one per conversation")
    ap.add_argument("--no-redact", action="store_true",
                    help="Disable secret redaction (NOT recommended)")
    ap.add_argument("--skip-unattributed", action="store_true",
                    help="Skip the 'unattributed' cron/subagent/system conversation")
    args = ap.parse_args(argv)

    # Allow ./conversations-export to resolve next to the DB when --out is
    # relative and the script was copy-pasted elsewhere: keep it simple and
    # use the current working directory, which is the least surprising.
    stats = export_conversations(
        db_path=args.db.expanduser(),
        out_dir=args.out.expanduser(),
        fmt=args.format,
        single_file=args.single_file,
        do_redact=not args.no_redact,
        skip_unattributed=args.skip_unattributed,
    )
    print(f"Done: {stats['conversations']} conversations, "
          f"{stats['messages']} messages, "
          f"{stats['redactions']} redactions.")
    print("Reminder: keep exports private (mode 0600). "
          "Never send to GitHub, Jira, email, or any public surface.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

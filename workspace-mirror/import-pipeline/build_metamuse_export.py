#!/usr/bin/env python3
"""Build the Dec 2, 2026 Meta Muse export .md from the staging JSONL
(/tmp/metamuse-staging.jsonl) assembled from chat.read_messages pages.

Format matches the Oct 14, 2026 export (all-past-conversations.md) so the
chunked importer (import_muse_export.py) can read it:
  - `# <Title>` + `- Conversation ID:` / `- Started:` / `- Source:` /
    `- Exported:` / `- Redaction:` block, then `---`
  - Messages as `### [user|assistant] <ISO timestamp>` with the body,
    separated by `---`.
  - Redaction: same patterns as get-all-past-conversations.py
    (sk-ant-, github_pat_, ghp_, tskey-, xox, sk- long, Bearer, api_key).
  - Output written mode 0600 (conversation content; local only, never
    publish/send/file).

Usage: python3 build_metamuse_export.py [--staging PATH] [--out PATH]
"""
import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

STAGING = Path("/tmp/metamuse-staging.jsonl")
OUT_DIR = Path.home() / "workspace" / "import-pipeline" / "conversations-export-2026-12-02"
OUT_NAME = "all-past-metamuse-2026-12-02.md"

TITLES = {
    "592b1cdb-3c38-42f0-8958-15d80791c7a9": "Start conversation with Eve",
    "c61ed4f4-120c-45d2-a3cb-0584a0edefa2": "WhatsApp",
    "f5814263-7c67-4f06-9f7c-6974fa33c700": "Eve is Here",
}

# Same redaction patterns as get-all-past-conversations.py (order matters).
REDACT_PATTERNS = [
    ("ANTHROPIC_KEY", re.compile(r"sk-ant-[A-Za-z0-9\-_]{8,}")),
    ("GITHUB_PAT",    re.compile(r"github_pat_[A-Za-z0-9_]{10,}")),
    ("GITHUB_TOKEN",  re.compile(r"\bghp_[A-Za-z0-9]{10,}")),
    ("TAILSCALE_KEY", re.compile(r"tskey-[A-Za-z0-9\-_]{8,}")),
    ("SLACK_TOKEN",   re.compile(r"xox[abprs]-[A-Za-z0-9\-]{8,}")),
    ("OPENAI_KEY",    re.compile(r"\bsk-[A-Za-z0-9]{20,}")),
    ("BEARER_TOKEN",  re.compile(r"(?i)(bearer\s+)[A-Za-z0-9\-_\.~\+/=]{20,}")),
    ("API_KEY_VALUE", re.compile(r"(?i)(api[_-]?key\s*[:=]\s*['\"]?)([A-Za-z0-9\-_]{20,})(['\"]?)")),
]

MSG_HDR_RE = re.compile(r"^### \[(user|assistant)\]\s+\S+\s*$")


def redact(text):
    count = 0
    for label, rx in REDACT_PATTERNS:
        def _sub(m, label=label):
            if label in ("BEARER_TOKEN", "API_KEY_VALUE"):
                return f"{m.group(1)}[REDACTED:{label}]"
            return f"[REDACTED:{label}]"
        text, n = rx.subn(_sub, text)
        count += n
    return text, count


def iso_ms(ts_ms):
    return datetime.fromtimestamp(ts_ms / 1000, timezone.utc).isoformat(timespec="milliseconds")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--staging", default=str(STAGING))
    ap.add_argument("--out", default=str(OUT_DIR / OUT_NAME))
    args = ap.parse_args()

    by_chat = defaultdict(list)
    n_lines = 0
    for raw in open(args.staging, encoding="utf-8"):
        raw = raw.strip()
        if not raw:
            continue
        r = json.loads(raw)
        assert r["role"] in ("user", "assistant"), r
        by_chat[r["chat_id"]].append(r)
        n_lines += 1

    # Order: main first, then WhatsApp, then fork (import order is irrelevant).
    order = ["592b1cdb-3c38-42f0-8958-15d80791c7a9",
             "c61ed4f4-120c-45d2-a3cb-0584a0edefa2",
             "f5814263-7c67-4f06-9f7c-6974fa33c700"]
    unknown = [c for c in by_chat if c not in order]
    if unknown:
        print(f"WARNING: unknown chat ids (no title): {unknown}", file=sys.stderr)
        order += sorted(unknown)

    now = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
    out = [f"# All past conversations\n\nExported: {now}\n\n---\n"]
    total_red = 0
    per_conv = []
    hdr_warnings = 0
    for cid in order:
        msgs = by_chat.get(cid, [])
        if not msgs:
            continue
        msgs.sort(key=lambda r: (r["ts_ms"], r["seq"]))
        title = TITLES.get(cid, cid)
        started = iso_ms(msgs[0]["ts_ms"])
        out.append(f"\n# {title}\n\n- Conversation ID: `{cid}`\n"
                   f"- Started: {started}\n- Source: muse_export\n"
                   f"- Exported: {now}\n"
                   f"- Redaction: secrets replaced with [REDACTED:...]\n\n---\n")
        for r in msgs:
            body, n = redact(r["content"])
            total_red += n
            # A body line that looks like a message header would split the
            # message on re-import; warn rather than silently mangling it.
            for bl in body.split("\n"):
                if MSG_HDR_RE.match(bl):
                    hdr_warnings += 1
                    print(f"WARNING: body line looks like a message header "
                          f"(chat {cid} seq {r['seq']}): {bl[:80]}", file=sys.stderr)
            out.append(f"\n### [{r['role']}] {iso_ms(r['ts_ms'])}\n\n{body}\n\n---\n")
        per_conv.append((title, cid, len(msgs)))

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(out)
    out_path.write_text(text, encoding="utf-8")
    out_path.chmod(0o600)
    digest = hashlib.sha256(text.encode()).hexdigest()
    print(f"staging lines: {n_lines}")
    for title, cid, n in per_conv:
        print(f"  {title} (`{cid}`): {n} messages")
    print(f"total messages: {sum(n for _, _, n in per_conv)}")
    print(f"redactions applied: {total_red}")
    print(f"header-like body lines: {hdr_warnings}")
    print(f"output: {out_path} (mode 0600)")
    print(f"sha256: {digest}")
    print(f"bytes: {len(text.encode())}")


if __name__ == "__main__":
    main()

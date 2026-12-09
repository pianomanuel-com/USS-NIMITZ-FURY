#!/usr/bin/env python3
"""extract_chat_page.py — pull user/assistant items out of a saved
chat.read_messages tool-output JSON file and append them to a JSONL staging
file. Developer/system/handoff items are SKIPPED (they are runtime internals,
not conversation). Run once per page file.

Usage:
  python3 extract_chat_page.py <page_json> <staging_jsonl>

The page JSON is the raw chat.read_messages result:
  {"chat_id": ..., "page": {...}, "turns": [{"id": ..., "items": [
      {"role": "user"|"assistant"|"developer", "content": ...,
       "occurred_at_ms": ..., "seq": ...}]}]}
Staging lines:
  {"chat_id","turn_id","seq","role","ts_ms","content"}
"""
import json
import sys

def main():
    page_path, staging_path = sys.argv[1], sys.argv[2]
    with open(page_path, encoding="utf-8") as f:
        data = json.load(f)
    chat_id = data.get("chat_id", "")
    kept = skipped = 0
    out = []
    for turn in data.get("turns", []):
        tid = turn.get("id", "")
        for it in turn.get("items", []):
            role = it.get("role", "")
            if role not in ("user", "assistant"):
                skipped += 1
                continue
            content = it.get("content") or ""
            if not content.strip():
                skipped += 1
                continue
            out.append({
                "chat_id": chat_id,
                "turn_id": tid,
                "seq": it.get("seq"),
                "role": role,
                "ts_ms": it.get("occurred_at_ms"),
                "content": content,
            })
            kept += 1
    with open(staging_path, "a", encoding="utf-8") as f:
        for rec in out:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"{page_path}: kept {kept} user/assistant items, skipped {skipped} developer/empty")

if __name__ == "__main__":
    main()

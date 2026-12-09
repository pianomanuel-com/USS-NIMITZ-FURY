# Muse export import report — 2026-11-26T185332Z

Source file: /home/hatch/workspace/nimitz-fury-naming/conversations-export-2026-10-14/all-past-conversations.md
Run summary: already imported (sha256 c8bc250f34c347dd...) — nothing to do

## Store totals after this run

- chatgpt: 2 conversations, 3 messages
- claude: 1 conversations, 2 messages
- deepseek: 1 conversations, 2 messages
- gemini: 1 conversations, 2 messages
- generic: 1 conversations, 2 messages
- grok: 1 conversations, 2 messages
- muse_export: 4 conversations, 4533 messages
- pasted: 1 conversations, 1579 messages

## Conversations in this export


## Notes
- Chunked streaming parse: file read line by line, never loaded whole.
- Boundaries are `# ` headings followed by a `- Conversation ID:` block;
  all other `# ` headings are message content (pasted documents).
- Dedupe: file SHA-256 in sources; (source, source_id) per conversation;
  (conversation_id, text_hash) per message.
- Secret backstop: high-confidence live-credential patterns are skipped,
  never stored (export itself is pre-redacted).
- Backup before this run: conversations.sqlite3.bak-2026-11-26T1349Z

# Muse export import report — 2026-12-02T203150Z

Source file: /home/hatch/workspace/import-pipeline/conversations-export-2026-12-02/all-past-metamuse-2026-12-02.md
Run summary: imported 3 conversations, 425 messages from 2884 lines; appended to 2 existing conversations; skipped: 0 dup conversations, 21 dup messages, 0 empty, 0 secret-pattern

## Store totals after this run

- chatgpt: 2 conversations, 3 messages
- claude: 1 conversations, 2 messages
- deepseek: 1 conversations, 2 messages
- gemini: 1 conversations, 2 messages
- generic: 1 conversations, 2 messages
- grok: 1 conversations, 2 messages
- muse_export: 5 conversations, 4958 messages
- pasted: 1 conversations, 1579 messages

## Conversations in this export

- Start conversation with Eve (`592b1cdb-3c38-42f0-8958-15d80791c7a9`): 2425 messages
- WhatsApp (`c61ed4f4-120c-45d2-a3cb-0584a0edefa2`): 79 messages
- Eve is Here (`f5814263-7c67-4f06-9f7c-6974fa33c700`): 35 messages

## Notes
- Chunked streaming parse: file read line by line, never loaded whole.
- Boundaries are `# ` headings followed by a `- Conversation ID:` block;
  all other `# ` headings are message content (pasted documents).
- Dedupe: file SHA-256 in sources; (source, source_id) per conversation;
  (conversation_id, text_hash) per message.
- Secret backstop: high-confidence live-credential patterns are skipped,
  never stored (export itself is pre-redacted).
- Backup before this run: conversations.sqlite3.bak-2026-12-02T2031Z

# Muse export import report — 2026-11-26T185304Z

Source file: /home/hatch/workspace/nimitz-fury-naming/conversations-export-2026-10-14/all-past-conversations.md
Run summary: imported 4 conversations, 4533 messages from 95078 lines; skipped: 0 dup conversations, 665 dup messages, 478 empty, 0 secret-pattern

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

- Unattributed (cron / subagent / system runs) (`unattributed`): 2418 messages
- Start conversation with Eve (`592b1cdb-3c38-42f0-8958-15d80791c7a9`): 2112 messages
- WhatsApp (`c61ed4f4-120c-45d2-a3cb-0584a0edefa2`): 2 messages
- Captain's Vision 2026-10-13 (`vision-2026-10-13`): 1 messages

## Notes
- Chunked streaming parse: file read line by line, never loaded whole.
- Boundaries are `# ` headings followed by a `- Conversation ID:` block;
  all other `# ` headings are message content (pasted documents).
- Dedupe: file SHA-256 in sources; (source, source_id) per conversation;
  (conversation_id, text_hash) per message.
- Secret backstop: high-confidence live-credential patterns are skipped,
  never stored (export itself is pre-redacted).
- Backup before this run: conversations.sqlite3.bak-2026-11-26T1349Z

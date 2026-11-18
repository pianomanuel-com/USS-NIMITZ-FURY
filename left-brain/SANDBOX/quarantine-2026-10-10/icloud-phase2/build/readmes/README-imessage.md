# imessage.db — iMessage metadata catalog (2026-09-21)
7 threads, 1789 messages. Source: MacBook Pro via imessage.threads + imessage.search (read-only).
Schema: threads(thread_key, service, is_group, chat_display_name, participant_count, participants_json, latest_message_date, unread_count) + messages(message_id, thread_key, date, is_from_me, sender_handle, has_attachments, attachment_count) + import_log.
METADATA ONLY — no message body text is stored, by design. Bodies remain live on the Mac. Date range: 2019-11-26 → 2026-09-21. Cursor walked to oldest history; total_available unknown (30k cap not reached).
Integrity: PRAGMA integrity_check = ok. Rebuild: sqlite3 imessage.db < imessage.sql

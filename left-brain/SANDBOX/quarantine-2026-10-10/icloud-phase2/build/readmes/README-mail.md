# mail.db — Apple Mail header catalog (2026-09-21)
4447 rows (full archive: 4447 of 4447 available). Source: MacBook Pro Apple Mail via email.search, headers only (read-only).
Schema: emails(row_id, message_id, from_addr, to_addrs, subject, date, mailbox, has_attachments) + emails_fts (FTS5 on subject+sender) + import_log.
HEADERS ONLY — no email bodies stored, by design. Bodies remain live in Apple Mail. Date range: 2018-01-07 → 2026-09-21.
Integrity: PRAGMA integrity_check = ok. Rebuild: sqlite3 mail.db < mail.sql

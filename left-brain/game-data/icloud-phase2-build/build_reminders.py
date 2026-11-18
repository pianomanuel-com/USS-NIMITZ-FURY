#!/usr/bin/env python3
"""Build reminders.sqlite3 for iCloud Phase 2 (2026-09-30 refresh).

Read-only mirror of Joseph Robert Manuel IV's iCloud Reminders as observed
2026-09-30 via the online MacBook Pro (device 81fa8bcf...).

Source: collect-2026-09-30/reminders/reminders_raw.json
        (reminders.list(status=all) -> 480 unique reminders, single call;
         re-verified 2026-09-30: same 480 IDs, zero differing rows, delta 0)
"""
import json, os, sqlite3

BASE = os.path.expanduser('~/workspace/icloud-phase2/collect-2026-09-30/reminders')
OUT = os.path.expanduser('~/workspace/game-data/icloud-phase2/reminders.sqlite3')

def main():
    d = json.load(open(os.path.join(BASE, 'reminders_raw.json'), encoding='utf-8'))
    rs = d['reminders']
    assert len(rs) == 480, f'expected 480, got {len(rs)}'
    assert len({r['reminder_id'] for r in rs}) == 480, 'duplicate reminder_ids!'

    if os.path.exists(OUT):
        os.remove(OUT)
    con = sqlite3.connect(OUT)
    cur = con.cursor()
    cur.execute('''CREATE TABLE reminders(
      id INTEGER PRIMARY KEY,
      reminder_id TEXT UNIQUE,
      title TEXT,
      notes TEXT,
      list_name TEXT,
      list_id TEXT,
      list_color TEXT,
      due_date TEXT,
      start_date TEXT,
      priority INTEGER,
      priority_name TEXT,
      is_completed INTEGER,
      recurrence_json TEXT)''')
    cur.execute('CREATE INDEX idx_reminders_list ON reminders(list_name)')
    cur.execute('CREATE INDEX idx_reminders_due ON reminders(due_date)')
    cur.execute('''CREATE TABLE import_log(
      id INTEGER PRIMARY KEY, imported_at TEXT, source TEXT, row_count INTEGER, note TEXT)''')
    for r in rs:
        rec = r.get('recurrence')
        cur.execute('''INSERT INTO reminders(reminder_id,title,notes,list_name,list_id,list_color,
                       due_date,start_date,priority,priority_name,is_completed,recurrence_json)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?)''',
                    (r['reminder_id'], r.get('title'), r.get('notes'), r.get('list_name'),
                     r.get('list_id'), r.get('list_color'), r.get('due_date'), r.get('start_date'),
                     r.get('priority'), r.get('priority_name'), int(bool(r.get('is_completed'))),
                     json.dumps(rec) if rec else None))
    newest_due = max((r['due_date'] for r in rs if r.get('due_date')), default=None)
    cur.execute('''INSERT INTO import_log(imported_at, source, row_count, note)
                   VALUES (datetime('now'), ?, 480, ?)''',
                ('reminders.list(status=all), MacBook Pro 81fa8bcf (2026-09-30), single call, no pagination',
                 f'480 unique reminders; 0 completed; 39 with due dates (newest {newest_due}); '
                 '4 recurring; 9 with notes. Lists: Grocery List Sharing 250, To Do 198, '
                 'Music-Scores 26, Skills-Robert 6. Secret scan: no credentials/tokens/SSNs; '
                 '2 benign "password"-worded task titles about Chrome import.'))
    con.commit()
    print('rows:', cur.execute('SELECT COUNT(*) FROM reminders').fetchone()[0])
    print('integrity:', cur.execute('PRAGMA integrity_check').fetchone()[0])
    con.close()

if __name__ == '__main__':
    main()

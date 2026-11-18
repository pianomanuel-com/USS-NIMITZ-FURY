#!/usr/bin/env python3
"""Build notes.sqlite3 for iCloud Phase 2 (2026-09-30 refresh).

Read-only mirror of Joseph Robert Manuel IV's iCloud Notes as observed
2026-09-30 via the online MacBook Pro (device 81fa8bcf...).

Sources (all local, collected read-only):
  collect-2026-09-30/notes/meta_page1.json   - 100 note metadata rows (re-verified 2026-09-30; fresh raw in meta_page1_raw.json)
  collect-2026-09-30/notes/meta_page2.json   - 76 note metadata rows (re-verified 2026-09-30 via fresh notes.list offset=100)
  collect-2026-09-30/notes/notes.jsonl       - per-note bodies from notes.read (sanitized; unchanged)

Refresh 2026-09-30: 176 notes, delta 0 (zero new IDs, zero metadata changes).

Withholding (never stored):
  - EC40949D-2DF2-4E35-B9BF-221BAF5A0B51 : title IS a live API key; body never opened
  - 1E8A873E-B935-42E1-8AA7-1FC6761C3FFD : "Gemini backup codes" body holds backup codes
  - 2EA840B1-88CE-4AB2-8767-52809986911E : "Backup code" body holds a backup code
  - D8D87B1D-FA20-4DD6-BFDF-A9A70094E5DC : title/body hold SSN-like ID, phones, emails
"""
import json, os, sqlite3, sys

BASE = os.path.expanduser('~/workspace/icloud-phase2/collect-2026-09-30/notes')
OUT = os.path.expanduser('~/workspace/game-data/icloud-phase2/notes.sqlite3')

WITHHOLD = {
    'EC40949D-2DF2-4E35-B9BF-221BAF5A0B51': (
        '[withheld: credential-bearing note]',
        'withheld: note title and body contain a live API key (observed 2026-09-30); body never opened'),
    '1E8A873E-B935-42E1-8AA7-1FC6761C3FFD': (
        None,  # keep live title "Gemini backup codes"
        'withheld: body contains account backup codes'),
    '2EA840B1-88CE-4AB2-8767-52809986911E': (
        None,  # keep live title "Backup code"
        'withheld: body contains an account backup code'),
    'D8D87B1D-FA20-4DD6-BFDF-A9A70094E5DC': (
        '[withheld: sensitive identification data]',
        'withheld: title/body contain SSN-like identifier, phone numbers, and email addresses'),
}

def main():
    meta = json.load(open(os.path.join(BASE, 'meta_page1.json'), encoding='utf-8'))
    meta += json.load(open(os.path.join(BASE, 'meta_page2.json'), encoding='utf-8'))
    bodies = {}
    for line in open(os.path.join(BASE, 'notes.jsonl'), encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        bodies[r['note_id']] = r
    assert len(meta) == 176, f'expected 176 metadata rows, got {len(meta)}'
    assert len(bodies) == 176, f'expected 176 body records, got {len(bodies)}'

    if os.path.exists(OUT):
        os.remove(OUT)
    con = sqlite3.connect(OUT)
    cur = con.cursor()
    cur.execute('''CREATE TABLE notes(
      id INTEGER PRIMARY KEY,
      note_id TEXT UNIQUE,
      title TEXT,
      body_text TEXT,
      folder TEXT,
      created_at TEXT,
      modified_at TEXT,
      native_id TEXT,
      is_pinned INTEGER,
      text_available INTEGER,
      text_truncated INTEGER,
      read_error TEXT)''')
    cur.execute('CREATE INDEX idx_notes_folder ON notes(folder)')
    cur.execute('CREATE INDEX idx_notes_modified ON notes(modified_at)')
    cur.execute('''CREATE TABLE import_log(
      id INTEGER PRIMARY KEY, imported_at TEXT, source TEXT, row_count INTEGER, note TEXT)''')
    cur.execute("CREATE VIRTUAL TABLE notes_fts USING fts5(title, body_text, content='notes', content_rowid='id')")

    n_withheld = 0
    n_unavailable = 0
    for m in meta:
        nid = m['note_id']
        b = bodies[nid]
        title = m.get('title')
        body = b.get('body')
        read_error = b.get('read_error')
        if nid in WITHHOLD:
            title_ov, reason = WITHHOLD[nid]
            if title_ov:
                title = title_ov
            body = None
            read_error = reason
            n_withheld += 1
        if b.get('unavailable') or not m.get('text_available'):
            n_unavailable += 1
            if read_error is None:
                read_error = 'unavailable: text_available=false with placeholder dates 2001-01-01 (locked/deleted/undecodable)'
        cur.execute('''INSERT INTO notes(note_id,title,body_text,folder,created_at,modified_at,
                       native_id,is_pinned,text_available,text_truncated,read_error)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?)''',
                    (nid, title, body, m.get('folder'), m.get('created'), m.get('modified'),
                     m.get('native_id'), int(bool(m.get('is_pinned'))),
                     int(bool(m.get('text_available'))),
                     int(bool(b.get('text_truncated'))), read_error))
    cur.execute("INSERT INTO notes_fts(notes_fts) VALUES('rebuild')")
    cur.execute('''INSERT INTO import_log(imported_at, source, row_count, note)
                   VALUES (datetime('now'), ?, 176, ?)''',
                ('notes.list pages 0+100 + notes.read per note, MacBook Pro 81fa8bcf (2026-09-30); bodies from notes.jsonl',
                 f'176 rows; {n_withheld} secret-bearing notes withheld (body NULL, reason in read_error); '
                 f'{n_unavailable} unavailable placeholders (text_available=false); '
                 'attachment glyphs kept as metadata only, attachments never fetched'))
    con.commit()
    n = cur.execute('SELECT COUNT(*) FROM notes').fetchone()[0]
    nw = cur.execute("SELECT COUNT(*) FROM notes WHERE body_text IS NULL").fetchone()[0]
    print(f'rows={n} null_body={nw} withheld={n_withheld} unavailable={n_unavailable}')
    # verify no secret text leaked: withheld bodies must be NULL
    leaked = cur.execute("SELECT note_id FROM notes WHERE note_id IN ('EC40949D-2DF2-4E35-B9BF-221BAF5A0B51','1E8A873E-B935-42E1-8AA7-1FC6761C3FFD','2EA840B1-88CE-4AB2-8767-52809986911E','D8D87B1D-FA20-4DD6-BFDF-A9A70094E5DC') AND body_text IS NOT NULL").fetchall()
    assert not leaked, f'SECRET LEAK: {leaked}'
    # verify sanitized titles contain no digits that could be key/SSN residue
    bad = cur.execute("SELECT note_id, title FROM notes WHERE note_id IN ('EC40949D-2DF2-4E35-B9BF-221BAF5A0B51','D8D87B1D-FA20-4DD6-BFDF-A9A70094E5DC') AND title NOT LIKE '[withheld%'").fetchall()
    assert not bad, f'TITLE NOT SANITIZED: {bad}'
    print('integrity:', cur.execute('PRAGMA integrity_check').fetchone()[0])
    con.close()

if __name__ == '__main__':
    main()

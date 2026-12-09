#!/usr/bin/env python3
"""Fix-up: register the two JSON story corpora as managed databases (engine 'JSON file')
and insert the 2,993 cross-tag locations that point at them, which stage 2 skipped
because JSON files are not SQLite databases. Run AFTER the main build finishes.
Idempotent (INSERT OR IGNORE)."""
import os, json, sqlite3, hashlib, datetime
from pathlib import Path

WS = Path('/home/hatch/workspace')
DB_PATH = WS / 'combined' / 'combined-2026-12-08-linked.db'
CROSS_TAGS = WS / 'your_files' / 'database-cross-tags-2026-12-02.json'

JSON_DBS = [
    ('SiteStories20261201', 'stories-board/site-stories-2026-12-01.json',
     'Site library, 1,793 records (Dec 1 2026) — dedupe reference for user stories'),
    ('SiteStoriesLPM1200', 'stories-board/site-stories-lpm1200-2026-12-02.json',
     'LPM 1,200 corpus (Dec 2 2026) — live home is dbmgmt_user_stories'),
]

def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%fZ')

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while True:
            b = f.read(1024 * 1024)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def main():
    con = sqlite3.connect(str(DB_PATH))
    con.execute('PRAGMA foreign_keys=ON')
    # 1. register the JSON corpora
    db_ids = {}
    for lname, rel, purpose in JSON_DBS:
        full = WS / rel
        size = os.path.getsize(full)
        mt = datetime.datetime.fromtimestamp(os.path.getmtime(full), datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%fZ')
        con.execute('INSERT OR IGNORE INTO dbmgmt_managed_databases '
                    '(logical_name, engine, file_path, purpose, size_bytes, table_count, status, notes) '
                    'VALUES (?,?,?,?,?,?,?,?)',
                    (lname, 'JSON file', rel, purpose, size, 1, 'Active',
                     'registered by fix-up: JSON corpus, not a SQLite DB'))
        db_id = con.execute('SELECT database_id FROM dbmgmt_managed_databases WHERE logical_name=?',
                            (lname,)).fetchone()[0]
        db_ids[rel] = db_id
        con.execute('INSERT OR IGNORE INTO dbmgmt_managed_tables '
                    '(database_id, table_name, row_count, column_count, column_list, last_verified_utc) '
                    'VALUES (?,?,?,?,?,?)',
                    (db_id, 'records', None, None, None, utcnow()))
        fsha = sha256_file(full)
        con.execute('INSERT OR IGNORE INTO dbmgmt_source_files (path, sha256, size_bytes, mtime_utc, status) '
                    'VALUES (?,?,?,?,?)', (rel, fsha, size, mt, 'Active'))
        print(f'registered {lname} -> db_id {db_id}')
    con.commit()
    # 2. insert the missing locations
    by_base = {}
    for db_id, fp in con.execute('SELECT database_id, file_path FROM dbmgmt_managed_databases'):
        by_base.setdefault(Path(fp).name, []).append(db_id)
    table_ids = {}
    for db_id, tname, tid in con.execute(
            'SELECT database_id, table_name, table_id FROM dbmgmt_managed_tables'):
        table_ids[(db_id, tname)] = tid
    ct = json.loads(CROSS_TAGS.read_text(encoding='utf-8'))
    kind_map = {'stories': 'Story', 'rooms': 'Room', 'tracks': 'Track'}
    n_ins = 0
    n_skip = 0
    for section, kind in kind_map.items():
        for stable_key, ent in ct.get(section, {}).items():
            tag = con.execute(
                'SELECT cross_tag_id FROM dbmgmt_cross_tags WHERE entity_kind=? AND stable_key=?',
                (kind, stable_key)).fetchone()
            if not tag:
                n_skip += 1
                continue
            tag_id = tag[0]
            for loc in ent.get('locations', []):
                if not loc.get('db', '').endswith('.json'):
                    continue
                cands = by_base.get(loc['db'], [])
                if not cands:
                    n_skip += 1
                    continue
                db_id = cands[0]
                tid = table_ids.get((db_id, loc.get('table', '')))
                skey = loc.get('key')
                skey = str(skey) if skey is not None else None
                cur = con.execute(
                    'INSERT OR IGNORE INTO dbmgmt_cross_tag_locations '
                    '(cross_tag_id, database_id, table_id, source_key) VALUES (?,?,?,?)',
                    (tag_id, db_id, tid, skey))
                n_ins += cur.rowcount
    con.execute('UPDATE dbmgmt_cross_tags SET location_count = '
                '(SELECT COUNT(*) FROM dbmgmt_cross_tag_locations l '
                'WHERE l.cross_tag_id = dbmgmt_cross_tags.cross_tag_id)')
    con.commit()
    n_loc = con.execute('SELECT COUNT(*) FROM dbmgmt_cross_tag_locations').fetchone()[0]
    n_tag = con.execute('SELECT COUNT(*) FROM dbmgmt_cross_tags').fetchone()[0]
    print(f'inserted {n_ins} JSON locations (skipped {n_skip}); totals: tags={n_tag} locations={n_loc}')
    con.execute('INSERT OR REPLACE INTO dbmgmt_build_stages (stage, completed_utc, detail) VALUES (?,?,?)',
                ('2b_json_locations', utcnow(), f'{n_ins} JSON locations'))
    con.commit()
    con.close()
    print('fix-up done')

if __name__ == '__main__':
    main()

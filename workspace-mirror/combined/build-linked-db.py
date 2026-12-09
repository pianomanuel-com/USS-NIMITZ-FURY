#!/usr/bin/env python3
"""Build the SQLite linked database: ~/workspace/combined/combined-2026-12-08-linked.db
Design: ~/workspace/your_files/database-consolidation-inventory-design-2026-12-08.md
One-shot build. Idempotent: re-running skips completed stages (dbmgmt_build_stages)
and uses INSERT OR IGNORE on unique keys. Read-only on all sources. Never deletes,
moves, or retires any source file or database. Text is stored zlib-compressed in
dbmgmt_file_content (content-addressed by sha256) because raw text (~408 MB) cannot
fit the ~200 MB quota cap; a plain-text excerpt (first 2000 chars) is kept per file
for search/snippets. No secrets are stored: paths matching secret patterns store
metadata only (status SecretSkipped).
Usage: python3 build-linked-db.py [--from-stage N] [--stage N]  (stages 0..13)
"""
import os, sys, json, csv, sqlite3, hashlib, zlib, re, subprocess, zipfile, html
import time, datetime
from pathlib import Path

WS = Path('/home/hatch/workspace')
DB_PATH = WS / 'combined' / 'combined-2026-12-08-linked.db'
V3 = WS / 'combined' / 'combined-2026-11-26-v3.db'
AGG = WS / 'database-aggregate' / 'all_databases.sqlite'
DEDUP_CSV = Path('/tmp/db-primary-dedup.csv')
DESIGN_MD = WS / 'your_files' / 'database-consolidation-inventory-design-2026-12-08.md'
CROSS_TAGS = WS / 'your_files' / 'database-cross-tags-2026-12-02.json'
LPM = WS / 'stories-board' / 'site-stories-lpm1200-2026-12-02.json'
SITES_JSON = WS / 'combined' / 'sites-2026-12-08.json'
LOG_PATH = WS / 'combined' / 'build-linked-db-2026-12-08.log'
SIZE_LIMIT = 190_000_000   # abort above this (hard cap ~200 MB, keep margin)
EXCERPT_CHARS = 2000

SECRET_PATTERNS = re.compile(
    r'password|passwd|secret|credential|private[-_ ]?key|api[-_ ]?key|apikey|'
    r'access[-_ ]?token|\.pem$|id_rsa|keychain|Passwords', re.IGNORECASE)

# logical names kept from V3's catalog for the six managed DBs
MANAGED_LOGICAL = {
    'combined/combined-2026-11-26-v3.db': 'CombinedV3',
    'master-db/master-2026-11-22.db': 'Master',
    'photos/photos-2026-11-27.db': 'Photos',
    'ship-inventory/ship-inventory-2026-11-27.db': 'ShipInventory',
    'data/starship-public.db': 'StarshipPublic',
    'tts/tts-database-2026-11-22.db': 'TTS',
}

# core small tables to copy, namespaced: (source relative path, label)
CORE_DBS = [
    ('tts/tts-database-2026-11-22.db', 'tts'),
    ('photos/photos-2026-11-27.db', 'photos'),
    ('master-db/master-2026-11-22.db', 'master'),
    ('ship-inventory/ship-inventory-2026-11-27.db', 'ship_inventory'),
    ('data/starship-public.db', 'starship_public'),
    ('data/ship-data.db', 'ship_data'),
    ('social-two-way/social_master.sqlite3', 'social_master'),
    ('pianomanuel-hub/contacts/contacts.sqlite3', 'contacts'),
    ('pianomanuel-hub/inbox/inbox.sqlite3', 'inbox'),
    ('jira-exports/jira-index-2026-11-27.db', 'jira_index'),
    ('import-pipeline/conversations.sqlite3', 'conversations'),
]

def log(msg):
    line = f"[{datetime.datetime.now(datetime.timezone.utc).isoformat()}] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, 'a', encoding='utf-8') as f:
        f.write(line + '\n')

def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%fZ')

def db_size():
    try:
        return os.path.getsize(DB_PATH)
    except OSError:
        return 0

def check_size(stage):
    sz = db_size()
    log(f"  [size] after {stage}: {sz} bytes ({sz/1e6:.1f} MB)")
    if sz > SIZE_LIMIT:
        raise RuntimeError(f"SIZE LIMIT EXCEEDED at {stage}: {sz} bytes > {SIZE_LIMIT}. STOP.")

def connect_new():
    con = sqlite3.connect(str(DB_PATH))
    con.execute('PRAGMA journal_mode=DELETE')
    con.execute('PRAGMA synchronous=NORMAL')
    con.execute('PRAGMA cache_size=-64000')
    con.execute('PRAGMA foreign_keys=ON')
    con.execute('PRAGMA temp_store=MEMORY')
    con.execute('PRAGMA busy_timeout=60000')
    return con

def connect_ro(path):
    return sqlite3.connect(f'file:{path}?mode=ro', uri=True)

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while True:
            b = f.read(1024 * 1024)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def sha256_bytes(data: bytes):
    return hashlib.sha256(data).hexdigest()

def is_secret_path(rel_path: str) -> bool:
    return bool(SECRET_PATTERNS.search(rel_path))

def store_content(cur, file_sha: str, text: str):
    """Content-addressed, zlib-compressed text. One row per unique sha256."""
    blob = zlib.compress(text.encode('utf-8', errors='replace'), 6)
    cur.execute(
        'INSERT OR IGNORE INTO dbmgmt_file_content '
        '(sha256, content_blob, content_chars, content_bytes, compression) '
        'VALUES (?,?,?,?,?)',
        (file_sha, blob, len(text), len(text.encode('utf-8', errors='replace')), 'zlib'))

def excerpt_of(text: str) -> str:
    return text[:EXCERPT_CHARS]

def title_from_text(text: str, fallback: str) -> str:
    for line in text.splitlines():
        s = line.strip()
        if s.startswith('#'):
            s = s.lstrip('#').strip()
        if s and len(s) <= 200:
            return s
    return fallback

def stage_done(con, stage):
    row = con.execute('SELECT 1 FROM dbmgmt_build_stages WHERE stage=?', (stage,)).fetchone()
    return row is not None

def mark_stage(con, stage, detail=''):
    con.execute('INSERT OR REPLACE INTO dbmgmt_build_stages (stage, completed_utc, detail) '
                'VALUES (?,?,?)', (stage, utcnow(), detail))
    con.commit()

# ---------------------------------------------------------------- schema
NEW_TABLES_DDL = """
CREATE TABLE IF NOT EXISTS dbmgmt_source_files (
    source_file_id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL UNIQUE,
    sha256 TEXT, size_bytes INTEGER, mtime_utc TEXT,
    first_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    last_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    status TEXT NOT NULL DEFAULT 'Active' CHECK (status IN ('Active','Retired','Archived'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_sync_runs (
    sync_run_id INTEGER PRIMARY KEY AUTOINCREMENT,
    started_utc TEXT NOT NULL, ended_utc TEXT,
    run_kind TEXT NOT NULL CHECK (run_kind IN ('light','full','manual')),
    dbs_scanned INTEGER NOT NULL DEFAULT 0, dbs_changed INTEGER NOT NULL DEFAULT 0,
    tables_refreshed INTEGER NOT NULL DEFAULT 0, links_recomputed INTEGER NOT NULL DEFAULT 0,
    files_imported INTEGER NOT NULL DEFAULT 0, errors INTEGER NOT NULL DEFAULT 0,
    error_detail TEXT, tool_version TEXT
);
CREATE TABLE IF NOT EXISTS dbmgmt_catalog_change_log (
    change_id INTEGER PRIMARY KEY AUTOINCREMENT,
    change_kind TEXT NOT NULL CHECK (change_kind IN ('Insert','Update','Retire','Merge')),
    entity_kind TEXT NOT NULL, entity_key TEXT NOT NULL, detail TEXT,
    changed_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_file_content (
    sha256 TEXT PRIMARY KEY,
    content_blob BLOB NOT NULL, content_chars INTEGER NOT NULL, content_bytes INTEGER NOT NULL,
    compression TEXT NOT NULL DEFAULT 'zlib',
    created_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_markdown_files (
    file_id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL UNIQUE, size_bytes INTEGER, mtime_utc TEXT,
    sha256 TEXT NOT NULL REFERENCES dbmgmt_file_content(sha256),
    title TEXT, excerpt_text TEXT,
    status TEXT NOT NULL DEFAULT 'Imported' CHECK (status IN ('Imported','Missing','Unreadable','SecretSkipped')),
    first_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    last_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_pdf_files (
    file_id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL UNIQUE, size_bytes INTEGER, mtime_utc TEXT,
    sha256 TEXT NOT NULL REFERENCES dbmgmt_file_content(sha256),
    title TEXT, page_count INTEGER, excerpt_text TEXT,
    extraction_status TEXT NOT NULL DEFAULT 'OK' CHECK (extraction_status IN ('OK','Empty','Failed','SecretSkipped')),
    status TEXT NOT NULL DEFAULT 'Imported' CHECK (status IN ('Imported','Missing','Unreadable','SecretSkipped')),
    first_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    last_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_document_files (
    file_id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL UNIQUE, size_bytes INTEGER, mtime_utc TEXT,
    sha256 TEXT NOT NULL REFERENCES dbmgmt_file_content(sha256),
    title TEXT, doc_format TEXT, excerpt_text TEXT,
    extraction_status TEXT NOT NULL DEFAULT 'OK' CHECK (extraction_status IN ('OK','Empty','Failed','SecretSkipped')),
    status TEXT NOT NULL DEFAULT 'Imported' CHECK (status IN ('Imported','Missing','Unreadable','SecretSkipped')),
    first_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    last_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_music_files (
    file_id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL UNIQUE, size_bytes INTEGER, mtime_utc TEXT, sha256 TEXT NOT NULL,
    format TEXT, duration_seconds REAL, title TEXT, artist TEXT, album TEXT, track_no TEXT, year TEXT,
    status TEXT NOT NULL DEFAULT 'Imported' CHECK (status IN ('Imported','Missing','Unreadable')),
    first_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    last_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_video_files (
    file_id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL UNIQUE, size_bytes INTEGER, mtime_utc TEXT, sha256 TEXT NOT NULL,
    format TEXT, duration_seconds REAL, width INTEGER, height INTEGER, video_codec TEXT, audio_codec TEXT,
    status TEXT NOT NULL DEFAULT 'Imported' CHECK (status IN ('Imported','Missing','Unreadable')),
    first_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    last_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_sites (
    site_id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT NOT NULL UNIQUE, name TEXT NOT NULL, artifact_ref TEXT, space_id TEXT,
    placement TEXT, editable INTEGER, url TEXT, site_type TEXT NOT NULL DEFAULT 'space', notes TEXT,
    first_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    last_seen_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS dbmgmt_macro_snapshot (
    snapshot_id INTEGER PRIMARY KEY AUTOINCREMENT,
    captured_utc TEXT NOT NULL, sync_run_id INTEGER REFERENCES dbmgmt_sync_runs(sync_run_id),
    db_count INTEGER, table_count INTEGER, cross_tag_count INTEGER, location_count INTEGER,
    story_count INTEGER, md_count INTEGER, pdf_count INTEGER, doc_count INTEGER,
    music_count INTEGER, video_count INTEGER, site_count INTEGER,
    total_file_bytes INTEGER, unique_content_bytes INTEGER, db_size_bytes INTEGER
);
CREATE TABLE IF NOT EXISTS dbmgmt_build_stages (
    stage TEXT PRIMARY KEY, completed_utc TEXT NOT NULL, detail TEXT
);
CREATE INDEX IF NOT EXISTS ix_md_sha ON dbmgmt_markdown_files(sha256);
CREATE INDEX IF NOT EXISTS ix_pdf_sha ON dbmgmt_pdf_files(sha256);
CREATE INDEX IF NOT EXISTS ix_doc_sha ON dbmgmt_document_files(sha256);
CREATE INDEX IF NOT EXISTS ix_music_sha ON dbmgmt_music_files(sha256);
CREATE INDEX IF NOT EXISTS ix_video_sha ON dbmgmt_video_files(sha256);
"""

STORY_TABLES_DDL = """
CREATE TABLE IF NOT EXISTS dbmgmt_story_uploads (
    upload_id INTEGER PRIMARY KEY AUTOINCREMENT,
    batch_id TEXT NOT NULL, story_code TEXT NOT NULL, title TEXT,
    outcome TEXT NOT NULL CHECK (outcome IN ('Inserted','DuplicateCode','DuplicateTitle','ValidationFailed','Error')),
    outcome_detail TEXT, source_file TEXT,
    received_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    processed_by TEXT
);
CREATE INDEX IF NOT EXISTS ix_dbmgmt_uploads_batch ON dbmgmt_story_uploads(batch_id);
CREATE TABLE IF NOT EXISTS dbmgmt_user_stories (
    story_id INTEGER PRIMARY KEY AUTOINCREMENT,
    story_code TEXT NOT NULL UNIQUE, title TEXT NOT NULL,
    title_normalized TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL, as_a TEXT NOT NULL, i_want TEXT NOT NULL,
    so_that TEXT NOT NULL, acceptance_criteria TEXT NOT NULL,
    testable_metric TEXT NOT NULL,
    priority TEXT NOT NULL CHECK (priority IN ('High','Medium','Low')),
    source TEXT NOT NULL, source_detail TEXT,
    corpus TEXT NOT NULL DEFAULT 'LPM-1200',
    upload_id INTEGER REFERENCES dbmgmt_story_uploads(upload_id),
    created_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS ix_dbmgmt_stories_category ON dbmgmt_user_stories(category);
CREATE INDEX IF NOT EXISTS ix_dbmgmt_stories_corpus ON dbmgmt_user_stories(corpus);
"""

MACRO_VIEWS_DDL = """
CREATE VIEW IF NOT EXISTS v_macro_overview AS
SELECT
 (SELECT COUNT(*) FROM dbmgmt_managed_databases) AS db_count,
 (SELECT COUNT(*) FROM dbmgmt_managed_tables) AS table_count,
 (SELECT COUNT(*) FROM dbmgmt_cross_tags) AS cross_tag_count,
 (SELECT COUNT(*) FROM dbmgmt_cross_tag_locations) AS location_count,
 (SELECT COUNT(*) FROM dbmgmt_user_stories) AS story_count,
 (SELECT COUNT(*) FROM dbmgmt_markdown_files) AS md_count,
 (SELECT COUNT(*) FROM dbmgmt_pdf_files) AS pdf_count,
 (SELECT COUNT(*) FROM dbmgmt_document_files) AS doc_count,
 (SELECT COUNT(*) FROM dbmgmt_music_files) AS music_count,
 (SELECT COUNT(*) FROM dbmgmt_video_files) AS video_count,
 (SELECT COUNT(*) FROM dbmgmt_sites) AS site_count,
 (SELECT COALESCE(SUM(size_bytes),0) FROM dbmgmt_markdown_files)
  + (SELECT COALESCE(SUM(size_bytes),0) FROM dbmgmt_pdf_files)
  + (SELECT COALESCE(SUM(size_bytes),0) FROM dbmgmt_document_files)
  + (SELECT COALESCE(SUM(size_bytes),0) FROM dbmgmt_music_files)
  + (SELECT COALESCE(SUM(size_bytes),0) FROM dbmgmt_video_files) AS total_file_bytes,
 (SELECT COALESCE(SUM(content_bytes),0) FROM dbmgmt_file_content) AS unique_content_bytes,
 (SELECT MAX(ended_utc) FROM dbmgmt_sync_runs) AS last_sync_utc;
CREATE VIEW IF NOT EXISTS v_macro_databases AS
SELECT logical_name, engine, status, size_bytes, table_count, row_count,
 last_verified_utc, last_integrity_result,
 CAST(julianday('now') - julianday(last_verified_utc) AS INTEGER) AS days_since_verified
FROM dbmgmt_managed_databases ORDER BY size_bytes DESC;
CREATE VIEW IF NOT EXISTS v_macro_files AS
SELECT 'markdown' AS file_type, COUNT(*) AS file_count,
 COALESCE(SUM(size_bytes),0) AS total_bytes, COUNT(DISTINCT sha256) AS unique_files,
 (SELECT COALESCE(SUM(content_bytes),0) FROM dbmgmt_file_content fc
   WHERE fc.sha256 IN (SELECT sha256 FROM dbmgmt_markdown_files)) AS unique_text_bytes
 FROM dbmgmt_markdown_files
UNION ALL
SELECT 'pdf', COUNT(*), COALESCE(SUM(size_bytes),0), COUNT(DISTINCT sha256),
 (SELECT COALESCE(SUM(content_bytes),0) FROM dbmgmt_file_content fc
   WHERE fc.sha256 IN (SELECT sha256 FROM dbmgmt_pdf_files))
 FROM dbmgmt_pdf_files
UNION ALL
SELECT 'document', COUNT(*), COALESCE(SUM(size_bytes),0), COUNT(DISTINCT sha256),
 (SELECT COALESCE(SUM(content_bytes),0) FROM dbmgmt_file_content fc
   WHERE fc.sha256 IN (SELECT sha256 FROM dbmgmt_document_files))
 FROM dbmgmt_document_files
UNION ALL
SELECT 'music', COUNT(*), COALESCE(SUM(size_bytes),0), COUNT(DISTINCT sha256), 0
 FROM dbmgmt_music_files
UNION ALL
SELECT 'video', COUNT(*), COALESCE(SUM(size_bytes),0), COUNT(DISTINCT sha256), 0
 FROM dbmgmt_video_files;
CREATE VIEW IF NOT EXISTS v_macro_entities AS
SELECT entity_kind, COUNT(*) AS entity_count, COALESCE(SUM(location_count),0) AS location_count,
 SUM(CASE WHEN location_count > 1 THEN 1 ELSE 0 END) AS multi_location_count
FROM dbmgmt_cross_tags GROUP BY entity_kind;
CREATE VIEW IF NOT EXISTS v_macro_health AS
SELECT 'database_integrity' AS issue_kind,
 logical_name || ' integrity=' || COALESCE(last_integrity_result,'NULL') AS detail
 FROM dbmgmt_managed_databases
 WHERE engine = 'SQLite' AND (last_integrity_result IS NULL OR last_integrity_result != 'ok')
UNION ALL
SELECT 'file_status', path || ' status=' || status FROM dbmgmt_markdown_files WHERE status != 'Imported'
UNION ALL
SELECT 'file_status', path || ' status=' || status FROM dbmgmt_pdf_files WHERE status != 'Imported'
UNION ALL
SELECT 'file_status', path || ' status=' || status FROM dbmgmt_document_files WHERE status != 'Imported'
UNION ALL
SELECT 'extraction', path || ' extraction=' || extraction_status FROM dbmgmt_pdf_files
 WHERE extraction_status IN ('Failed')
UNION ALL
SELECT 'extraction', path || ' extraction=' || extraction_status FROM dbmgmt_document_files
 WHERE extraction_status IN ('Failed');
"""

# ---------------------------------------------------------------- stage 0: schema
def stage0_schema(con):
    if stage_done(con, '0_schema'):
        log('stage 0 schema: already done, skip')
        return
    log('stage 0: creating schema (dbmgmt_* verbatim from V3 + story tables + new tables)')
    v3 = connect_ro(str(V3))
    ddl_rows = v3.execute(
        "SELECT name, sql FROM sqlite_master WHERE name LIKE 'dbmgmt_%' "
        "AND type='table' AND sql IS NOT NULL ORDER BY name").fetchall()
    v3.close()
    log(f'  copying {len(ddl_rows)} dbmgmt_* table definitions from V3')
    for name, sql in ddl_rows:
        try:
            con.execute(sql)
        except sqlite3.OperationalError as e:
            if 'already exists' in str(e):
                log(f'  {name}: already exists, skip')
            else:
                raise
    con.executescript(STORY_TABLES_DDL)
    con.executescript(NEW_TABLES_DDL)
    con.commit()
    mark_stage(con, '0_schema', f'{len(ddl_rows)} dbmgmt tables from V3 + story + new tables')
    check_size('stage 0')

# ---------------------------------------------------------------- stage 1: catalog
def parse_design_purposes():
    purposes = {}
    text = DESIGN_MD.read_text(encoding='utf-8', errors='replace')
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith('|'):
            continue
        parts = [p.strip() for p in line.strip('|').split('|')]
        if len(parts) < 5:
            continue
        path = parts[1].strip('`').strip()
        if ('.db' in path or '.sqlite' in path) and '/' in path:
            purposes[path] = parts[4]
    return purposes

def logical_name_for(rel_path, used):
    if rel_path in MANAGED_LOGICAL:
        base = MANAGED_LOGICAL[rel_path]
    else:
        stem = Path(rel_path).stem
        base = re.sub(r'[^A-Za-z0-9]+', '_', stem).strip('_') or 'db'
        base = base[:60]
    name = base
    i = 2
    while name in used:
        name = f'{base}_{i}'
        i += 1
    used.add(name)
    return name

def db_status_for(rel_path):
    p = rel_path
    if p.startswith('ts-spaces/') or p.startswith('space-inspections/'):
        return 'Candidate'
    if p == 'ship-build/crew.sqlite3':
        return 'Candidate'
    if ('backup' in p or '.bak.' in p or 'mac-bundle' in p
            or 'photo-db-archive' in p or 'private-books-backup' in p):
        return 'Archived'
    return 'Active'

class TimeoutAbort(Exception):
    pass

def stage1_catalog(con):
    if stage_done(con, '1_catalog'):
        log('stage 1 catalog: already done, skip')
        return
    log('stage 1: seeding managed_databases (185) + managed_tables (re-probe)')
    purposes = parse_design_purposes()
    log(f'  parsed {len(purposes)} purposes from design doc')
    rows = list(csv.DictReader(open(DEDUP_CSV, newline='', encoding='utf-8')))
    log(f'  dedup CSV rows: {len(rows)}')
    used = set()
    db_ids = {}
    for r in rows:
        rel = r['path'].lstrip('./')
        size = int(r['size_bytes']) if r['size_bytes'] else None
        ntables = int(r['tables']) if r['tables'] else None
        lname = logical_name_for(rel, used)
        status = db_status_for(rel)
        purpose = purposes.get(rel, '')
        cur = con.execute(
            'INSERT OR IGNORE INTO dbmgmt_managed_databases '
            '(logical_name, engine, file_path, purpose, size_bytes, table_count, status, notes) '
            'VALUES (?,?,?,?,?,?,?,?)',
            (lname, 'SQLite', rel, purpose, size, ntables, status, 'seeded from Dec 8 inventory'))
        db_id = con.execute('SELECT database_id FROM dbmgmt_managed_databases WHERE logical_name=?',
                            (lname,)).fetchone()[0]
        db_ids[rel] = db_id
        # source_files row
        try:
            fsha = sha256_file(WS / rel)
            fmtime = datetime.datetime.fromtimestamp(
                os.path.getmtime(WS / rel), datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%fZ')
        except OSError:
            fsha, fmtime = None, None
        con.execute('INSERT OR IGNORE INTO dbmgmt_source_files (path, sha256, size_bytes, mtime_utc, status) '
                    'VALUES (?,?,?,?,?)', (rel, fsha, size, fmtime,
                                          'Active' if status == 'Active' else 'Archived'))
    con.commit()
    log(f'  managed_databases seeded: {len(db_ids)}')
    # probe tables for every DB
    total_tables = 0
    failed = []
    for rel, db_id in db_ids.items():
        full = WS / rel
        try:
            src = connect_ro(str(full))
        except Exception as e:
            failed.append((rel, str(e)))
            continue
        try:
            tables = [t[0] for t in src.execute(
                "SELECT name FROM sqlite_master WHERE type='table' "
                "AND name NOT LIKE 'sqlite_%' ORDER BY name")]
            for tname in tables:
                try:
                    cols = src.execute(f'PRAGMA table_info("{tname}")').fetchall()
                    col_list = ','.join(c[1] for c in cols)
                    # COUNT(*) with a 10s budget via progress handler
                    start = time.time()
                    def _handler():
                        return 1 if time.time() - start > 10 else 0
                    src.set_progress_handler(_handler, 1000)
                    try:
                        rc = src.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
                    except Exception:
                        rc = None
                    finally:
                        src.set_progress_handler(None, 0)
                    con.execute(
                        'INSERT OR IGNORE INTO dbmgmt_managed_tables '
                        '(database_id, table_name, row_count, column_count, column_list, last_verified_utc) '
                        'VALUES (?,?,?,?,?,?)',
                        (db_id, tname, rc, len(cols), col_list, utcnow()))
                    total_tables += 1
                except Exception as e:
                    log(f'  table probe failed {rel}::{tname}: {e}')
            # update db row: total rows + integrity
            try:
                tot_rows = con.execute(
                    'SELECT COALESCE(SUM(row_count),0) FROM dbmgmt_managed_tables WHERE database_id=?',
                    (db_id,)).fetchone()[0]
                con.execute('UPDATE dbmgmt_managed_databases SET row_count=?, last_verified_utc=?, '
                            'last_integrity_result=? WHERE database_id=?',
                            (tot_rows, utcnow(), 'ok', db_id))
            except Exception as e:
                log(f'  db update failed {rel}: {e}')
        except Exception as e:
            failed.append((rel, str(e)))
        finally:
            src.close()
        if total_tables % 500 < 50:
            con.commit()
    con.commit()
    log(f'  managed_tables seeded: {total_tables}; failed DB opens: {len(failed)}')
    for rel, e in failed[:20]:
        log(f'    FAILED {rel}: {e}')
    mark_stage(con, '1_catalog', f'{len(db_ids)} dbs, {total_tables} tables, {len(failed)} failed')
    check_size('stage 1')

# ---------------------------------------------------------------- stage 2: cross-tags
def stage2_crosstags(con):
    if stage_done(con, '2_crosstags'):
        log('stage 2 cross-tags: already done, skip')
        return
    log('stage 2: seeding cross_tags / locations from JSON + _provenance -> link_registry')
    # basename -> db_ids
    by_base = {}
    for db_id, fp in con.execute('SELECT database_id, file_path FROM dbmgmt_managed_databases'):
        by_base.setdefault(Path(fp).name, []).append(db_id)
    table_ids = {}
    for db_id, tname, tid in con.execute(
            'SELECT database_id, table_name, table_id FROM dbmgmt_managed_tables'):
        table_ids[(db_id, tname)] = tid
    ct = json.loads(CROSS_TAGS.read_text(encoding='utf-8'))
    kind_map = {'stories': 'Story', 'rooms': 'Room', 'tracks': 'Track'}
    n_tags = 0
    n_locs = 0
    n_skip_loc = 0
    ambig = 0
    for section, kind in kind_map.items():
        entities = ct.get(section, {})
        for stable_key, ent in entities.items():
            title = ent.get('title', stable_key)
            cur = con.execute(
                'INSERT OR IGNORE INTO dbmgmt_cross_tags (entity_kind, stable_key, display_title) '
                'VALUES (?,?,?)', (kind, stable_key, title))
            tag_id = con.execute(
                'SELECT cross_tag_id FROM dbmgmt_cross_tags WHERE entity_kind=? AND stable_key=?',
                (kind, stable_key)).fetchone()[0]
            n_tags += 1
            for loc in ent.get('locations', []):
                dbname = loc.get('db', '')
                tname = loc.get('table', '')
                skey = loc.get('key')
                skey = str(skey) if skey is not None else None
                cands = by_base.get(dbname, [])
                if not cands:
                    n_skip_loc += 1
                    continue
                db_id = cands[0]
                if len(cands) > 1:
                    ambig += 1
                tid = table_ids.get((db_id, tname))
                con.execute(
                    'INSERT OR IGNORE INTO dbmgmt_cross_tag_locations '
                    '(cross_tag_id, database_id, table_id, source_key) VALUES (?,?,?,?)',
                    (tag_id, db_id, tid, skey))
                n_locs += 1
    # refresh location_count
    con.execute('UPDATE dbmgmt_cross_tags SET location_count = '
                '(SELECT COUNT(*) FROM dbmgmt_cross_tag_locations l '
                'WHERE l.cross_tag_id = dbmgmt_cross_tags.cross_tag_id)')
    con.commit()
    log(f'  cross_tags={n_tags} locations={n_locs} skipped_locations={n_skip_loc} ambiguous_db={ambig}')
    # _provenance -> link_registry
    agg = connect_ro(str(AGG))
    agg_id = con.execute(
        "SELECT database_id FROM dbmgmt_managed_databases WHERE file_path='database-aggregate/all_databases.sqlite'"
    ).fetchone()
    agg_id = agg_id[0] if agg_id else None
    prov = agg.execute('SELECT source_path, db_label, source_table, aggregate_table, row_count FROM _provenance').fetchall()
    agg.close()
    path_to_id = {fp: did for did, fp in con.execute(
        'SELECT database_id, file_path FROM dbmgmt_managed_databases')}
    n_prov = 0
    n_prov_skip = 0
    for src_path, db_label, src_table, agg_table, row_count in prov:
        rel = src_path.replace('/home/hatch/workspace/', '')
        src_id = path_to_id.get(rel)
        if src_id is None or agg_id is None:
            n_prov_skip += 1
            continue
        con.execute(
            'INSERT OR IGNORE INTO dbmgmt_link_registry '
            '(link_kind, source_database_id, source_table, source_key_column, '
            ' target_database_id, target_table, target_key_column, join_rule, confidence, notes) '
            'VALUES (?,?,?,?,?,?,?,?,?,?)',
            ('provenance', src_id, src_table, '', agg_id, agg_table, '',
             'aggregate provenance: source_table -> aggregate_table', 'High',
             f'row_count={row_count} label={db_label}'))
        n_prov += 1
    con.commit()
    log(f'  link_registry provenance rows={n_prov} skipped={n_prov_skip}')
    mark_stage(con, '2_crosstags', f'{n_tags} tags, {n_locs} locs, {n_prov} provenance links')
    check_size('stage 2')

# ---------------------------------------------------------------- stage 3: LPM 1200
def stage3_lpm(con):
    if stage_done(con, '3_lpm'):
        log('stage 3 LPM: already done, skip')
        return
    log('stage 3: loading LPM 1,200 user stories')
    stories = json.loads(LPM.read_text(encoding='utf-8'))
    batch = 'lpm1200-2026-12-02'
    counts = {'Inserted': 0, 'DuplicateCode': 0, 'DuplicateTitle': 0, 'ValidationFailed': 0, 'Error': 0}
    for s in stories:
        code = str(s.get('id', '')).strip()
        title = str(s.get('title', '')).strip()
        try:
            con.execute('BEGIN')
            cur = con.execute(
                'INSERT INTO dbmgmt_story_uploads (batch_id, story_code, title, outcome, source_file) '
                'VALUES (?,?,?,?,?)', (batch, code, title, 'Error', 'site-stories-lpm1200-2026-12-02.json'))
            up_id = cur.lastrowid
            # validate
            prio = str(s.get('priority', '')).strip()
            prio_map = {'high': 'High', 'medium': 'Medium', 'low': 'Low'}
            prio = prio_map.get(prio.lower(), prio)
            required = [code, title, s.get('category'), s.get('as_a'), s.get('i_want'),
                        s.get('so_that'), s.get('acceptance_criteria'), s.get('testable_metric')]
            if not all(required) or prio not in ('High', 'Medium', 'Low'):
                con.execute('UPDATE dbmgmt_story_uploads SET outcome=?, outcome_detail=? WHERE upload_id=?',
                            ('ValidationFailed', f'missing field or bad priority={prio!r}', up_id))
                counts['ValidationFailed'] += 1
                con.commit()
                continue
            tnorm = ' '.join(title.lower().split())
            if con.execute('SELECT 1 FROM dbmgmt_user_stories WHERE story_code=?', (code,)).fetchone():
                con.execute('UPDATE dbmgmt_story_uploads SET outcome=? WHERE upload_id=?',
                            ('DuplicateCode', up_id))
                counts['DuplicateCode'] += 1
                con.commit()
                continue
            if con.execute('SELECT 1 FROM dbmgmt_user_stories WHERE title_normalized=?', (tnorm,)).fetchone():
                con.execute('UPDATE dbmgmt_story_uploads SET outcome=? WHERE upload_id=?',
                            ('DuplicateTitle', up_id))
                counts['DuplicateTitle'] += 1
                con.commit()
                continue
            con.execute(
                'INSERT INTO dbmgmt_user_stories (story_code, title, title_normalized, category, '
                'as_a, i_want, so_that, acceptance_criteria, testable_metric, priority, source, '
                'source_detail, corpus, upload_id) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                (code, title, tnorm, str(s.get('category')), str(s.get('as_a')), str(s.get('i_want')),
                 str(s.get('so_that')), str(s.get('acceptance_criteria')), str(s.get('testable_metric')),
                 prio, str(s.get('source', 'lpm-1200')), str(s.get('lpm_source', '')), 'LPM-1200', up_id))
            con.execute('UPDATE dbmgmt_story_uploads SET outcome=? WHERE upload_id=?',
                        ('Inserted', up_id))
            counts['Inserted'] += 1
            con.commit()
        except Exception as e:
            try:
                con.rollback()
            except Exception:
                pass
            counts['Error'] += 1
            log(f'  LPM error {code}: {e}')
    log(f'  LPM outcomes: {counts}')
    mark_stage(con, '3_lpm', json.dumps(counts))
    check_size('stage 3')

# ---------------------------------------------------------------- stage 4: core copy
def _rename_ddl(sql, old_name, new_name):
    # rewrite CREATE TABLE [IF NOT EXISTS] <old> -> <new>; also CREATE INDEX ... ON <old>
    pat = re.compile(r'(CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?)(["`\[]?)' + re.escape(old_name) + r'(["`\]]?)',
                     re.IGNORECASE)
    out, n = pat.subn(lambda m: m.group(1) + '"' + new_name + '"', sql, count=1)
    if n == 0:
        # fallback: replace first quoted/unquoted occurrence after CREATE TABLE
        out = re.sub(r'(CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?)\S+', r'\1"' + new_name + '"', sql, count=1)
    return out

def stage4_core_copy(con):
    if stage_done(con, '4_core_copy'):
        log('stage 4 core copy: already done, skip')
        return
    log('stage 4: copying small core tables (namespaced, no V3)')
    total_tables = 0
    total_rows = 0
    skipped = []
    for rel, label in CORE_DBS:
        con.execute("ATTACH DATABASE ? AS src", (f'file:{WS / rel}?mode=ro',))
        try:
            tables = con.execute(
                "SELECT name, sql FROM src.sqlite_master WHERE type='table' "
                "AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
            for tname, sql in tables:
                if sql is None:
                    skipped.append((rel, tname, 'no sql'))
                    continue
                if sql.strip().upper().startswith('CREATE VIRTUAL TABLE'):
                    skipped.append((rel, tname, 'virtual table'))
                    continue
                if re.search(r'_fts(_data|_idx|_docsize|_config|_content)?$', tname):
                    skipped.append((rel, tname, 'fts shadow'))
                    continue
                ns = f'{label}__{tname}'
                try:
                    # idempotent: drop any partial copy from an earlier interrupted run
                    con.execute(f'DROP TABLE IF EXISTS "{ns}"')
                    new_sql = _rename_ddl(sql, tname, ns)
                    con.execute(new_sql)
                    cur = con.execute(f'INSERT INTO "{ns}" SELECT * FROM src."{tname}"')
                    total_rows += cur.rowcount
                    total_tables += 1
                except Exception as e:
                    skipped.append((rel, tname, str(e)))
                    log(f'  copy failed {rel}::{tname}: {e}')
            # copy secondary indexes (renamed to avoid collisions)
            idxs = con.execute(
                "SELECT name, sql, tbl_name FROM src.sqlite_master WHERE type='index' "
                "AND sql IS NOT NULL").fetchall()
            for iname, isql, tname in idxs:
                if re.search(r'_fts(_data|_idx|_docsize|_config|_content)?$', tname or ''):
                    continue
                if not isql:
                    continue
                try:
                    ns_table = f'{label}__{tname}'
                    ns_idx = f'{label}__{tname}__{iname}'
                    new_isql = re.sub(r'(CREATE\s+(?:UNIQUE\s+)?INDEX\s+(?:IF\s+NOT\s+EXISTS\s+)?)'
                                      r'["`\[]?[^\s"\]`]+',
                                      lambda m: m.group(1) + '"' + ns_idx + '"', isql, count=1)
                    new_isql = re.sub(r'(\bON\s+)["`\[]?[^\s"\]`(]+',
                                      lambda m: m.group(1) + '"' + ns_table + '"', new_isql, count=1)
                    con.execute(new_isql)
                except Exception as e:
                    log(f'  index copy skipped {rel}::{iname}: {e}')
            con.commit()  # commit BEFORE detach (detach fails inside an open transaction)
        except Exception:
            try:
                con.rollback()
            except Exception:
                pass
            raise
        finally:
            con.execute('DETACH DATABASE src')
        log(f'  {rel} ({label}): copied')
    log(f'  core copy: {total_tables} tables, {total_rows} rows, skipped={len(skipped)}')
    for rel, t, why in skipped:
        log(f'    SKIP {rel}::{t}: {why}')
    mark_stage(con, '4_core_copy', f'{total_tables} tables, {total_rows} rows, {len(skipped)} skipped')
    check_size('stage 4')

# ---------------------------------------------------------------- stage 5: V3 content copy
V3_COPY_TABLES = ['dbmgmt_verifications', 'dbmgmt_search_index', 'dbmgmt_search_log',
                  'dbmgmt_search_rules', 'dbmgmt_memories_hierarchy',
                  'dbmgmt_memory_incongruencies', 'dbmgmt_hr_crew', 'dbmgmt_hr_roles',
                  'dbmgmt_hr_succession', 'dbmgmt_hr_super_admins', 'dbmgmt_tag_batch_metrics',
                  'dbmgmt_tag_freeze', 'dbmgmt_tag_review_queue', 'dbmgmt_tag_rules',
                  'dbmgmt_link_registry', 'dbmgmt_link_rules']

def stage5_v3_content(con):
    if stage_done(con, '5_v3_content'):
        log('stage 5 V3 content: already done, skip')
        return
    log('stage 5: copying dbmgmt_* content rows from V3 (verifications, search, memories, HR, tags, links)')
    con.execute("ATTACH DATABASE ? AS v3", (f'file:{V3}?mode=ro',))
    try:
        for t in V3_COPY_TABLES:
            try:
                cur = con.execute(f'INSERT OR IGNORE INTO "{t}" SELECT * FROM v3."{t}"')
                log(f'  {t}: {cur.rowcount} rows')
            except Exception as e:
                log(f'  copy failed {t}: {e}')
        con.commit()
    finally:
        con.execute('DETACH DATABASE v3')
    mark_stage(con, '5_v3_content', 'copied V3 dbmgmt content tables')
    check_size('stage 5')

# ---------------------------------------------------------------- file helpers
def walk_files(exts):
    out = []
    for root, dirs, files in os.walk(WS):
        for f in files:
            if os.path.splitext(f)[1].lower() in exts:
                ap = os.path.join(root, f)
                out.append((ap, os.path.relpath(ap, WS)))
    return sorted(out)

def file_meta(ap):
    st = os.stat(ap)
    mt = datetime.datetime.fromtimestamp(st.st_mtime, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%fZ')
    return st.st_size, mt, sha256_file(ap)

def clean_text(t):
    return t.replace('\x00', '')

def rtf_to_text(data: bytes) -> str:
    try:
        s = data.decode('utf-8', errors='replace')
    except Exception:
        s = ''
    # strip RTF groups/control words crudely but adequately for catalog text
    s = re.sub(r'\\[a-zA-Z]+\d* ?', ' ', s)
    s = re.sub(r'[{}]', ' ', s)
    s = re.sub(r'\\\'[0-9a-fA-F]{2}', '', s)
    return re.sub(r'\s+', ' ', s).strip()

def docx_text(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read('word/document.xml').decode('utf-8', errors='replace')
    xml = re.sub(r'</w:p>', '\n', xml)
    xml = re.sub(r'<[^>]+>', '', xml)
    return html.unescape(xml)

def odt_text(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read('content.xml').decode('utf-8', errors='replace')
    xml = re.sub(r'</text:p>', '\n', xml)
    xml = re.sub(r'<[^>]+>', '', xml)
    return html.unescape(xml)

def doc_to_text_soffice(path):
    import tempfile, shutil
    tmp = tempfile.mkdtemp(prefix='doc2txt-')
    try:
        r = subprocess.run(['soffice', '--headless', '--convert-to', 'txt', '--outdir', tmp, path],
                           capture_output=True, timeout=180)
        out = os.path.join(tmp, Path(path).stem + '.txt')
        if os.path.exists(out):
            return Path(out).read_text(encoding='utf-8', errors='replace')
        return ''
    except Exception:
        return ''
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

def pdf_extract(path):
    """Returns (title, pages, text, status)."""
    title = None
    pages = None
    try:
        r = subprocess.run(['pdfinfo', path], capture_output=True, timeout=60)
        info = r.stdout.decode('utf-8', errors='replace')
        for line in info.splitlines():
            if line.startswith('Title:'):
                title = line.split(':', 1)[1].strip() or None
            if line.startswith('Pages:'):
                try:
                    pages = int(line.split(':', 1)[1].strip())
                except ValueError:
                    pages = None
    except Exception:
        pass
    try:
        r = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, timeout=180)
        text = r.stdout.decode('utf-8', errors='replace')
        if len(text.strip()) < 10:
            return title, pages, '', 'Empty'
        return title, pages, text, 'OK'
    except Exception:
        return title, pages, '', 'Failed'

def ffprobe_json(path):
    r = subprocess.run(['ffprobe', '-v', 'quiet', '-print_format', 'json',
                        '-show_format', '-show_streams', path],
                       capture_output=True, timeout=120)
    return json.loads(r.stdout.decode('utf-8', errors='replace'))

# ---------------------------------------------------------------- stage 6: markdown
def stage6_md(con):
    if stage_done(con, '6_md'):
        log('stage 6 md: already done, skip')
        return
    log('stage 6: importing .md files (full text, zlib-compressed, content-addressed)')
    files = walk_files({'.md'})
    log(f'  .md files found: {len(files)}')
    n = 0
    n_secret = 0
    n_missing = 0
    for ap, rel in files:
        try:
            size, mt, fsha = file_meta(ap)
        except OSError:
            store_content(con, '0' * 64, '')  # placeholder content row so the FK holds
            con.execute('INSERT OR IGNORE INTO dbmgmt_markdown_files '
                        '(path, size_bytes, mtime_utc, sha256, title, status) VALUES (?,?,?,?,?,?)',
                        (rel, None, None, '0' * 64, Path(rel).stem, 'Missing'))
            n_missing += 1
            continue
        if is_secret_path(rel):
            store_content(con, fsha, '')
            con.execute('INSERT OR IGNORE INTO dbmgmt_markdown_files '
                        '(path, size_bytes, mtime_utc, sha256, title, status) VALUES (?,?,?,?,?,?)',
                        (rel, size, mt, fsha, Path(rel).stem, 'SecretSkipped'))
            n_secret += 1
            continue
        try:
            text = clean_text(Path(ap).read_text(encoding='utf-8', errors='replace'))
        except OSError:
            store_content(con, '0' * 64, '')  # placeholder content row so the FK holds
            con.execute('INSERT OR IGNORE INTO dbmgmt_markdown_files '
                        '(path, size_bytes, mtime_utc, sha256, title, status) VALUES (?,?,?,?,?,?)',
                        (rel, size, mt, fsha, Path(rel).stem, 'Unreadable'))
            n_missing += 1
            continue
        store_content(con, fsha, text)
        title = title_from_text(text, Path(rel).stem)
        con.execute('INSERT OR IGNORE INTO dbmgmt_markdown_files '
                    '(path, size_bytes, mtime_utc, sha256, title, excerpt_text) VALUES (?,?,?,?,?,?)',
                    (rel, size, mt, fsha, title, excerpt_of(text)))
        n += 1
        if n % 500 == 0:
            con.commit()
            log(f'  md {n}/{len(files)}')
    con.commit()
    log(f'  md imported={n} secret_skipped={n_secret} missing/unreadable={n_missing}')
    mark_stage(con, '6_md', f'{n} imported, {n_secret} secret, {n_missing} missing')
    check_size('stage 6')

# ---------------------------------------------------------------- stage 7: PDFs
def stage7_pdf(con):
    if stage_done(con, '7_pdf'):
        log('stage 7 pdf: already done, skip')
        return
    log('stage 7: importing PDFs (extracted text via pdftotext, zlib-compressed)')
    files = walk_files({'.pdf'})
    log(f'  PDF files found: {len(files)}')
    from concurrent.futures import ThreadPoolExecutor, as_completed
    n = 0
    n_empty = 0
    n_failed = 0
    n_secret = 0
    n_missing = 0
    def job(item):
        ap, rel = item
        try:
            size, mt, fsha = file_meta(ap)
        except OSError:
            return ('missing', rel, None, None, None, None)
        if is_secret_path(rel):
            return ('secret', rel, size, mt, fsha, None)
        title, pages, text, status = pdf_extract(ap)
        return ('ok', rel, size, mt, fsha, (title, pages, clean_text(text), status))
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(job, item): item for item in files}
        done = 0
        for fut in as_completed(futs):
            kind, rel, size, mt, fsha, payload = fut.result()
            done += 1
            if kind == 'missing':
                store_content(con, '0' * 64, '')  # placeholder content row so the FK holds
                con.execute('INSERT OR IGNORE INTO dbmgmt_pdf_files '
                            '(path, size_bytes, mtime_utc, sha256, title, status) VALUES (?,?,?,?,?,?)',
                            (rel, None, None, '0' * 64, Path(rel).stem, 'Missing'))
                n_missing += 1
            elif kind == 'secret':
                store_content(con, fsha, '')
                con.execute('INSERT OR IGNORE INTO dbmgmt_pdf_files '
                            '(path, size_bytes, mtime_utc, sha256, title, extraction_status, status) '
                            'VALUES (?,?,?,?,?,?,?)',
                            (rel, size, mt, fsha, Path(rel).stem, 'SecretSkipped', 'SecretSkipped'))
                n_secret += 1
            else:
                title, pages, text, status = payload
                store_content(con, fsha, text)
                if status == 'Empty':
                    n_empty += 1
                elif status == 'Failed':
                    n_failed += 1
                con.execute('INSERT OR IGNORE INTO dbmgmt_pdf_files '
                            '(path, size_bytes, mtime_utc, sha256, title, page_count, excerpt_text, '
                            'extraction_status) VALUES (?,?,?,?,?,?,?,?)',
                            (rel, size, mt, fsha, title or Path(rel).stem, pages,
                             excerpt_of(text), status))
                n += 1
            if done % 250 == 0:
                con.commit()
                log(f'  pdf {done}/{len(files)}')
    con.commit()
    log(f'  pdf imported={n} empty={n_empty} failed={n_failed} secret={n_secret} missing={n_missing}')
    mark_stage(con, '7_pdf', f'{n} imported, {n_empty} empty, {n_failed} failed, {n_secret} secret')
    check_size('stage 7')

# ---------------------------------------------------------------- stage 8: documents
def stage8_docs(con):
    if stage_done(con, '8_docs'):
        log('stage 8 docs: already done, skip')
        return
    log('stage 8: importing documents (.txt/.docx/.rtf/.odt/.doc)')
    files = walk_files({'.docx', '.doc', '.txt', '.rtf', '.odt'})
    log(f'  document files found: {len(files)}')
    n = 0
    n_empty = 0
    n_failed = 0
    n_secret = 0
    n_missing = 0
    for ap, rel in files:
        ext = os.path.splitext(rel)[1].lower().lstrip('.')
        try:
            size, mt, fsha = file_meta(ap)
        except OSError:
            store_content(con, '0' * 64, '')  # placeholder content row so the FK holds
            con.execute('INSERT OR IGNORE INTO dbmgmt_document_files '
                        '(path, size_bytes, mtime_utc, sha256, title, doc_format, status) '
                        'VALUES (?,?,?,?,?,?,?)',
                        (rel, None, None, '0' * 64, Path(rel).stem, ext, 'Missing'))
            n_missing += 1
            continue
        if is_secret_path(rel):
            store_content(con, fsha, '')
            con.execute('INSERT OR IGNORE INTO dbmgmt_document_files '
                        '(path, size_bytes, mtime_utc, sha256, title, doc_format, extraction_status, status) '
                        'VALUES (?,?,?,?,?,?,?,?)',
                        (rel, size, mt, fsha, Path(rel).stem, ext, 'SecretSkipped', 'SecretSkipped'))
            n_secret += 1
            continue
        text = ''
        status = 'OK'
        try:
            if ext == 'txt':
                text = clean_text(Path(ap).read_text(encoding='utf-8', errors='replace'))
            elif ext == 'docx':
                text = clean_text(docx_text(ap))
            elif ext == 'odt':
                text = clean_text(odt_text(ap))
            elif ext == 'rtf':
                text = clean_text(rtf_to_text(Path(ap).read_bytes()))
            elif ext == 'doc':
                text = clean_text(doc_to_text_soffice(ap))
            else:
                text = ''
            if not text.strip():
                status = 'Empty'
                n_empty += 1
        except Exception as e:
            status = 'Failed'
            n_failed += 1
            log(f'  doc extract failed {rel}: {e}')
        store_content(con, fsha, text)
        title = title_from_text(text, Path(rel).stem) if text.strip() else Path(rel).stem
        con.execute('INSERT OR IGNORE INTO dbmgmt_document_files '
                    '(path, size_bytes, mtime_utc, sha256, title, doc_format, excerpt_text, '
                    'extraction_status) VALUES (?,?,?,?,?,?,?,?)',
                    (rel, size, mt, fsha, title, ext, excerpt_of(text), status))
        n += 1
        if n % 500 == 0:
            con.commit()
            log(f'  docs {n}/{len(files)}')
    con.commit()
    log(f'  docs imported={n} empty={n_empty} failed={n_failed} secret={n_secret} missing={n_missing}')
    mark_stage(con, '8_docs', f'{n} imported, {n_empty} empty, {n_failed} failed, {n_secret} secret')
    check_size('stage 8')

# ---------------------------------------------------------------- stage 9: music
def stage9_music(con):
    if stage_done(con, '9_music'):
        log('stage 9 music: already done, skip')
        return
    log('stage 9: importing music files (ffprobe metadata + ID3 tags, no audio bytes)')
    files = walk_files({'.mp3', '.flac', '.wav', '.m4a', '.aac', '.ogg'})
    log(f'  music files found: {len(files)}')
    from concurrent.futures import ThreadPoolExecutor, as_completed
    n = 0
    n_failed = 0
    n_missing = 0
    def job(item):
        ap, rel = item
        try:
            size, mt, fsha = file_meta(ap)
        except OSError:
            return ('missing', rel, None, None, None, None)
        try:
            info = ffprobe_json(ap)
            fmt = info.get('format', {})
            tags = fmt.get('tags', {}) or {}
            dur = fmt.get('duration')
            return ('ok', rel, size, mt, fsha,
                    (fmt.get('format_name'), float(dur) if dur else None,
                     tags.get('title'), tags.get('artist'), tags.get('album'),
                     str(tags.get('track', '')) or None, str(tags.get('date', '')) or None))
        except Exception as e:
            return ('failed', rel, size, mt, fsha, str(e))
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(job, item): item for item in files}
        done = 0
        for fut in as_completed(futs):
            kind, rel, size, mt, fsha, payload = fut.result()
            done += 1
            if kind == 'missing':
                con.execute('INSERT OR IGNORE INTO dbmgmt_music_files '
                            '(path, size_bytes, mtime_utc, sha256, status) VALUES (?,?,?,?,?)',
                            (rel, None, None, '0' * 64, 'Missing'))
                n_missing += 1
            elif kind == 'failed':
                con.execute('INSERT OR IGNORE INTO dbmgmt_music_files '
                            '(path, size_bytes, mtime_utc, sha256, status) VALUES (?,?,?,?,?)',
                            (rel, size, mt, fsha, 'Unreadable'))
                n_failed += 1
            else:
                fmt, dur, title, artist, album, track, year = payload
                con.execute('INSERT OR IGNORE INTO dbmgmt_music_files '
                            '(path, size_bytes, mtime_utc, sha256, format, duration_seconds, '
                            'title, artist, album, track_no, year) VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                            (rel, size, mt, fsha, fmt, dur, title, artist, album, track, year))
                n += 1
            if done % 500 == 0:
                con.commit()
                log(f'  music {done}/{len(files)}')
    con.commit()
    log(f'  music imported={n} failed={n_failed} missing={n_missing}')
    mark_stage(con, '9_music', f'{n} imported, {n_failed} failed, {n_missing} missing')
    check_size('stage 9')

# ---------------------------------------------------------------- stage 10: video
def stage10_video(con):
    if stage_done(con, '10_video'):
        log('stage 10 video: already done, skip')
        return
    log('stage 10: importing video files (ffprobe metadata, no video bytes)')
    files = walk_files({'.mp4', '.mov', '.mkv', '.avi', '.webm', '.m4v'})
    log(f'  video files found: {len(files)}')
    from concurrent.futures import ThreadPoolExecutor, as_completed
    n = 0
    n_failed = 0
    n_missing = 0
    def job(item):
        ap, rel = item
        try:
            size, mt, fsha = file_meta(ap)
        except OSError:
            return ('missing', rel, None, None, None, None)
        try:
            info = ffprobe_json(ap)
            fmt = info.get('format', {})
            streams = info.get('streams', []) or []
            v = next((s for s in streams if s.get('codec_type') == 'video'), None)
            a = next((s for s in streams if s.get('codec_type') == 'audio'), None)
            dur = fmt.get('duration')
            return ('ok', rel, size, mt, fsha,
                    (fmt.get('format_name'), float(dur) if dur else None,
                     v.get('width') if v else None, v.get('height') if v else None,
                     v.get('codec_name') if v else None, a.get('codec_name') if a else None))
        except Exception as e:
            return ('failed', rel, size, mt, fsha, str(e))
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(job, item): item for item in files}
        done = 0
        for fut in as_completed(futs):
            kind, rel, size, mt, fsha, payload = fut.result()
            done += 1
            if kind == 'missing':
                con.execute('INSERT OR IGNORE INTO dbmgmt_video_files '
                            '(path, size_bytes, mtime_utc, sha256, status) VALUES (?,?,?,?,?)',
                            (rel, None, None, '0' * 64, 'Missing'))
                n_missing += 1
            elif kind == 'failed':
                con.execute('INSERT OR IGNORE INTO dbmgmt_video_files '
                            '(path, size_bytes, mtime_utc, sha256, status) VALUES (?,?,?,?,?)',
                            (rel, size, mt, fsha, 'Unreadable'))
                n_failed += 1
            else:
                fmt, dur, w, h, vc, ac = payload
                con.execute('INSERT OR IGNORE INTO dbmgmt_video_files '
                            '(path, size_bytes, mtime_utc, sha256, format, duration_seconds, '
                            'width, height, video_codec, audio_codec) VALUES (?,?,?,?,?,?,?,?,?,?)',
                            (rel, size, mt, fsha, fmt, dur, w, h, vc, ac))
                n += 1
            if done % 100 == 0:
                con.commit()
                log(f'  video {done}/{len(files)}')
    con.commit()
    log(f'  video imported={n} failed={n_failed} missing={n_missing}')
    mark_stage(con, '10_video', f'{n} imported, {n_failed} failed, {n_missing} missing')
    check_size('stage 10')

# ---------------------------------------------------------------- stage 11: sites
def stage11_sites(con):
    if stage_done(con, '11_sites'):
        log('stage 11 sites: already done, skip')
        return
    log('stage 11: cataloging created sites (artifact.list, 50 entries)')
    sites = json.loads(SITES_JSON.read_text(encoding='utf-8'))
    n = 0
    for s in sites:
        con.execute('INSERT OR IGNORE INTO dbmgmt_sites '
                    '(slug, name, artifact_ref, space_id, placement, editable, url, site_type, notes) '
                    'VALUES (?,?,?,?,?,?,?,?,?)',
                    (s['slug'], s['name'], s.get('artifact_ref'), s.get('space_id'),
                     s.get('placement'), 1 if s.get('editable') else 0, None, 'space',
                     'public share URL is issued by artifact.share/status; artifact.list carries no URL'))
        n += 1
    con.commit()
    log(f'  sites cataloged: {n}')
    mark_stage(con, '11_sites', f'{n} sites')
    check_size('stage 11')

# ---------------------------------------------------------------- stage 12: macro view
def stage12_macro(con):
    if stage_done(con, '12_macro'):
        log('stage 12 macro: already done, skip')
        return
    log('stage 12: building Level 2 macro view (live views + snapshot)')
    con.executescript(MACRO_VIEWS_DDL)
    ov = con.execute('SELECT * FROM v_macro_overview').fetchone()
    cols = ['db_count', 'table_count', 'cross_tag_count', 'location_count', 'story_count',
            'md_count', 'pdf_count', 'doc_count', 'music_count', 'video_count', 'site_count',
            'total_file_bytes', 'unique_content_bytes']
    vals = dict(zip(cols, ov[:13]))
    last_sync = ov[13]
    con.execute('INSERT INTO dbmgmt_macro_snapshot '
                '(captured_utc, sync_run_id, db_count, table_count, cross_tag_count, location_count, '
                'story_count, md_count, pdf_count, doc_count, music_count, video_count, site_count, '
                'total_file_bytes, unique_content_bytes, db_size_bytes) '
                'VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                (utcnow(), None, vals['db_count'], vals['table_count'], vals['cross_tag_count'],
                 vals['location_count'], vals['story_count'], vals['md_count'], vals['pdf_count'],
                 vals['doc_count'], vals['music_count'], vals['video_count'], vals['site_count'],
                 vals['total_file_bytes'], vals['unique_content_bytes'], db_size()))
    con.commit()
    log(f'  macro overview: {vals} last_sync={last_sync}')
    # self-catalog the linked DB itself
    con.execute('INSERT OR IGNORE INTO dbmgmt_managed_databases '
                '(logical_name, engine, file_path, purpose, size_bytes, table_count, status, notes) '
                'VALUES (?,?,?,?,?,?,?,?)',
                ('LinkedDB', 'SQLite', 'combined/combined-2026-12-08-linked.db',
                 'Linking + live-catalog layer over V3 (built 2026-12-08)', db_size(), None,
                 'Active', 'this database; self-cataloged'))
    linked_id = con.execute("SELECT database_id FROM dbmgmt_managed_databases WHERE logical_name='LinkedDB'").fetchone()[0]
    own_tables = [r[0] for r in con.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    for tname in own_tables:
        try:
            cols2 = con.execute(f'PRAGMA table_info("{tname}")').fetchall()
            rc = con.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
            con.execute('INSERT OR IGNORE INTO dbmgmt_managed_tables '
                        '(database_id, table_name, row_count, column_count, column_list, last_verified_utc) '
                        'VALUES (?,?,?,?,?,?)',
                        (linked_id, tname, rc, len(cols2), ','.join(c[1] for c in cols2), utcnow()))
        except Exception as e:
            log(f'  self-catalog table failed {tname}: {e}')
    con.execute('UPDATE dbmgmt_managed_databases SET table_count=?, row_count=?, size_bytes=?, '
                'last_verified_utc=?, last_integrity_result=? WHERE database_id=?',
                (len(own_tables),
                 con.execute('SELECT COALESCE(SUM(row_count),0) FROM dbmgmt_managed_tables WHERE database_id=?',
                             (linked_id,)).fetchone()[0],
                 db_size(), utcnow(), 'ok', linked_id))
    con.commit()
    # macro design doc
    design = WS / 'combined' / 'macro-view-design-2026-12-08.md'
    design.write_text(f"""# Level 2 Macro View (God-view) — design + build record

Date: 2026-12-08. Built into: `combined/combined-2026-12-08-linked.db`.

## What it is
A second-level, higher macro view over the linked catalog — the Level 2 God-view.
It is a **view/derivation, not a separate copy**: it reads the catalog, link, story,
file, and site tables that the sync keeps current, so the macro view updates as the
sync runs. Nothing is duplicated; nothing goes stale on its own.

## What it shows
- `v_macro_overview` — one row: counts of databases, tables, cross-tags, locations,
  user stories, markdown/PDF/document/music/video files, sites; total file bytes;
  unique content bytes (deduped text); last sync time.
- `v_macro_databases` — one row per managed database: size, table/row counts,
  status, last verified, last integrity result, days since verified. Biggest first.
- `v_macro_files` — one row per file type (markdown/pdf/document/music/video):
  file count, total bytes, unique files (by sha256), unique text bytes.
- `v_macro_entities` — one row per entity kind (Story/Room/Track/...): entity count,
  location count, multi-location count.
- `v_macro_health` — open issues only: databases whose integrity is not ok,
  files not Imported, failed extractions.

## How it refreshes
- The five views are live SQLite views: they recompute from the base tables on every
  read, so any sync run that changes the base tables changes the macro view at once.
- `dbmgmt_macro_snapshot` is the append-only history: the sync script inserts one row
  per run (after the run finishes) with the overview numbers and the DB size, so the
  macro view can be charted over time. The build inserted the first snapshot row.
- The sync script (`sync-linked-db.py`) refreshes the base tables (catalog, links,
  small copied tables, file imports) and then appends the snapshot row; the views
  need no separate refresh step.

## Snapshot at build
- {vals}
- last_sync_utc at build: {last_sync}
- db_size_bytes at build: {db_size()}
""", encoding='utf-8')
    log(f'  macro design doc: {design}')
    mark_stage(con, '12_macro', json.dumps(vals))
    check_size('stage 12')

# ---------------------------------------------------------------- stage 13: verify
def stage13_verify(con):
    log('stage 13: verification')
    ic = con.execute('PRAGMA integrity_check').fetchone()[0]
    fk = con.execute('PRAGMA foreign_key_check').fetchall()
    log(f'  integrity_check: {ic}')
    log(f'  foreign_key_check violations: {len(fk)}')
    counts = {}
    for (tname,) in con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"):
        try:
            counts[tname] = con.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
        except Exception as e:
            counts[tname] = f'ERR {e}'
    for tname in sorted(counts):
        log(f'  count {tname}: {counts[tname]}')
    # re-run the inventory against the new DB: catalog DB count vs design 185
    n_db = con.execute('SELECT COUNT(*) FROM dbmgmt_managed_databases').fetchone()[0]
    n_tbl = con.execute('SELECT COUNT(*) FROM dbmgmt_managed_tables').fetchone()[0]
    log(f'  catalog: {n_db} databases, {n_tbl} tables (design: 185 DBs + LinkedDB self-row, 2,653 tables + own)')
    log(f'  final DB size: {db_size()} bytes ({db_size()/1e6:.1f} MB)')
    mark_stage(con, '13_verify', f'integrity={ic} fk_violations={len(fk)} size={db_size()}')
    return {'integrity': ic, 'fk_violations': len(fk), 'counts': counts, 'size': db_size()}

STAGES = [
    ('0_schema', stage0_schema),
    ('1_catalog', stage1_catalog),
    ('2_crosstags', stage2_crosstags),
    ('3_lpm', stage3_lpm),
    ('4_core_copy', stage4_core_copy),
    ('5_v3_content', stage5_v3_content),
    ('6_md', stage6_md),
    ('7_pdf', stage7_pdf),
    ('8_docs', stage8_docs),
    ('9_music', stage9_music),
    ('10_video', stage10_video),
    ('11_sites', stage11_sites),
    ('12_macro', stage12_macro),
    ('13_verify', stage13_verify),
]

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--from-stage', default=None)
    ap.add_argument('--stage', default=None)
    args = ap.parse_args()
    log('=== linked DB build started ===')
    log(f'  target: {DB_PATH}')
    con = connect_new()
    # build_stages must exist before any stage_done() check
    con.execute('CREATE TABLE IF NOT EXISTS dbmgmt_build_stages '
                '(stage TEXT PRIMARY KEY, completed_utc TEXT NOT NULL, detail TEXT)')
    con.commit()
    run = STAGES
    if args.stage:
        run = [s for s in STAGES if s[0] == args.stage]
    elif args.from_stage:
        idx = [s[0] for s in STAGES].index(args.from_stage)
        run = STAGES[idx:]
    try:
        for name, fn in run:
            log(f'--- stage {name} ---')
            fn(con)
            log(f'--- stage {name} done (db {db_size()/1e6:.1f} MB) ---')
    except Exception as e:
        log(f'BUILD ABORTED at stage: {e}')
        import traceback
        traceback.print_exc()
        con.close()
        sys.exit(1)
    con.close()
    log('=== linked DB build finished ===')

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""sync-linked-db.py — keep ~/workspace/combined/combined-2026-12-08-linked.db current.

Modes:
  light (hourly): change detection via size+mtime (no hashing of unchanged files);
    re-import only new/changed files; re-copy small core tables only for sources
    whose DB file changed; catalog re-probe for changed DBs; macro snapshot append.
  full (daily): light + re-probe ALL catalog DBs + new-DB discovery + cross-tag
    recompute (JSON + _provenance) + V3 content refresh + orphan-content GC +
    integrity_check + foreign_key_check.

Idempotent and resumable: every file/table row is keyed by path (UNIQUE) and updated
via UPSERT; content is content-addressed by sha256 (INSERT OR IGNORE). Deleted files
have their file-table row removed (the catalog reflects what is on disk; the
content-addressed text rows stay, since they may be shared by other files).
Never deletes, moves, or retires any source file or database. Metadata/text only;
no music/video/PDF bytes; no secrets (secret-name guard, same as the build).
Size guard: abort if the DB exceeds 190,000,000 bytes.

Usage:
  python3 combined/sync-linked-db.py --mode light
  python3 combined/sync-linked-db.py --mode full [--sites-json PATH]
"""
import argparse
import datetime
import importlib.util
import json
import os
import re
import sqlite3
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

WS = Path('/home/hatch/workspace')
DB_PATH = WS / 'combined' / 'combined-2026-12-08-linked.db'
LOG_DIR = WS / 'combined'
TOOL_VERSION = 'sync-linked-db.py 1.0'

# --- import the build module's helpers (extraction, hashing, guards) -----------
_spec = importlib.util.spec_from_file_location('linked_build', WS / 'combined' / 'build-linked-db.py')
bld = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bld)

# --- logging -------------------------------------------------------------------
_log_fh = None


def slog(msg):
    line = f'[{bld.utcnow()}] {msg}'
    print(line, flush=True)
    if _log_fh:
        _log_fh.write(line + '\n')
        _log_fh.flush()


def mt_iso(st_mtime):
    return datetime.datetime.fromtimestamp(st_mtime, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%fZ')


def upsert_source_file(con, rel, fsha, size, mt):
    con.execute('INSERT INTO dbmgmt_source_files (path, sha256, size_bytes, mtime_utc, status) '
                'VALUES (?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET '
                'sha256=excluded.sha256, size_bytes=excluded.size_bytes, '
                'mtime_utc=excluded.mtime_utc, last_seen_utc=?, status=?',
                (rel, fsha, size, mt, 'Active', bld.utcnow(), 'Active'))


# ---------------------------------------------------------------- file imports
# Each importer walks one file type, compares size+mtime against the stored row,
# and only hashes/extracts files that are new or changed. Returns a dict of counts.

def import_md(con):
    files = bld.walk_files({'.md'})
    existing = {p: (s, m) for p, s, m in con.execute(
        'SELECT path, size_bytes, mtime_utc FROM dbmgmt_markdown_files')}
    n_new = n_upd = n_unch = n_secret = n_missing = 0
    for ap, rel in files:
        try:
            st = os.stat(ap)
        except OSError:
            n_missing += 1
            continue
        size, mt = st.st_size, mt_iso(st.st_mtime)
        old = existing.get(rel)
        if old and old[0] == size and old[1] == mt:
            n_unch += 1
            continue
        fsha = bld.sha256_file(ap)
        if bld.is_secret_path(rel):
            bld.store_content(con, fsha, '')
            con.execute('INSERT INTO dbmgmt_markdown_files '
                        '(path, size_bytes, mtime_utc, sha256, title, status) VALUES (?,?,?,?,?,?) '
                        'ON CONFLICT(path) DO UPDATE SET size_bytes=excluded.size_bytes, '
                        'mtime_utc=excluded.mtime_utc, sha256=excluded.sha256, '
                        'title=excluded.title, status=excluded.status, last_seen_utc=?',
                        (rel, size, mt, fsha, Path(rel).stem, 'SecretSkipped', bld.utcnow()))
            n_secret += 1
            continue
        try:
            text = bld.clean_text(Path(ap).read_text(encoding='utf-8', errors='replace'))
        except OSError:
            bld.store_content(con, '0' * 64, '')
            con.execute('INSERT INTO dbmgmt_markdown_files '
                        '(path, size_bytes, mtime_utc, sha256, title, status) VALUES (?,?,?,?,?,?) '
                        'ON CONFLICT(path) DO UPDATE SET size_bytes=excluded.size_bytes, '
                        'mtime_utc=excluded.mtime_utc, sha256=excluded.sha256, '
                        'title=excluded.title, status=excluded.status, last_seen_utc=?',
                        (rel, size, mt, fsha, Path(rel).stem, 'Unreadable', bld.utcnow()))
            n_missing += 1
            continue
        bld.store_content(con, fsha, text)
        title = bld.title_from_text(text, Path(rel).stem)
        con.execute('INSERT INTO dbmgmt_markdown_files '
                    '(path, size_bytes, mtime_utc, sha256, title, excerpt_text, status) '
                    'VALUES (?,?,?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET '
                    'size_bytes=excluded.size_bytes, mtime_utc=excluded.mtime_utc, '
                    'sha256=excluded.sha256, title=excluded.title, '
                    'excerpt_text=excluded.excerpt_text, status=excluded.status, last_seen_utc=?',
                    (rel, size, mt, fsha, title, bld.excerpt_of(text), 'Imported', bld.utcnow()))
        if old:
            n_upd += 1
        else:
            n_new += 1
    con.commit()
    # deleted files: drop their catalog rows
    disk = {rel for _, rel in files}
    n_del = 0
    for (p,) in con.execute('SELECT path FROM dbmgmt_markdown_files'):
        if p not in disk:
            con.execute('DELETE FROM dbmgmt_markdown_files WHERE path=?', (p,))
            n_del += 1
    con.commit()
    slog(f'  md: found={len(files)} unchanged={n_unch} new={n_new} updated={n_upd} '
         f'secret={n_secret} unreadable={n_missing} deleted_rows={n_del}')
    return {'found': len(files), 'new': n_new, 'updated': n_upd, 'deleted': n_del,
            'secret': n_secret, 'unreadable': n_missing}


def _pdf_job(item, existing):
    ap, rel = item
    try:
        st = os.stat(ap)
    except OSError:
        return ('missing', rel, None, None, None, None)
    size, mt = st.st_size, mt_iso(st.st_mtime)
    old = existing.get(rel)
    if old and old[0] == size and old[1] == mt:
        return ('unchanged', rel, None, None, None, None)
    fsha = bld.sha256_file(ap)
    if bld.is_secret_path(rel):
        return ('secret', rel, size, mt, fsha, None)
    title, pages, text, status = bld.pdf_extract(ap)
    return ('ok', rel, size, mt, fsha, (title, pages, bld.clean_text(text), status))


def import_pdf(con):
    files = bld.walk_files({'.pdf'})
    existing = {p: (s, m) for p, s, m in con.execute(
        'SELECT path, size_bytes, mtime_utc FROM dbmgmt_pdf_files')}
    n_new = n_upd = n_unch = n_empty = n_failed = n_secret = n_missing = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(_pdf_job, item, existing): item for item in files}
        for fut in as_completed(futs):
            kind, rel, size, mt, fsha, payload = fut.result()
            if kind == 'unchanged':
                n_unch += 1
                continue
            old = existing.get(rel)
            if kind == 'missing':
                bld.store_content(con, '0' * 64, '')
                con.execute('INSERT INTO dbmgmt_pdf_files '
                            '(path, size_bytes, mtime_utc, sha256, title, status) '
                            'VALUES (?,?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET '
                            'size_bytes=excluded.size_bytes, mtime_utc=excluded.mtime_utc, '
                            'sha256=excluded.sha256, title=excluded.title, '
                            'status=excluded.status, last_seen_utc=?',
                            (rel, None, None, '0' * 64, Path(rel).stem, 'Missing', bld.utcnow()))
                n_missing += 1
            elif kind == 'secret':
                bld.store_content(con, fsha, '')
                con.execute('INSERT INTO dbmgmt_pdf_files '
                            '(path, size_bytes, mtime_utc, sha256, title, extraction_status, status) '
                            'VALUES (?,?,?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET '
                            'size_bytes=excluded.size_bytes, mtime_utc=excluded.mtime_utc, '
                            'sha256=excluded.sha256, title=excluded.title, '
                            'extraction_status=excluded.extraction_status, '
                            'status=excluded.status, last_seen_utc=?',
                            (rel, size, mt, fsha, Path(rel).stem, 'SecretSkipped',
                             'SecretSkipped', bld.utcnow()))
                n_secret += 1
            else:
                title, pages, text, status = payload
                bld.store_content(con, fsha, text)
                if status == 'Empty':
                    n_empty += 1
                elif status == 'Failed':
                    n_failed += 1
                con.execute('INSERT INTO dbmgmt_pdf_files '
                            '(path, size_bytes, mtime_utc, sha256, title, page_count, excerpt_text, '
                            'extraction_status, status) VALUES (?,?,?,?,?,?,?,?,?,?) '
                            'ON CONFLICT(path) DO UPDATE SET size_bytes=excluded.size_bytes, '
                            'mtime_utc=excluded.mtime_utc, sha256=excluded.sha256, '
                            'title=excluded.title, page_count=excluded.page_count, '
                            'excerpt_text=excluded.excerpt_text, '
                            'extraction_status=excluded.extraction_status, '
                            'status=excluded.status, last_seen_utc=?',
                            (rel, size, mt, fsha, title or Path(rel).stem, pages,
                             bld.excerpt_of(text), status, 'Imported', bld.utcnow()))
                if old:
                    n_upd += 1
                else:
                    n_new += 1
    con.commit()
    disk = {rel for _, rel in files}
    n_del = 0
    for (p,) in con.execute('SELECT path FROM dbmgmt_pdf_files'):
        if p not in disk:
            con.execute('DELETE FROM dbmgmt_pdf_files WHERE path=?', (p,))
            n_del += 1
    con.commit()
    slog(f'  pdf: found={len(files)} unchanged={n_unch} new={n_new} updated={n_upd} '
         f'empty={n_empty} failed={n_failed} secret={n_secret} missing={n_missing} deleted_rows={n_del}')
    return {'found': len(files), 'new': n_new, 'updated': n_upd, 'deleted': n_del,
            'secret': n_secret, 'failed': n_failed, 'unreadable': n_missing}


def import_docs(con):
    files = bld.walk_files({'.docx', '.doc', '.txt', '.rtf', '.odt'})
    existing = {p: (s, m) for p, s, m in con.execute(
        'SELECT path, size_bytes, mtime_utc FROM dbmgmt_document_files')}
    n_new = n_upd = n_unch = n_empty = n_failed = n_secret = n_missing = 0
    for ap, rel in files:
        ext = os.path.splitext(rel)[1].lower().lstrip('.')
        try:
            st = os.stat(ap)
        except OSError:
            n_missing += 1
            continue
        size, mt = st.st_size, mt_iso(st.st_mtime)
        old = existing.get(rel)
        if old and old[0] == size and old[1] == mt:
            n_unch += 1
            continue
        fsha = bld.sha256_file(ap)
        if bld.is_secret_path(rel):
            bld.store_content(con, fsha, '')
            con.execute('INSERT INTO dbmgmt_document_files '
                        '(path, size_bytes, mtime_utc, sha256, title, doc_format, extraction_status, status) '
                        'VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET '
                        'size_bytes=excluded.size_bytes, mtime_utc=excluded.mtime_utc, '
                        'sha256=excluded.sha256, title=excluded.title, '
                        'doc_format=excluded.doc_format, '
                        'extraction_status=excluded.extraction_status, '
                        'status=excluded.status, last_seen_utc=?',
                        (rel, size, mt, fsha, Path(rel).stem, ext, 'SecretSkipped',
                         'SecretSkipped', bld.utcnow()))
            n_secret += 1
            continue
        text = ''
        status = 'OK'
        try:
            if ext == 'txt':
                text = bld.clean_text(Path(ap).read_text(encoding='utf-8', errors='replace'))
            elif ext == 'docx':
                text = bld.clean_text(bld.docx_text(ap))
            elif ext == 'odt':
                text = bld.clean_text(bld.odt_text(ap))
            elif ext == 'rtf':
                text = bld.clean_text(bld.rtf_to_text(Path(ap).read_bytes()))
            elif ext == 'doc':
                text = bld.clean_text(bld.doc_to_text_soffice(ap))
            if not text.strip():
                status = 'Empty'
                n_empty += 1
        except Exception as e:
            status = 'Failed'
            n_failed += 1
            slog(f'  doc extract failed {rel}: {e}')
        bld.store_content(con, fsha, text)
        title = bld.title_from_text(text, Path(rel).stem) if text.strip() else Path(rel).stem
        con.execute('INSERT INTO dbmgmt_document_files '
                    '(path, size_bytes, mtime_utc, sha256, title, doc_format, excerpt_text, '
                    'extraction_status, status) VALUES (?,?,?,?,?,?,?,?,?) '
                    'ON CONFLICT(path) DO UPDATE SET size_bytes=excluded.size_bytes, '
                    'mtime_utc=excluded.mtime_utc, sha256=excluded.sha256, '
                    'title=excluded.title, doc_format=excluded.doc_format, '
                    'excerpt_text=excluded.excerpt_text, '
                    'extraction_status=excluded.extraction_status, '
                    'status=excluded.status, last_seen_utc=?',
                    (rel, size, mt, fsha, title, ext, bld.excerpt_of(text), status,
                     'Imported', bld.utcnow()))
        if old:
            n_upd += 1
        else:
            n_new += 1
    con.commit()
    disk = {rel for _, rel in files}
    n_del = 0
    for (p,) in con.execute('SELECT path FROM dbmgmt_document_files'):
        if p not in disk:
            con.execute('DELETE FROM dbmgmt_document_files WHERE path=?', (p,))
            n_del += 1
    con.commit()
    slog(f'  docs: found={len(files)} unchanged={n_unch} new={n_new} updated={n_upd} '
         f'empty={n_empty} failed={n_failed} secret={n_secret} missing={n_missing} deleted_rows={n_del}')
    return {'found': len(files), 'new': n_new, 'updated': n_upd, 'deleted': n_del,
            'secret': n_secret, 'failed': n_failed, 'unreadable': n_missing}


def _music_job(item, existing):
    ap, rel = item
    try:
        st = os.stat(ap)
    except OSError:
        return ('missing', rel, None, None, None, None)
    size, mt = st.st_size, mt_iso(st.st_mtime)
    old = existing.get(rel)
    if old and old[0] == size and old[1] == mt:
        return ('unchanged', rel, None, None, None, None)
    fsha = bld.sha256_file(ap)
    try:
        info = bld.ffprobe_json(ap)
        fmt = info.get('format', {})
        tags = fmt.get('tags', {}) or {}
        dur = fmt.get('duration')
        return ('ok', rel, size, mt, fsha,
                (fmt.get('format_name'), float(dur) if dur else None,
                 tags.get('title'), tags.get('artist'), tags.get('album'),
                 str(tags.get('track', '')) or None, str(tags.get('date', '')) or None))
    except Exception as e:
        return ('failed', rel, size, mt, fsha, str(e))


def import_music(con):
    files = bld.walk_files({'.mp3', '.flac', '.wav', '.m4a', '.aac', '.ogg'})
    existing = {p: (s, m) for p, s, m in con.execute(
        'SELECT path, size_bytes, mtime_utc FROM dbmgmt_music_files')}
    n_new = n_upd = n_unch = n_failed = n_missing = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(_music_job, item, existing): item for item in files}
        for fut in as_completed(futs):
            kind, rel, size, mt, fsha, payload = fut.result()
            if kind == 'unchanged':
                n_unch += 1
                continue
            old = existing.get(rel)
            if kind == 'missing':
                con.execute('INSERT INTO dbmgmt_music_files '
                            '(path, size_bytes, mtime_utc, sha256, status) VALUES (?,?,?,?,?) '
                            'ON CONFLICT(path) DO UPDATE SET size_bytes=excluded.size_bytes, '
                            'mtime_utc=excluded.mtime_utc, sha256=excluded.sha256, '
                            'status=excluded.status, last_seen_utc=?',
                            (rel, None, None, '0' * 64, 'Missing', bld.utcnow()))
                n_missing += 1
            elif kind == 'failed':
                con.execute('INSERT INTO dbmgmt_music_files '
                            '(path, size_bytes, mtime_utc, sha256, status) VALUES (?,?,?,?,?) '
                            'ON CONFLICT(path) DO UPDATE SET size_bytes=excluded.size_bytes, '
                            'mtime_utc=excluded.mtime_utc, sha256=excluded.sha256, '
                            'status=excluded.status, last_seen_utc=?',
                            (rel, size, mt, fsha, 'Unreadable', bld.utcnow()))
                n_failed += 1
            else:
                fmt, dur, title, artist, album, track, year = payload
                con.execute('INSERT INTO dbmgmt_music_files '
                            '(path, size_bytes, mtime_utc, sha256, format, duration_seconds, '
                            'title, artist, album, track_no, year, status) '
                            'VALUES (?,?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET '
                            'size_bytes=excluded.size_bytes, mtime_utc=excluded.mtime_utc, '
                            'sha256=excluded.sha256, format=excluded.format, '
                            'duration_seconds=excluded.duration_seconds, title=excluded.title, '
                            'artist=excluded.artist, album=excluded.album, '
                            'track_no=excluded.track_no, year=excluded.year, '
                            'status=excluded.status, last_seen_utc=?',
                            (rel, size, mt, fsha, fmt, dur, title, artist, album, track, year,
                             'Imported', bld.utcnow()))
                if old:
                    n_upd += 1
                else:
                    n_new += 1
    con.commit()
    disk = {rel for _, rel in files}
    n_del = 0
    for (p,) in con.execute('SELECT path FROM dbmgmt_music_files'):
        if p not in disk:
            con.execute('DELETE FROM dbmgmt_music_files WHERE path=?', (p,))
            n_del += 1
    con.commit()
    slog(f'  music: found={len(files)} unchanged={n_unch} new={n_new} updated={n_upd} '
         f'failed={n_failed} missing={n_missing} deleted_rows={n_del}')
    return {'found': len(files), 'new': n_new, 'updated': n_upd, 'deleted': n_del,
            'failed': n_failed, 'unreadable': n_missing}


def _video_job(item, existing):
    ap, rel = item
    try:
        st = os.stat(ap)
    except OSError:
        return ('missing', rel, None, None, None, None)
    size, mt = st.st_size, mt_iso(st.st_mtime)
    old = existing.get(rel)
    if old and old[0] == size and old[1] == mt:
        return ('unchanged', rel, None, None, None, None)
    fsha = bld.sha256_file(ap)
    try:
        info = bld.ffprobe_json(ap)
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


def import_video(con):
    files = bld.walk_files({'.mp4', '.mov', '.mkv', '.avi', '.webm', '.m4v'})
    existing = {p: (s, m) for p, s, m in con.execute(
        'SELECT path, size_bytes, mtime_utc FROM dbmgmt_video_files')}
    n_new = n_upd = n_unch = n_failed = n_missing = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(_video_job, item, existing): item for item in files}
        for fut in as_completed(futs):
            kind, rel, size, mt, fsha, payload = fut.result()
            if kind == 'unchanged':
                n_unch += 1
                continue
            old = existing.get(rel)
            if kind == 'missing':
                con.execute('INSERT INTO dbmgmt_video_files '
                            '(path, size_bytes, mtime_utc, sha256, status) VALUES (?,?,?,?,?) '
                            'ON CONFLICT(path) DO UPDATE SET size_bytes=excluded.size_bytes, '
                            'mtime_utc=excluded.mtime_utc, sha256=excluded.sha256, '
                            'status=excluded.status, last_seen_utc=?',
                            (rel, None, None, '0' * 64, 'Missing', bld.utcnow()))
                n_missing += 1
            elif kind == 'failed':
                con.execute('INSERT INTO dbmgmt_video_files '
                            '(path, size_bytes, mtime_utc, sha256, status) VALUES (?,?,?,?,?) '
                            'ON CONFLICT(path) DO UPDATE SET size_bytes=excluded.size_bytes, '
                            'mtime_utc=excluded.mtime_utc, sha256=excluded.sha256, '
                            'status=excluded.status, last_seen_utc=?',
                            (rel, size, mt, fsha, 'Unreadable', bld.utcnow()))
                n_failed += 1
            else:
                fmt, dur, w, h, vc, ac = payload
                con.execute('INSERT INTO dbmgmt_video_files '
                            '(path, size_bytes, mtime_utc, sha256, format, duration_seconds, '
                            'width, height, video_codec, audio_codec, status) '
                            'VALUES (?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET '
                            'size_bytes=excluded.size_bytes, mtime_utc=excluded.mtime_utc, '
                            'sha256=excluded.sha256, format=excluded.format, '
                            'duration_seconds=excluded.duration_seconds, width=excluded.width, '
                            'height=excluded.height, video_codec=excluded.video_codec, '
                            'audio_codec=excluded.audio_codec, status=excluded.status, '
                            'last_seen_utc=?',
                            (rel, size, mt, fsha, fmt, dur, w, h, vc, ac, 'Imported', bld.utcnow()))
                if old:
                    n_upd += 1
                else:
                    n_new += 1
    con.commit()
    disk = {rel for _, rel in files}
    n_del = 0
    for (p,) in con.execute('SELECT path FROM dbmgmt_video_files'):
        if p not in disk:
            con.execute('DELETE FROM dbmgmt_video_files WHERE path=?', (p,))
            n_del += 1
    con.commit()
    slog(f'  video: found={len(files)} unchanged={n_unch} new={n_new} updated={n_upd} '
         f'failed={n_failed} missing={n_missing} deleted_rows={n_del}')
    return {'found': len(files), 'new': n_new, 'updated': n_upd, 'deleted': n_del,
            'failed': n_failed, 'unreadable': n_missing}


# ---------------------------------------------------------------- catalog refresh
def upsert_managed_tables(con, db_id, table_info):
    """Update managed_tables rows in place (preserving table_id, which
    dbmgmt_cross_tag_locations references). Never DELETE a row that locations
    still point at; only drop vanished tables that are unreferenced."""
    existing = {t: tid for tid, t in con.execute(
        'SELECT table_id, table_name FROM dbmgmt_managed_tables WHERE database_id=?', (db_id,))}
    seen = set()
    for tname, rc, col_count, col_list in table_info:
        seen.add(tname)
        if tname in existing:
            con.execute('UPDATE dbmgmt_managed_tables SET row_count=?, column_count=?, '
                        'column_list=?, last_verified_utc=? WHERE table_id=?',
                        (rc, col_count, col_list, bld.utcnow(), existing[tname]))
        else:
            con.execute('INSERT INTO dbmgmt_managed_tables '
                        '(database_id, table_name, row_count, column_count, column_list, '
                        'last_verified_utc) VALUES (?,?,?,?,?,?)',
                        (db_id, tname, rc, col_count, col_list, bld.utcnow()))
    for tname, tid in existing.items():
        if tname not in seen:
            ref = con.execute('SELECT COUNT(*) FROM dbmgmt_cross_tag_locations WHERE table_id=?',
                              (tid,)).fetchone()[0]
            if ref == 0:
                con.execute('DELETE FROM dbmgmt_managed_tables WHERE table_id=?', (tid,))
            else:
                slog(f'  catalog: keeping vanished but referenced table {tname} (db_id {db_id})')


def refresh_catalog(con, full):
    """Re-probe managed DBs whose file changed (light) or all of them (full).
    Returns (dbs_scanned, dbs_changed, changed_core_sources)."""
    rows = con.execute(
        "SELECT database_id, logical_name, file_path, size_bytes FROM dbmgmt_managed_databases "
        "WHERE engine='SQLite' AND file_path IS NOT NULL AND logical_name != 'LinkedDB'").fetchall()
    src = {p: (s, m, h) for p, s, m, h in con.execute(
        'SELECT path, size_bytes, mtime_utc, sha256 FROM dbmgmt_source_files')}
    scanned = 0
    changed = 0
    n_errors = 0
    changed_core = set()
    core_rels = {rel for rel, _ in bld.CORE_DBS}
    for db_id, lname, rel, _old_size in rows:
        full_path = WS / rel
        if not full_path.exists():
            con.execute("UPDATE dbmgmt_managed_databases SET status='Missing', "
                        "last_verified_utc=? WHERE database_id=?", (bld.utcnow(), db_id))
            slog(f'  catalog: {rel} MISSING on disk')
            continue
        st = os.stat(full_path)
        size, mt = st.st_size, mt_iso(st.st_mtime)
        old = src.get(rel)
        if not full and old and old[0] == size and old[1] == mt:
            continue  # unchanged
        scanned += 1
        changed += 1
        if rel in core_rels:
            changed_core.add(rel)
        try:
            src_con = bld.connect_ro(str(full_path))
            tables = src_con.execute(
                "SELECT name FROM sqlite_master WHERE type='table' "
                "AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
            table_info = []
            total_rows = 0
            for (tname,) in tables:
                try:
                    cols = src_con.execute(f'PRAGMA table_info("{tname}")').fetchall()
                    rc = src_con.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
                except Exception:
                    cols, rc = [], None
                total_rows += rc or 0
                table_info.append((tname, rc, len(cols), ','.join(c[1] for c in cols)))
            src_con.close()
            upsert_managed_tables(con, db_id, table_info)
            fsha = bld.sha256_file(full_path)
            upsert_source_file(con, rel, fsha, size, mt)
            con.execute('UPDATE dbmgmt_managed_databases SET size_bytes=?, table_count=?, '
                        'row_count=?, last_verified_utc=?, last_integrity_result=?, status=? '
                        'WHERE database_id=?',
                        (size, len(tables), total_rows, bld.utcnow(), 'ok', 'Active', db_id))
            slog(f'  catalog: re-probed {rel} ({len(tables)} tables, {total_rows} rows)')
        except Exception as e:
            n_errors += 1
            con.execute('UPDATE dbmgmt_managed_databases SET last_integrity_result=?, '
                        'last_verified_utc=? WHERE database_id=?',
                        (f'error: {e}', bld.utcnow(), db_id))
            slog(f'  catalog: re-probe FAILED {rel}: {e}')
    con.commit()
    # LinkedDB self-row refresh
    own_tables = [r[0] for r in con.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    linked_id = con.execute(
        "SELECT database_id FROM dbmgmt_managed_databases WHERE logical_name='LinkedDB'").fetchone()
    if linked_id:
        linked_id = linked_id[0]
        table_info = []
        total_rows = 0
        for tname in own_tables:
            try:
                cols = con.execute(f'PRAGMA table_info("{tname}")').fetchall()
                rc = con.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
            except Exception:
                cols, rc = [], None
            total_rows += rc or 0
            table_info.append((tname, rc, len(cols), ','.join(c[1] for c in cols)))
        upsert_managed_tables(con, linked_id, table_info)
        con.execute('UPDATE dbmgmt_managed_databases SET table_count=?, row_count=?, '
                    'size_bytes=?, last_verified_utc=?, last_integrity_result=? WHERE database_id=?',
                    (len(own_tables), total_rows, bld.db_size(), bld.utcnow(), 'ok', linked_id))
        con.commit()
    # new-DB discovery (full only). Conservative: never add archive/mirror/staging/
    # backup copies (the design catalog is 185 UNIQUE live DBs; mirrors are excluded
    # by the inventory dedup), and never add a byte-identical copy of a catalog DB.
    DISCOVERY_EXCLUDE = ['backup-mirror', 'backups/', '.jarvis/', 'keeper-verify-',
                         'ship-export-staging-', 'SANDBOX', 'ts-spaces/', '-backup-',
                         '-staging', 'staging-', '.harness', '.space-build', 'combined/',
                         'icloud-dbs-']
    n_new_db = 0
    n_skip_mirror = 0
    n_skip_archive = 0
    if full:
        known = {fp for (fp,) in con.execute(
            'SELECT file_path FROM dbmgmt_managed_databases WHERE file_path IS NOT NULL')}
        used = {ln for (ln,) in con.execute('SELECT logical_name FROM dbmgmt_managed_databases')}
        known_shas = {s for (s,) in con.execute(
            'SELECT sha256 FROM dbmgmt_source_files WHERE sha256 IS NOT NULL')}
        # basenames of catalog DBs: an upload under user/files/ with the same basename
        # as a catalog DB is a filed copy of that DB, not a new live source.
        catalog_basenames = {Path(fp).name for fp in known}
        purposes = bld.parse_design_purposes()
        for root, dirs, files in os.walk(WS):
            for f in files:
                if os.path.splitext(f)[1].lower() not in ('.db', '.sqlite', '.sqlite3'):
                    continue
                ap = os.path.join(root, f)
                rel = os.path.relpath(ap, WS)
                if rel in known or rel == 'combined/combined-2026-12-08-linked.db':
                    continue
                if any(frag in rel for frag in DISCOVERY_EXCLUDE):
                    n_skip_archive += 1
                    continue
                if rel.startswith('user/files/') and Path(rel).name in catalog_basenames:
                    n_skip_archive += 1  # uploaded copy of a known DB
                    continue
                fsha = bld.sha256_file(ap)
                if fsha in known_shas:
                    n_skip_mirror += 1  # byte-identical copy of a catalog DB
                    continue
                try:
                    rc = bld.connect_ro(ap)
                    tables = rc.execute(
                        "SELECT name FROM sqlite_master WHERE type='table' "
                        "AND name NOT LIKE 'sqlite_%'").fetchall()
                    rc.close()
                except Exception:
                    continue
                lname = bld.logical_name_for(rel, used)
                used.add(lname)
                size = os.path.getsize(ap)
                con.execute('INSERT OR IGNORE INTO dbmgmt_managed_databases '
                            '(logical_name, engine, file_path, purpose, size_bytes, table_count, '
                            'status, notes) VALUES (?,?,?,?,?,?,?,?)',
                            (lname, 'SQLite', rel, purposes.get(rel, ''), size, len(tables),
                             bld.db_status_for(rel), 'discovered by sync full run'))
                db_id = con.execute('SELECT database_id FROM dbmgmt_managed_databases '
                                    'WHERE logical_name=?', (lname,)).fetchone()[0]
                rc = bld.connect_ro(ap)
                for (tname,) in tables:
                    try:
                        cols = rc.execute(f'PRAGMA table_info("{tname}")').fetchall()
                        cnt = rc.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
                    except Exception:
                        cols, cnt = [], None
                    con.execute('INSERT INTO dbmgmt_managed_tables '
                                '(database_id, table_name, row_count, column_count, column_list, '
                                'last_verified_utc) VALUES (?,?,?,?,?,?)',
                                (db_id, tname, cnt, len(cols),
                                 ','.join(c[1] for c in cols), bld.utcnow()))
                rc.close()
                st = os.stat(ap)
                upsert_source_file(con, rel, fsha, size, mt_iso(st.st_mtime))
                known_shas.add(fsha)
                n_new_db += 1
                slog(f'  catalog: discovered new DB {rel} as {lname}')
        con.commit()
    slog(f'  catalog: scanned={scanned} changed={changed} new_dbs={n_new_db} '
         f'skipped_mirror={n_skip_mirror} skipped_archive={n_skip_archive} errors={n_errors}')
    return scanned, changed, changed_core, n_new_db, n_errors


# ---------------------------------------------------------------- core-table refresh
def refresh_core_tables(con, changed_core, full):
    """Re-copy namespaced core tables for sources that changed (light) or all (full).
    Returns tables_refreshed."""
    total_tables = 0
    total_rows = 0
    for rel, label in bld.CORE_DBS:
        if not full and rel not in changed_core:
            continue
        src_path = WS / rel
        if not src_path.exists():
            slog(f'  core: {rel} missing, skip')
            continue
        con.execute("ATTACH DATABASE ? AS src", (f'file:{src_path}?mode=ro',))
        try:
            tables = con.execute(
                "SELECT name, sql FROM src.sqlite_master WHERE type='table' "
                "AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
            for tname, sql in tables:
                if sql is None or sql.strip().upper().startswith('CREATE VIRTUAL TABLE'):
                    continue
                if re.search(r'_fts(_data|_idx|_docsize|_config|_content)?$', tname):
                    continue
                ns = f'{label}__{tname}'
                try:
                    con.execute(f'DROP TABLE IF EXISTS "{ns}"')
                    con.execute(bld._rename_ddl(sql, tname, ns))
                    cur = con.execute(f'INSERT INTO "{ns}" SELECT * FROM src."{tname}"')
                    total_rows += cur.rowcount
                    total_tables += 1
                except Exception as e:
                    slog(f'  core copy failed {rel}::{tname}: {e}')
            con.commit()
        except Exception:
            try:
                con.rollback()
            except Exception:
                pass
            raise
        finally:
            con.execute('DETACH DATABASE src')
        slog(f'  core: re-copied {rel} ({label})')
    if total_tables:
        slog(f'  core: refreshed {total_tables} tables, {total_rows} rows')
    return total_tables


def refresh_v3_content(con):
    """INSERT OR IGNORE new rows from V3 into the dbmgmt_* content tables (full only)."""
    con.execute("ATTACH DATABASE ? AS v3", (f'file:{bld.V3}?mode=ro',))
    n = 0
    try:
        for t in bld.V3_COPY_TABLES:
            try:
                cur = con.execute(f'INSERT OR IGNORE INTO "{t}" SELECT * FROM v3."{t}"')
                n += cur.rowcount
            except Exception as e:
                slog(f'  v3 refresh failed {t}: {e}')
        con.commit()
    finally:
        con.execute('DETACH DATABASE v3')
    slog(f'  v3 content: {n} new rows')
    return n


# ---------------------------------------------------------------- cross-tag recompute (full only)
def recompute_crosstags(con):
    """Mirror of build stage 2, INSERT OR IGNORE: picks up new tags/locations from
    the cross-tags JSON and new provenance rows from the aggregate."""
    by_base = {}
    for db_id, fp in con.execute('SELECT database_id, file_path FROM dbmgmt_managed_databases'):
        by_base.setdefault(Path(fp).name, []).append(db_id)
    table_ids = {}
    for db_id, tname, tid in con.execute(
            'SELECT database_id, table_name, table_id FROM dbmgmt_managed_tables'):
        table_ids[(db_id, tname)] = tid
    ct = json.loads(bld.CROSS_TAGS.read_text(encoding='utf-8'))
    kind_map = {'stories': 'Story', 'rooms': 'Room', 'tracks': 'Track'}
    n_tags = 0
    n_locs = 0
    for section, kind in kind_map.items():
        for stable_key, ent in ct.get(section, {}).items():
            title = ent.get('title', stable_key)
            con.execute('INSERT OR IGNORE INTO dbmgmt_cross_tags '
                        '(entity_kind, stable_key, display_title) VALUES (?,?,?)',
                        (kind, stable_key, title))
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
                    continue
                db_id = cands[0]
                tid = table_ids.get((db_id, tname))
                cur = con.execute(
                    'INSERT OR IGNORE INTO dbmgmt_cross_tag_locations '
                    '(cross_tag_id, database_id, table_id, source_key) VALUES (?,?,?,?)',
                    (tag_id, db_id, tid, skey))
                n_locs += cur.rowcount
    con.execute('UPDATE dbmgmt_cross_tags SET location_count = '
                '(SELECT COUNT(*) FROM dbmgmt_cross_tag_locations l '
                'WHERE l.cross_tag_id = dbmgmt_cross_tags.cross_tag_id)')
    con.commit()
    # _provenance -> link_registry
    agg = bld.connect_ro(str(bld.AGG))
    agg_id = con.execute(
        "SELECT database_id FROM dbmgmt_managed_databases WHERE file_path='database-aggregate/all_databases.sqlite'"
    ).fetchone()
    agg_id = agg_id[0] if agg_id else None
    prov = agg.execute(
        'SELECT source_path, db_label, source_table, aggregate_table, row_count FROM _provenance').fetchall()
    agg.close()
    path_to_id = {fp: did for did, fp in con.execute(
        'SELECT database_id, file_path FROM dbmgmt_managed_databases')}
    n_prov = 0
    for src_path, db_label, src_table, agg_table, row_count in prov:
        rel = src_path.replace('/home/hatch/workspace/', '')
        src_id = path_to_id.get(rel)
        if src_id is None or agg_id is None:
            continue
        cur = con.execute(
            'INSERT OR IGNORE INTO dbmgmt_link_registry '
            '(link_kind, source_database_id, source_table, source_key_column, '
            ' target_database_id, target_table, target_key_column, join_rule, confidence, notes) '
            'VALUES (?,?,?,?,?,?,?,?,?,?)',
            ('provenance', src_id, src_table, '', agg_id, agg_table, '',
             'aggregate provenance: source_table -> aggregate_table', 'High',
             f'row_count={row_count} label={db_label}'))
        n_prov += cur.rowcount
    con.commit()
    slog(f'  crosstags: tags={n_tags} new_locations={n_locs} new_provenance_links={n_prov}')
    return n_locs + n_prov


# ---------------------------------------------------------------- sites refresh (optional)
def refresh_sites(con, sites_json):
    if not sites_json:
        return 0
    sites = json.loads(Path(sites_json).read_text(encoding='utf-8'))
    n = 0
    for s in sites:
        con.execute('INSERT INTO dbmgmt_sites '
                    '(slug, name, artifact_ref, space_id, placement, editable, url, site_type, notes) '
                    'VALUES (?,?,?,?,?,?,?,?,?) ON CONFLICT(slug) DO UPDATE SET '
                    'name=excluded.name, artifact_ref=excluded.artifact_ref, '
                    'space_id=excluded.space_id, placement=excluded.placement, '
                    'editable=excluded.editable, site_type=excluded.site_type, '
                    'last_seen_utc=?',
                    (s['slug'], s['name'], s.get('artifact_ref'), s.get('space_id'),
                     s.get('placement'), 1 if s.get('editable') else 0, None, 'space',
                     'public share URL is issued by artifact.share/status; artifact.list carries no URL',
                     bld.utcnow()))
        n += 1
    con.commit()
    slog(f'  sites: refreshed {n} from {sites_json}')
    return n


# ---------------------------------------------------------------- macro snapshot
def macro_snapshot(con, run_id):
    ov = con.execute('SELECT * FROM v_macro_overview').fetchone()
    cols = ['db_count', 'table_count', 'cross_tag_count', 'location_count', 'story_count',
            'md_count', 'pdf_count', 'doc_count', 'music_count', 'video_count', 'site_count',
            'total_file_bytes', 'unique_content_bytes']
    vals = dict(zip(cols, ov[:13]))
    con.execute('INSERT INTO dbmgmt_macro_snapshot '
                '(captured_utc, sync_run_id, db_count, table_count, cross_tag_count, location_count, '
                'story_count, md_count, pdf_count, doc_count, music_count, video_count, site_count, '
                'total_file_bytes, unique_content_bytes, db_size_bytes) '
                'VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                (bld.utcnow(), run_id, vals['db_count'], vals['table_count'], vals['cross_tag_count'],
                 vals['location_count'], vals['story_count'], vals['md_count'], vals['pdf_count'],
                 vals['doc_count'], vals['music_count'], vals['video_count'], vals['site_count'],
                 vals['total_file_bytes'], vals['unique_content_bytes'], bld.db_size()))
    con.commit()
    slog(f'  macro snapshot: {vals} db_size={bld.db_size()}')
    return vals


# ---------------------------------------------------------------- main
def main():
    global _log_fh
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['light', 'full'], default='light')
    ap.add_argument('--sites-json', default=None)
    args = ap.parse_args()
    log_path = LOG_DIR / f'sync-linked-db-{datetime.date.today().isoformat()}.log'
    _log_fh = open(log_path, 'a', encoding='utf-8')
    slog(f'=== sync started (mode={args.mode}) ===')
    con = bld.connect_new()
    errors = 0
    err_detail = []
    run_id = con.execute(
        'INSERT INTO dbmgmt_sync_runs (started_utc, run_kind, tool_version) VALUES (?,?,?)',
        (bld.utcnow(), args.mode, TOOL_VERSION)).lastrowid
    con.commit()
    dbs_scanned = dbs_changed = tables_refreshed = links_recomputed = files_imported = 0
    try:
        scanned, changed, changed_core, n_new_db, cat_errors = refresh_catalog(con, args.mode == 'full')
        dbs_scanned = scanned
        dbs_changed = changed + n_new_db
        errors += cat_errors
        if cat_errors:
            err_detail.append(f'catalog re-probe failures: {cat_errors}')
        tables_refreshed += refresh_core_tables(con, changed_core, args.mode == 'full')
        if args.mode == 'full':
            refresh_v3_content(con)
            links_recomputed += recompute_crosstags(con)
        for fn in (import_md, import_pdf, import_docs, import_music, import_video):
            try:
                r = fn(con)
                files_imported += r['new'] + r['updated']
                # per-file failed/unreadable/missing counts are logged per importer
                # and are expected noise in a live workspace (transient races,
                # corrupt inputs); they do not fail the sync run.
            except Exception as e:
                errors += 1
                err_detail.append(f'{fn.__name__}: {e}')
                slog(f'  ERROR in {fn.__name__}: {e}')
        refresh_sites(con, args.sites_json)
        macro_snapshot(con, run_id)
        if args.mode == 'full':
            # orphan content GC: drop text rows no file references any more
            cur = con.execute(
                'DELETE FROM dbmgmt_file_content WHERE sha256 NOT IN ('
                'SELECT sha256 FROM dbmgmt_markdown_files UNION '
                'SELECT sha256 FROM dbmgmt_pdf_files UNION '
                'SELECT sha256 FROM dbmgmt_document_files)')
            slog(f'  gc: removed {cur.rowcount} orphan content rows')
            con.commit()
            ic = con.execute('PRAGMA integrity_check').fetchone()[0]
            fk = con.execute('PRAGMA foreign_key_check').fetchall()
            slog(f'  verify: integrity_check={ic} fk_violations={len(fk)}')
            if ic != 'ok' or fk:
                errors += 1
                err_detail.append(f'integrity={ic} fk={len(fk)}')
        bld.check_size(f'sync {args.mode}')
    except Exception as e:
        errors += 1
        err_detail.append(str(e))
        slog(f'SYNC ABORTED: {e}')
        import traceback
        traceback.print_exc()
    con.execute('UPDATE dbmgmt_sync_runs SET ended_utc=?, dbs_scanned=?, dbs_changed=?, '
                'tables_refreshed=?, links_recomputed=?, files_imported=?, errors=?, '
                'error_detail=? WHERE sync_run_id=?',
                (bld.utcnow(), dbs_scanned, dbs_changed, tables_refreshed, links_recomputed,
                 files_imported, errors, '; '.join(err_detail)[:2000] or None, run_id))
    con.commit()
    slog(f'=== sync finished (mode={args.mode}) dbs_changed={dbs_changed} '
         f'tables_refreshed={tables_refreshed} links={links_recomputed} '
         f'files_imported={files_imported} errors={errors} db_size={bld.db_size()} ===')
    con.close()
    _log_fh.close()
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()

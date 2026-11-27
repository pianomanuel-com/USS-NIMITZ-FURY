#!/usr/bin/env python3
"""Supplemental pass: index media files missed by the first build because
SKIP_DIRS pruned every directory named 'photos' at any depth
(bridge-site/photos, ship-site/photos, bridge-site-preview/photos).
Only inserts paths not already in the DB. No copying (generated site
assets stay referenced in place)."""
import hashlib
import json
import os
import sqlite3
import subprocess
from datetime import datetime, timezone

HOME = os.path.expanduser('~')
WS = os.path.join(HOME, 'workspace')
PHOTOS_TOP = os.path.join(WS, 'photos')
DB_PATH = os.path.join(PHOTOS_TOP, 'photos-2026-11-22.db')
IMG_EXTS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.heic', '.heif',
            '.tif', '.tiff', '.bmp', '.avif'}
VID_EXTS = {'.mp4', '.mov', '.m4v', '.avi', '.mkv', '.wmv', '.3gp'}
SKIP_NAMES = {'backups', '.git', 'node_modules', '__pycache__'}
GENERATED_PREFIXES = (
    'ts-spaces/', 'bridge-site', 'ship-site/', '.hatch-browser/',
    'space-versions/', 'space_data/', 'feed/', 'onboarding_tour/',
    'self_improvement/', 'tts-player/', 'demo-video/', 'ship-layout-v1/',
    'social/', 'investor-package/', 'goals/', 'business/', 'consolidation/',
    'imagine_media/', 'avatars/',
)


def category_for(rel):
    if '/.src/' in rel or 'artifacts-backup' in rel:
        return 'artifact'
    if rel.startswith('user/media_library') or rel.startswith('user/files'):
        return 'personal'
    if rel.startswith('.jarvis/mac-archive-pull'):
        return 'personal'
    if rel.startswith(('drawing/', 'remarkable-art/')):
        return 'personal'
    if '/' not in rel:
        return 'personal'
    if rel.startswith('your_files/'):
        return 'personal'
    if rel.startswith(GENERATED_PREFIXES):
        return 'generated'
    return 'other'


def source_for(rel):
    if rel.startswith('.jarvis/mac-archive-pull'):
        return 'macbook_pro_m1'
    if rel.startswith('user/media_library'):
        return 'iphone_uploads'
    if rel.startswith('user/files'):
        return 'user_uploads'
    if rel.startswith('your_files'):
        return 'your_files'
    return 'local_workspace'


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def image_meta(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            w, h = im.size
            dt = None
            try:
                exif = im._getexif() or {}
                raw = exif.get(36867) or exif.get(306)
                if raw:
                    dt = datetime.strptime(str(raw), '%Y:%m:%d %H:%M:%S').isoformat()
            except Exception:
                pass
            return w, h, dt
    except Exception:
        return None, None, None


def video_meta(path):
    try:
        out = subprocess.run(
            ['ffprobe', '-v', 'quiet', '-print_format', 'json',
             '-show_streams', '-show_format', path],
            capture_output=True, text=True, timeout=120)
        data = json.loads(out.stdout)
        w = h = dur = None
        for s in data.get('streams', []):
            if s.get('codec_type') == 'video':
                w, h = s.get('width'), s.get('height')
                break
        fmt = data.get('format', {})
        if fmt.get('duration'):
            dur = float(fmt['duration'])
        return w, h, dur
    except Exception:
        return None, None, None


def main():
    conn = sqlite3.connect(DB_PATH)
    known = {r[0] for r in conn.execute('SELECT original_path FROM photos')}
    print(f'paths already in DB: {len(known)}', flush=True)
    now = datetime.now(timezone.utc).isoformat()
    new_rows = []
    walked = 0
    for dirpath, dirnames, filenames in os.walk(WS):
        # Skip ONLY the top-level output dir by full path, not by name.
        dirnames[:] = [d for d in dirnames
                       if d not in SKIP_NAMES
                       and os.path.join(dirpath, d) != PHOTOS_TOP]
        for f in filenames:
            ext = os.path.splitext(f)[1].lower()
            if ext not in IMG_EXTS and ext not in VID_EXTS:
                continue
            walked += 1
            p = os.path.join(dirpath, f)
            if p in known:
                continue
            rel = os.path.relpath(p, WS)
            kind = 'photo' if ext in IMG_EXTS else 'video'
            try:
                size = os.path.getsize(p)
                mtime = datetime.fromtimestamp(
                    os.path.getmtime(p), tz=timezone.utc).isoformat()
            except OSError:
                continue
            digest = sha256_file(p)
            if kind == 'photo':
                w, h, dt = image_meta(p)
                dur = None
            else:
                w, h, dur = video_meta(p)
                dt = None
            new_rows.append((source_for(rel), p, None, os.path.basename(p),
                             ext, kind, category_for(rel), size, w, h, dur,
                             dt, mtime, digest, 'indexed_local', None, None,
                             'supplemental pass: recovered from pruned photos/ subdir'))
    print(f'walked {walked} media files, {len(new_rows)} new', flush=True)
    conn.executemany(
        '''INSERT INTO photos (source, original_path, drive_id, filename,
           ext, kind, category, size_bytes, width, height, duration_sec,
           date_taken, date_modified, sha256, import_status, imported_path,
           imported_at, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
        new_rows)
    conn.commit()
    # Re-mark duplicates across the whole DB (record only).
    dup_groups = conn.execute(
        'SELECT sha256, COUNT(*) c FROM photos WHERE sha256 IS NOT NULL '
        'GROUP BY sha256 HAVING c > 1').fetchall()
    dup_rows = 0
    for (digest, c) in dup_groups:
        ids = [r[0] for r in conn.execute(
            'SELECT id FROM photos WHERE sha256=? ORDER BY id', (digest,))]
        first = ids[0]
        for other in ids[1:]:
            cur = conn.execute('SELECT notes FROM photos WHERE id=?', (other,)).fetchone()
            if cur and 'duplicate_of' not in (cur[0] or ''):
                conn.execute(
                    'UPDATE photos SET notes = COALESCE(notes,\'\') || ? WHERE id=?',
                    (f' duplicate_of=#{first};', other))
                dup_rows += 1
    conn.commit()
    print(f'added {len(new_rows)} rows; dup groups now {len(dup_groups)}, '
          f'{dup_rows} newly marked duplicate rows', flush=True)
    total = conn.execute('SELECT COUNT(*) FROM photos').fetchone()[0]
    print('TOTAL ROWS:', total)
    print('integrity_check:', conn.execute('PRAGMA integrity_check').fetchone()[0])
    for r in conn.execute(
            'SELECT source, kind, category, import_status, COUNT(*), '
            'COALESCE(SUM(size_bytes),0) FROM photos '
            'GROUP BY source, kind, category, import_status ORDER BY 1,2,3,4'):
        print(r)
    conn.close()


if __name__ == '__main__':
    main()

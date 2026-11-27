#!/usr/bin/env python3
"""Build Robert's photo database: inventory all local photos/videos,
copy personal sets into ~/workspace/photos/imported/, download the
Drive photo/video set, and record everything in a SQLite DB.

Copy-only, local-only. Nothing deleted, nothing published.
"""
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone

HOME = os.path.expanduser('~')
WS = os.path.join(HOME, 'workspace')
PHOTOS_DIR = os.path.join(WS, 'photos')
IMPORTED = os.path.join(PHOTOS_DIR, 'imported')
DB_PATH = os.path.join(PHOTOS_DIR, 'photos-2026-11-22.db')
DRIVE_INV = os.path.join(WS, 'drive-reindex-2026-11-22', 'INVENTORY-2026-11-22.jsonl')

IMG_EXTS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.heic', '.heif',
            '.tif', '.tiff', '.bmp', '.avif'}
VID_EXTS = {'.mp4', '.mov', '.m4v', '.avi', '.mkv', '.wmv', '.3gp'}
SKIP_DIRS = {'backups', '.git', 'node_modules', '__pycache__', 'photos'}
# Copy personal videos only up to this size; bigger ones stay referenced.
COPY_VIDEO_MAX = 500 * 1024 * 1024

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
    """(width, height, date_taken) via PIL; None fields on failure."""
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
    """(width, height, duration_sec) via ffprobe; None fields on failure."""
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


def init_db(conn):
    conn.executescript('''
        CREATE TABLE IF NOT EXISTS sources (
            source TEXT PRIMARY KEY,
            kind TEXT,
            status TEXT,
            total_files INTEGER,
            total_bytes INTEGER,
            notes TEXT
        );
        CREATE TABLE IF NOT EXISTS photos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT,
            original_path TEXT,
            drive_id TEXT,
            filename TEXT,
            ext TEXT,
            kind TEXT,
            category TEXT,
            size_bytes INTEGER,
            width INTEGER,
            height INTEGER,
            duration_sec REAL,
            date_taken TEXT,
            date_modified TEXT,
            sha256 TEXT,
            import_status TEXT,
            imported_path TEXT,
            imported_at TEXT,
            notes TEXT
        );
        CREATE INDEX IF NOT EXISTS idx_photos_sha ON photos(sha256);
        CREATE INDEX IF NOT EXISTS idx_photos_source ON photos(source);
        CREATE INDEX IF NOT EXISTS idx_photos_cat ON photos(category);
    ''')
    conn.commit()


def main():
    os.makedirs(IMPORTED, exist_ok=True)
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)
    now = datetime.now(timezone.utc).isoformat()

    # ---------- Stage 1: local workspace walk ----------
    walked = []
    for dirpath, dirnames, filenames in os.walk(WS):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            ext = os.path.splitext(f)[1].lower()
            if ext in IMG_EXTS or ext in VID_EXTS:
                walked.append(os.path.join(dirpath, f))
    print(f'walk found {len(walked)} local media files', flush=True)

    rows = []
    copied = 0
    copy_bytes = 0
    referenced_big = 0
    for i, p in enumerate(sorted(walked)):
        rel = os.path.relpath(p, WS)
        ext = os.path.splitext(p)[1].lower()
        kind = 'photo' if ext in IMG_EXTS else 'video'
        cat = category_for(rel)
        src = source_for(rel)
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
        status = 'indexed_local'
        imported_path = None
        notes = ''
        # Copy personal sets; big videos stay referenced in place.
        if cat == 'personal':
            if kind == 'video' and size > COPY_VIDEO_MAX:
                status = 'indexed_local'
                notes = 'reference only: video over 500MB, copy staged for his tap'
                referenced_big += 1
            else:
                dest = os.path.join(IMPORTED, src, rel)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copy2(p, dest)
                if sha256_file(dest) == digest:
                    status = 'imported'
                    imported_path = os.path.relpath(dest, WS)
                    copied += 1
                    copy_bytes += size
                else:
                    status = 'copy_failed'
                    notes = 'copy hash mismatch'
        rows.append((src, p, None, os.path.basename(p), ext, kind, cat, size,
                     w, h, dur, dt, mtime, digest, status, imported_path,
                     now if status == 'imported' else None, notes))
        if (i + 1) % 2000 == 0:
            print(f'  ...{i + 1}/{len(walked)}', flush=True)
    conn.executemany(
        '''INSERT INTO photos (source, original_path, drive_id, filename,
           ext, kind, category, size_bytes, width, height, duration_sec,
           date_taken, date_modified, sha256, import_status, imported_path,
           imported_at, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
        rows)
    conn.commit()
    print(f'local stage: {len(rows)} rows, {copied} copied '
          f'({copy_bytes / 1048576:.1f} MiB), {referenced_big} big videos referenced',
          flush=True)

    # ---------- Stage 2: Google Drive photo/video downloads ----------
    drive_items = []
    try:
        with open(DRIVE_INV) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                e = json.loads(line)
                mt = (e.get('mimeType') or '')
                if mt.startswith('image/') or mt.startswith('video/'):
                    drive_items.append(e)
    except FileNotFoundError:
        print('drive inventory not found, skipping stage 2', flush=True)
    print(f'drive stage: {len(drive_items)} items to download', flush=True)
    drive_dir = os.path.join(IMPORTED, 'google_drive')
    os.makedirs(drive_dir, exist_ok=True)
    drows = []
    for e in drive_items:
        fid = e.get('id')
        name = e.get('name') or fid
        mt = e.get('mimeType') or ''
        expected = int(e.get('size') or 0)
        kind = 'photo' if mt.startswith('image/') else 'video'
        if 'IMG_1814' in name or 'TTS ROOM' in name or 'Surrender Hours' in name:
            cat = 'personal'
        elif name in ('disk-bar.png', 'archives-bar.png', 'status-pie.png',
                      'sprint-stack.png') or 'Phoenix_Flare' in name:
            cat = 'generated'
        else:
            cat = 'other'
        dest = os.path.join(drive_dir, name)
        status = 'download_failed'
        notes = ''
        digest = None
        w = h = dur = dt = None
        size = None
        try:
            r = subprocess.run(
                ['/opt/hatch/bin/hatch_gws_cli', 'drive', 'files', 'get',
                 '--params', json.dumps({'fileId': fid, 'alt': 'media'}),
                 '--output', dest],
                capture_output=True, text=True, timeout=600)
            if os.path.exists(dest):
                size = os.path.getsize(dest)
                if expected and size != expected:
                    notes = f'size mismatch: got {size}, inventory {expected}'
                    status = 'download_size_mismatch'
                else:
                    digest = sha256_file(dest)
                    if kind == 'photo':
                        w, h, dt = image_meta(dest)
                    else:
                        w, h, dur = video_meta(dest)
                    status = 'imported'
            else:
                notes = f'download produced no file: {r.stderr[:200]}'
        except Exception as ex:
            notes = f'download error: {ex}'
        mtime = None
        drows.append(('google_drive', f'drive:{fid}', fid, name,
                      os.path.splitext(name)[1].lower(), kind, cat, size,
                      w, h, dur, dt, mtime, digest, status,
                      os.path.relpath(dest, WS) if status == 'imported' else None,
                      now if status == 'imported' else None, notes))
        print(f'  drive {name}: {status}', flush=True)
    conn.executemany(
        '''INSERT INTO photos (source, original_path, drive_id, filename,
           ext, kind, category, size_bytes, width, height, duration_sec,
           date_taken, date_modified, sha256, import_status, imported_path,
           imported_at, notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
        drows)
    conn.commit()

    # ---------- Dedupe marking (record only, never delete) ----------
    cur = conn.execute(
        'SELECT sha256, COUNT(*) c FROM photos WHERE sha256 IS NOT NULL '
        'GROUP BY sha256 HAVING c > 1')
    dup_groups = cur.fetchall()
    dup_rows = 0
    for (digest, c) in dup_groups:
        ids = [r[0] for r in conn.execute(
            'SELECT id FROM photos WHERE sha256=? ORDER BY id', (digest,))]
        first = ids[0]
        for other in ids[1:]:
            conn.execute(
                'UPDATE photos SET notes = COALESCE(notes,\'\') || ? WHERE id=?',
                (f' duplicate_of=#{first};', other))
            dup_rows += 1
    conn.commit()
    print(f'dedupe: {len(dup_groups)} hash groups, {dup_rows} duplicate rows '
          f'(recorded only)', flush=True)

    # ---------- Source summary rows ----------
    summaries = [
        ('macbook_pro_m1', 'mac_documents_pull',
         'pulled', None, None,
         'Documents pull finished 15,742 files (Oct 2026). Desktop pull '
         'incomplete: Mac file server port 8445 down; resume needs server up.'),
        ('iphone_uploads', 'media_library_uploads',
         'indexed', None, None,
         'Uploaded library via media-library CLI: 156 photos, 2026-09-08 to '
         '2026-10-02, all described. iPhone Photos app has no device command '
         'route (photos.search not advertised); live library counts need '
         'his hands in the Photos app or iCloud.'),
        ('icloud_photos', 'icloud',
         'pending_his_hands', 208563, None,
         'LAST KNOWN Sep 18, 2026: 188,960 photos + 19,569 videos + 34 other '
         'items. iCloud Photos was disabled with a 13-day deletion countdown; '
         'Robert re-enabled Sync this iPhone ~17:22 Sep 18, status '
         '"Restoring...". Deadline in the goal file is STALE (Sep 18-20); '
         'current status unverified — check iCloud Photos / iPhone Settings. '
         'Full originals cannot fit on this VM (65G free).'),
        ('ipad', 'device', 'pending_offline', None, None,
         'iPad Pro 12.9 offline since Nov 17, 2026. Photos app not reachable '
         'from here; pull needs the iPad online or via iCloud.'),
        ('macbook_desktop', 'mac_file_server',
         'pending_server_down', None, None,
         'Mac file server port 8445 down; Desktop pull incomplete (154 photos '
         'and 24 videos already local from partial pull). Resume needs server up.'),
        ('google_drive', 'drive', 'imported', None, None,
         'Drive reindex Nov 22: 27 images + 2 videos.'),
        ('onedrive', 'cloud', 'no_route', None, None,
         'No OneDrive route on this machine; needs his browser sign-in.'),
    ]
    for s in summaries:
        conn.execute(
            'INSERT OR REPLACE INTO sources (source, kind, status, total_files,'
            ' total_bytes, notes) VALUES (?,?,?,?,?,?)', s)
    for (src,) in conn.execute('SELECT DISTINCT source FROM photos'):
        n, b = conn.execute(
            'SELECT COUNT(*), COALESCE(SUM(size_bytes),0) FROM photos '
            'WHERE source=?', (src,)).fetchone()
        conn.execute(
            'UPDATE sources SET total_files=?, total_bytes=? WHERE source=?',
            (n, b, src))
    conn.commit()

    # ---------- Final stats ----------
    total = conn.execute('SELECT COUNT(*) FROM photos').fetchone()[0]
    print('=== FINAL ===')
    for r in conn.execute(
            'SELECT source, kind, category, import_status, COUNT(*), '
            'COALESCE(SUM(size_bytes),0) FROM photos '
            'GROUP BY source, kind, category, import_status ORDER BY 1,2,3,4'):
        print(r)
    print('TOTAL ROWS:', total)
    print('DB:', DB_PATH, os.path.getsize(DB_PATH), 'bytes')
    ok = conn.execute('PRAGMA integrity_check').fetchone()[0]
    print('integrity_check:', ok)
    conn.close()


if __name__ == '__main__':
    main()

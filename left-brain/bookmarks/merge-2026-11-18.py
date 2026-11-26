#!/usr/bin/env python3
"""Merge all on-file bookmark sources into one canonical set (Nov 18, 2026).
Read-only on sources; writes only new dated outputs. No network, no live stores.
"""
import json, os, sys, hashlib
from html.parser import HTMLParser
from urllib.parse import urlsplit, urlunsplit

WS = os.path.expanduser('~/workspace')

# (label, path, kind) in FIRST-SEEN priority order.
SOURCES = [
    ('own-vm Oct14 merge', f'{WS}/own-vm/bookmarks.html', 'html'),
    ('master Oct20 v1', f'{WS}/bookmarks/cleaned-2026-10-20/bookmarks-master-2026-10-20-v1.json', 'flatjson'),
    ('canonical Oct14', f'{WS}/bookmarks/bookmarks-canonical.json', 'flatjson'),
    ('safari backup Oct09', f'{WS}/bookmarks/backups/safari-bookmarks-2026-10-09.json', 'flatjson'),
    ('backup Oct11', f'{WS}/bookmarks/backups/bookmarks-2026-10-11.json', 'flatjson'),
    ('backup Oct09', f'{WS}/bookmarks/backups/bookmarks-2026-10-09.json', 'flatjson'),
    ('pre-merge bak Oct11', f'{WS}/bookmarks/bookmarks-canonical.json.pre-merge-2026-10-11.bak', 'flatjson'),
    ('quarantine bak Oct10', f'{WS}/SANDBOX/quarantine-2026-10-10/bookmarks/bookmarks-canonical.json.bak-2026-10-10', 'flatjson'),
    ('chrome export Sep11', f'{WS}/user/files/backup-Chrome-P1-Bookmarks-20260911-213144.json', 'chromejson'),
    ('chrome cleaned copy', f'{WS}/user/files/Bookmarks.cleaned_copy.json', 'chromejson'),
    ('cleaned Sep30 json', f'{WS}/bookmarks/bookmarks-cleaned.json', 'chromejson'),
    ('Bookmarks.html Sep21', f'{WS}/user/files/Bookmarks.html', 'html'),
    ('Bookmarks-2.html Oct10', f'{WS}/user/files/Bookmarks-2.html', 'html'),
    ('Bookmarks_copy_5_1_2rt3', f'{WS}/user/files/Bookmarks_copy_5_1_2rt3.html', 'html'),
    ('clean Sep21 html', f'{WS}/your_files/bookmarks-clean-2026-09-21.html', 'html'),
    ('edge-chrome Oct10', f'{WS}/your_files/bookmarks-for-edge-chrome-2026-10-10.html', 'html'),
    ('cleaned Sep30 html', f'{WS}/bookmarks/bookmarks-cleaned.html', 'html'),
    ('basics.html', f'{WS}/bookmarks/basics.html', 'html'),
    ('edge clean Oct09', f'{WS}/mac-home-mirror/Desktop/Edge-Bookmarks-Clean-2026-10-09.html', 'html'),
    ('zip Safari export Oct10', '/tmp/bkm-zip/Bookmarks.html', 'html'),
    ('zip ReadingList Oct10', '/tmp/bkm-zip/ReadingList.html', 'html'),
    ('safari export Oct08', f'{WS}/user/files/safari_export/Safari Export 2026-10-08/Bookmarks.html', 'html'),
    ('own-vm pre-merge bak', f'{WS}/own-vm/bookmarks-backup-20261014-0331-pre-safari-merge.html', 'html'),
    ('master Oct20 html', f'{WS}/bookmarks/cleaned-2026-10-20/bookmarks-master-2026-10-20-v1.html', 'html'),
    ('root flat html', f'{WS}/Root/All my Files Robert/bookmarks/all-bookmarks-flat.html', 'html'),
    ('root by-year html', f'{WS}/Root/All my Files Robert/bookmarks/bookmarks-by-year.html', 'html'),
    ('root pianomanuel html', f'{WS}/Root/All my Files Robert/bookmarks/pianomanuel-bookmark.html', 'html'),
    ('root flat chrome', f'{WS}/Root/All my Files Robert/bookmarks/all-bookmarks-flat-chrome.json', 'chromejson'),
    ('root by-year chrome', f'{WS}/Root/All my Files Robert/bookmarks/bookmarks-by-year-chrome.json', 'chromejson'),
    ('root pianomanuel chrome', f'{WS}/Root/All my Files Robert/bookmarks/pianomanuel-bookmark-chrome.json', 'chromejson'),
]

SKIP_SCHEMES = ('javascript:', 'data:', 'about:', 'place:')

def normalize(url):
    """Conservative: lowercase scheme/host, drop default ports, '/' for empty path."""
    url = url.strip()
    try:
        p = urlsplit(url)
    except Exception:
        return None
    scheme = p.scheme.lower()
    if not scheme:
        return None
    host = p.hostname.lower() if p.hostname else ''
    port = p.port
    if (scheme == 'http' and port == 80) or (scheme == 'https' and port == 443):
        port = None
    netloc = host
    if p.username:
        auth = p.username + ((':' + p.password) if p.password else '') + '@'
        netloc = auth + netloc
    if port:
        netloc += ':' + str(port)
    path = p.path or '/'
    return urlunsplit((scheme, netloc, path, p.query, p.fragment))

def valid(url):
    if not url:
        return False
    low = url.strip().lower()
    if low.startswith(SKIP_SCHEMES):
        return False
    return normalize(url) is not None

class NetscapeParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []          # folder path stack
        self.entries = []
        self._in_a = False
        self._a_href = None
        self._a_text = []
        self._in_h3 = False
        self._h3_text = []
        self._pending_folder = None
        self._dl_depth = 0
    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t == 'dl':
            self._dl_depth += 1
            if self._pending_folder is not None:
                self.stack.append(self._pending_folder)
                self._pending_folder = None
        elif t == 'h3':
            self._in_h3 = True; self._h3_text = []
        elif t == 'a':
            d = dict(attrs)
            self._in_a = True
            self._a_href = d.get('href', '')
            self._a_text = []
    def handle_endtag(self, tag):
        t = tag.lower()
        if t == 'dl':
            self._dl_depth -= 1
            if self.stack:
                self.stack.pop()
        elif t == 'h3':
            self._in_h3 = False
            self._pending_folder = ''.join(self._h3_text).strip()
        elif t == 'a':
            if self._in_a:
                title = ''.join(self._a_text).strip()
                self.entries.append((self._a_href, title, list(self.stack)))
            self._in_a = False; self._a_href = None
    def handle_data(self, data):
        if self._in_a:
            self._a_text.append(data)
        elif self._in_h3:
            self._h3_text.append(data)

def parse_html(path):
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        raw = f.read()
    p = NetscapeParser()
    p.feed(raw)
    return [(u, t, folder) for (u, t, folder) in p.entries]

def parse_flatjson(path):
    d = json.load(open(path, encoding='utf-8'))
    out = []
    for e in d:
        folder = e.get('folder', '') or ''
        # canonical uses ' / ', master uses '/'
        if ' / ' in folder:
            parts = [s for s in folder.split(' / ')]
        elif '/' in folder:
            parts = [s for s in folder.split('/')]
        else:
            parts = [folder] if folder else []
        out.append((e.get('url', ''), e.get('title', ''), parts))
    return out

def parse_chromejson(path):
    d = json.load(open(path, encoding='utf-8'))
    out = []
    names = {'bookmark_bar': 'Bookmarks Bar', 'other': 'Other Bookmarks', 'synced': 'Mobile Bookmarks'}
    def walk(node, folder):
        if node.get('type') == 'url':
            out.append((node.get('url', ''), node.get('name', ''), list(folder)))
        elif node.get('type') == 'folder':
            sub = folder + [node.get('name', '')]
            for c in node.get('children', []):
                walk(c, sub)
    for root_key, root in d.get('roots', {}).items():
        base = [names.get(root_key, root_key)]
        for c in root.get('children', []):
            walk(c, base)
    return out

PARSERS = {'html': parse_html, 'flatjson': parse_flatjson, 'chromejson': parse_chromejson}

def main():
    canonical = {}   # norm_url -> {title, folder(tuple), sources[], first_source}
    conflicts = []   # {url, kept_title, kept_folder, alt_title, alt_folder, source}
    stats = []
    total_raw = 0
    total_invalid = 0
    for label, path, kind in SOURCES:
        if not os.path.exists(path):
            stats.append((label, path, 'MISSING', 0, 0, 0))
            continue
        try:
            entries = PARSERS[kind](path)
        except Exception as e:
            stats.append((label, path, f'PARSE ERROR: {e}', 0, 0, 0))
            continue
        raw = len(entries)
        invalid = 0
        new = 0
        seen_here = set()
        for url, title, folder in entries:
            if not valid(url):
                invalid += 1
                continue
            n = normalize(url)
            folder_t = tuple(x for x in folder if x != '')
            if n in seen_here:
                continue
            seen_here.add(n)
            if n not in canonical:
                canonical[n] = {'title': title, 'folder': folder_t, 'sources': [label], 'first': label}
                new += 1
            else:
                rec = canonical[n]
                if label not in rec['sources']:
                    rec['sources'].append(label)
                if title != rec['title'] or folder_t != rec['folder']:
                    conflicts.append({'url': n, 'kept_title': rec['title'],
                                      'kept_folder': ' / '.join(rec['folder']),
                                      'alt_title': title, 'alt_folder': ' / '.join(folder_t),
                                      'source': label})
        total_raw += raw
        total_invalid += invalid
        stats.append((label, path, 'ok', raw, new, invalid))

    # Folder inventory (all paths incl. intermediate)
    folders = set()
    for rec in canonical.values():
        for i in range(1, len(rec['folder']) + 1):
            folders.add(rec['folder'][:i])
    # Folder order: first-seen
    folder_order = []
    seen_f = set()
    for rec in canonical.values():
        for i in range(1, len(rec['folder']) + 1):
            if rec['folder'][:i] not in seen_f:
                seen_f.add(rec['folder'][:i])
                folder_order.append(rec['folder'][:i])

    outdir = f'{WS}/bookmarks'
    json_path = f'{outdir}/bookmarks-canonical-2026-11-18.json'
    html_path = f'{outdir}/bookmarks-canonical-2026-11-18.html'
    conf_path = f'{outdir}/bookmarks-conflicts-2026-11-18.json'
    for p in (json_path, html_path, conf_path):
        assert not os.path.exists(p), f'would overwrite {p}'

    items = []
    for n, rec in canonical.items():
        items.append({'title': rec['title'], 'url': n,
                      'folder': ' / '.join(rec['folder']),
                      'sources': rec['sources']})
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(items, f, ensure_ascii=False, indent=1)

    import html as htmllib
    # Build nested tree preserving first-seen order
    root = {'_folders': {}, '_order': [], '_links': []}
    def ensure(path_t):
        node = root
        for part in path_t:
            if part not in node['_folders']:
                node['_folders'][part] = {'_folders': {}, '_order': [], '_links': []}
                node['_order'].append(part)
            node = node['_folders'][part]
        return node
    for n, rec in canonical.items():
        ensure(rec['folder'])['_links'].append((rec['title'], n))
    lines = ['<!DOCTYPE NETSCAPE-Bookmark-file-1>',
             '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
             '<TITLE>Bookmarks</TITLE>', '<H1>Bookmarks</H1>', '<DL><p>']
    def emit(node, indent):
        for part in node['_order']:
            lines.append(' ' * indent + f'<DT><H3>{htmllib.escape(part)}</H3>')
            lines.append(' ' * indent + '<DL><p>')
            emit(node['_folders'][part], indent + 4)
            lines.append(' ' * indent + '</DL><p>')
        for title, url in node['_links']:
            lines.append(' ' * indent + f'<DT><A HREF="{htmllib.escape(url, quote=True)}">{htmllib.escape(title)}</A>')
    emit(root, 4)
    lines.append('</DL><p>')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

    with open(conf_path, 'w', encoding='utf-8') as f:
        json.dump(conflicts, f, ensure_ascii=False, indent=1)

    # Verification: re-parse outputs
    v_entries = parse_html(html_path)
    v_urls = set()
    for u, t, fo in v_entries:
        if valid(u):
            v_urls.add(normalize(u))
    v_json = json.load(open(json_path, encoding='utf-8'))
    v_json_urls = set(normalize(e['url']) for e in v_json)

    report = {
        'stats': [{'label': s[0], 'path': s[1], 'status': s[2], 'raw': s[3], 'new': s[4], 'invalid': s[5]} for s in stats],
        'total_raw': total_raw, 'total_invalid': total_invalid,
        'unique_links': len(canonical),
        'duplicates_removed': total_raw - total_invalid - len(canonical),
        'folders': len(folders),
        'conflicts': len(conflicts),
        'verify_html_links': len(v_urls), 'verify_json_links': len(v_json_urls),
        'verify_match': v_urls == v_json_urls,
        'verify_html_raw': len(v_entries),
        'json_path': json_path, 'html_path': html_path, 'conf_path': conf_path,
        'folder_names': sorted(' / '.join(f) for f in folders),
    }
    with open('/tmp/bkm-merge-report.json', 'w') as f:
        json.dump(report, f, indent=1)
    print(json.dumps({k: v for k, v in report.items() if k not in ('folder_names', 'stats')}, indent=1))
    print('SOURCES:')
    for s in stats:
        print(f"  {s[0]}: {s[2]} raw={s[3]} new={s[4]} invalid={s[5]}")

if __name__ == '__main__':
    main()

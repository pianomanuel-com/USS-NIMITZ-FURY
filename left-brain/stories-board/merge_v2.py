#!/usr/bin/env python3
"""Merge the full Jira export (3 CSVs, 2026-10-20) into stories corpus v2.
Jira is source of record. Local v1 detail merges as provenance only.
Outputs: all-stories-v2.json + prints stats for INVENTORY-v2.md."""
import csv, glob, json, re
from collections import Counter
from datetime import datetime

DL = sorted(glob.glob('/home/hatch/workspace/browser_downloads/sess-1565752589/*.csv'))
OLD = json.load(open('/home/hatch/workspace/stories-board/all-stories.json'))
M500CSV = list(csv.DictReader(open('/home/hatch/workspace/mission500/mission500-stories.csv')))

def parse_dt(s):
    if not s or not s.strip():
        return None, None
    s = s.strip()
    for fmt in ('%d/%b/%y %I:%M %p', '%d/%b/%y %H:%M', '%d/%b/%Y %I:%M %p'):
        try:
            return datetime.strptime(s, fmt).strftime('%Y-%m-%dT%H:%M:%S'), s
        except ValueError:
            pass
    return None, s

def load_jira(path):
    with open(path, newline='', encoding='utf-8-sig') as fh:
        rdr = csv.reader(fh)
        header = next(rdr)
        rows = list(rdr)
    def idx(name):
        return header.index(name) if name in header else None
    def idxs(name):
        return [i for i, c in enumerate(header) if c == name]
    I = {n: idx(n) for n in ['Summary', 'Issue key', 'Issue id', 'Issue Type', 'Status',
                             'Priority', 'Resolution', 'Assignee', 'Reporter', 'Creator',
                             'Created', 'Updated', 'Resolved', 'Due date', 'Description',
                             'Parent key', 'Parent summary', 'Status category']}
    LBL, CMT, SPR = idxs('Labels'), idxs('Comment'), idxs('Sprint')
    out = []
    for r in rows:
        g = lambda n: (r[I[n]].strip() if I[n] is not None and r[I[n]] else None)
        labels, seen = [], set()
        for i in LBL:
            v = r[i].strip()
            if v and v not in seen:
                seen.add(v); labels.append(v)
        comments = [r[i].strip() for i in CMT if r[i].strip()]
        sprints = []
        for i in SPR:
            v = r[i].strip()
            if v and v not in sprints:
                sprints.append(v)
        created, created_raw = parse_dt(g('Created'))
        updated, updated_raw = parse_dt(g('Updated'))
        resolved, _ = parse_dt(g('Resolved'))
        due, _ = parse_dt(g('Due date'))
        rec = {
            'key': g('Issue key'),
            'jira_id': g('Issue id'),
            'summary': g('Summary'),
            'title': g('Summary'),
            'type': g('Issue Type'),
            'status': g('Status'),
            'status_category': g('Status category'),
            'priority': g('Priority'),
            'labels': labels,
            'assignee': g('Assignee'),
            'reporter': g('Reporter'),
            'creator': g('Creator'),
            'created': created, 'created_raw': created_raw,
            'updated': updated, 'updated_raw': updated_raw,
            'resolved': resolved,
            'due_date': due,
            'resolution': g('Resolution'),
            'parent_key': g('Parent key'),
            'parent_summary': g('Parent summary'),
            'epic_key': None,  # derived below
            'description': g('Description'),
            'sprints': sprints,
            'comments': comments,
            'source_of_record': 'jira',
            'source': 'jira-export-2026-10-20 :: ' + path.split('/')[-1],
        }
        out.append(rec)
    return out

jira = []
for f in DL:
    jira += load_jira(f)
assert len(jira) == 1153, len(jira)
by_key = {r['key']: r for r in jira}
assert len(by_key) == 1153

# derived epic_key: parent is an Epic in the dataset
for r in jira:
    pk = r['parent_key']
    if pk and pk in by_key and by_key[pk]['type'] == 'Epic':
        r['epic_key'] = pk

# --- M500 matching: exact summary match to mission500 CSV ---
csv_by_summary = {row['Summary']: (i, row) for i, row in enumerate(M500CSV)}
old_m500 = {}
for r in OLD:
    if r.get('key') is None and not str(r.get('status', '')).startswith('DRAFT'):
        old_m500[r['title']] = r

m500_stats = {'exact': 0, 'unmatched': []}
for r in jira:
    if 'mission500' not in r['labels']:
        continue
    hit = csv_by_summary.get(r['summary'])
    if hit is None:
        m500_stats['unmatched'].append(r['key'])
        r['m500'] = {'match': None, 'confidence': 'unmatched'}
        continue
    i, crow = hit
    m500_stats['exact'] += 1
    old = old_m500.get(r['summary'], {})
    r['m500'] = {
        'match': 'exact summary match vs mission500/mission500-stories.csv',
        'confidence': 'exact',
        'csv_row': i + 1,
        'domain': old.get('domain'),
        'layer': old.get('layer'),
        'type_facet': (r['summary'].rsplit(': ', 1)[-1] if ': ' in r['summary'] else None),
        'csv_labels': [x.strip() for x in (crow.get('Labels') or '').split(',') if x.strip()],
    }

# --- merge local-only detail from v1 keyed records as provenance ---
old_keyed = {r['key']: r for r in OLD if r.get('key')}
orphan_local_keys = sorted(set(old_keyed) - set(by_key))
for key, old in old_keyed.items():
    if key not in by_key:
        continue
    loc = {}
    for f in ('title', 'type', 'status', 'epic', 'domain', 'layer', 'side', 'priority', 'note', 'source'):
        v = old.get(f)
        if v not in (None, '', []):
            loc[f] = v
    loc['as_of'] = 'local sources, Oct 11-20, 2026 (pre-export snapshot)'
    by_key[key]['local_detail'] = loc

# --- drafts: carry over unchanged, tagged ---
drafts = []
for r in OLD:
    if str(r.get('status', '')).startswith('DRAFT'):
        d = dict(r)
        d['source_of_record'] = 'local-draft'
        drafts.append(d)
assert len(drafts) == 39, len(drafts)

jira.sort(key=lambda r: int(r['key'].split('-')[1]))
v2 = jira + drafts
with open('/home/hatch/workspace/stories-board/all-stories-v2.json', 'w') as fh:
    json.dump(v2, fh, indent=1, ensure_ascii=False)

# --- stats for inventory ---
print('TOTAL v2 records:', len(v2), '| jira:', len(jira), '| drafts:', len(drafts))
print('types:', dict(Counter(r['type'] for r in jira)))
print('statuses:', dict(Counter(r['status'] for r in jira)))
print('status_categories:', dict(Counter(r['status_category'] for r in jira)))
print('with description:', sum(1 for r in jira if r['description']))
print('with assignee:', sum(1 for r in jira if r['assignee']))
print('with parent_key:', sum(1 for r in jira if r['parent_key']))
print('with epic_key (parent is Epic):', sum(1 for r in jira if r['epic_key']))
print('with comments:', sum(1 for r in jira if r['comments']), '| total comments:', sum(len(r['comments']) for r in jira))
print('with sprints:', sum(1 for r in jira if r['sprints']))
print('with local_detail merged:', sum(1 for r in jira if 'local_detail' in r))
print('M500 exact matches:', m500_stats['exact'], '| unmatched:', m500_stats['unmatched'])
print('orphan local keys (in v1, not in Jira export):', orphan_local_keys)
nums = sorted(int(r['key'].split('-')[1]) for r in jira)
missing = [n for n in range(1, 1159) if n not in set(nums)]
print('missing key numbers 1..1158:', missing)
# labels frequency top
lc = Counter(l for r in jira for l in r['labels'])
print('distinct labels:', len(lc), '| top:', lc.most_common(8))
# created range
cr = [r['created'] for r in jira if r['created']]
print('created span:', min(cr), '->', max(cr))
print('unparsed dates:', sum(1 for r in jira if r['created'] is None))
import os
print('file size:', os.path.getsize('/home/hatch/workspace/stories-board/all-stories-v2.json'))

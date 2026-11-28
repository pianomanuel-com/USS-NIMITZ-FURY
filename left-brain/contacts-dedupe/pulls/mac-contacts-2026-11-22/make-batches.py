#!/usr/bin/env python3
"""Split the paste-only (missing from live pull) Mac names into worker batches.
Reads mac-analysis-2026-11-22.json (pasted_list_crosscheck.paste_only_names)
and writes batches/target-NN.txt (20 names each) + batches/_index.json.
The paste_only_names are normalized (lowercase, punctuation-stripped) forms;
workers query the live API with the ORIGINAL pasted spelling — so this script
also recovers the original spelling from pasted-list-2026-11-22.txt.
"""
import json, os, re
from collections import defaultdict

BASE = os.path.expanduser('~/workspace/contacts-dedupe/pulls/mac-contacts-2026-11-22')
OUT = os.path.join(BASE, 'batches')
os.makedirs(OUT, exist_ok=True)

def norm(s):
    s = (s or '').lower()
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    s = re.sub(r'[^a-z0-9\s@._+-]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

a = json.load(open(os.path.join(BASE, 'mac-analysis-2026-11-22.json')))
missing_norm = a['pasted_list_crosscheck']['paste_only_names']

# original spellings from the pasted list
orig_by_norm = {}
for line in open(os.path.join(BASE, 'pasted-list-2026-11-22.txt')):
    line = line.rstrip('\n')
    if not line.strip():
        continue
    orig_by_norm.setdefault(norm(line), line)

names = []
unmatched = []
for n in missing_norm:
    if n in orig_by_norm:
        names.append(orig_by_norm[n])
    else:
        unmatched.append(n)
print(f'missing unique names: {len(missing_norm)}; with original spelling: {len(names)}; unmatched: {len(unmatched)}')
if unmatched:
    print('unmatched sample:', unmatched[:10])

BATCH = 20
batches = [names[i:i + BATCH] for i in range(0, len(names), BATCH)]
index = {}
for i, b in enumerate(batches, 1):
    fn = f'target-{i:02d}.txt'
    with open(os.path.join(OUT, fn), 'w') as f:
        f.write('\n'.join(b) + '\n')
    index[fn] = {'count': len(b), 'first': b[0], 'last': b[-1],
                 'out': f'live/q-target-{i:02d}.json'}
json.dump(index, open(os.path.join(OUT, '_index.json'), 'w'), indent=1)
print(f'wrote {len(batches)} batch files to {OUT}')

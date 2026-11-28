#!/usr/bin/env python3
"""MacBook contacts — merge live letter slices + Nov 22 taxonomy analysis.
Read-only w.r.t. devices. Reuses the exact taxonomy functions from
~/workspace/contacts-dedupe/pulls/analyze-2026-11-22.py (exec of its
definition prefix, stopping before its module-level iPhone/iPad run).
"""
import json, glob, os, re, hashlib
from collections import defaultdict, Counter

BASE = os.path.expanduser('~/workspace/contacts-dedupe/pulls')
MACDIR = os.path.join(BASE, 'mac-contacts-2026-11-22')
LIVE = os.path.join(MACDIR, 'live')

# ---- reuse taxonomy functions from the Nov 22 analyzer ----
src = open(os.path.join(BASE, 'analyze-2026-11-22.py')).read()
prefix = src.split('iphone = analyze(')[0]
ns = {}
exec(prefix, ns)
analyze = ns['analyze']
contact_fields = ns['contact_fields']
fingerprint = ns['fingerprint']
norm_name = ns['norm_name']
name_tokens = ns['name_tokens']
norm_numbers = ns['norm_numbers']
norm_emails_set = ns['norm_emails_set']
protected_search = ns['protected_search']
load_pages = ns['load_pages']

# ---- load + merge live slices by platformId ----
slices = {}
for f in sorted(glob.glob(os.path.join(LIVE, '*.json'))):
    d = json.load(open(f))
    slices[os.path.basename(f)] = d

merged = {}          # platformId -> record (first seen)
seen_in = defaultdict(list)   # platformId -> [slice files]
variant_fps = defaultdict(set)  # platformId -> {fingerprints}
total_rows = 0
for fname, d in slices.items():
    for c in d.get('contacts', []):
        total_rows += 1
        pid = c.get('platformId') or c.get('contact_id')
        if not pid:
            continue
        seen_in[pid].append(fname)
        variant_fps[pid].add(fingerprint(c))
        if pid not in merged:
            merged[pid] = c

multi_slice = {p: v for p, v in seen_in.items() if len(v) > 1}
multi_fp = {p: v for p, v in variant_fps.items() if len(v) > 1}

print(f'slices: {len(slices)}  total_rows: {total_rows}  distinct platformIds: {len(merged)}')
print(f'ids in >1 slice: {len(multi_slice)}  ids with >1 fingerprint variant: {len(multi_fp)}')

# ---- dedupe :ABPerson suffix variants ----
# The live API returns some macOS records twice: once as '<UUID>' and once as
# '<UUID>:ABPerson'. Same underlying record, not a duplicate contact. Collapse
# to one record per UUID base (first seen wins) before any counting.
def uuid_base(pid):
    return pid[:-len(':ABPerson')] if pid.endswith(':ABPerson') else pid
merged_base = {}
suffix_variant_bases = set()
for pid, c in merged.items():
    b = uuid_base(pid)
    if b in merged_base:
        suffix_variant_bases.add(b)
    else:
        merged_base[b] = c
raw_platformid_count = len(merged)
merged = merged_base
print(f'uuid-base dedup: distinct underlying contacts: {len(merged)} '
      f'({raw_platformid_count - len(merged)} suffix-variant double-counts across '
      f'{len(suffix_variant_bases)} UUID bases)')

# ---- taxonomy analysis on the merged set ----
res = analyze(list(merged.values()))
print('group_counts:', res['group_counts'])
print('anomaly_counts:', res['anomaly_counts'])

# ---- protected names ----
protected = {}
for label, (first, last) in {'Aaron Wharton': ('aaron', 'wharton'),
                             'Christopher Snyder': ('christopher', 'snyder'),
                             'Lindsay Sembrat': ('lindsay', 'sembrat')}.items():
    protected[label] = protected_search(res['by_id'], first, last)
print('protected:', {k: len(v) for k, v in protected.items()})
for k, v in protected.items():
    for h in v:
        print('  ', k, '->', h['display_name'], h['phones'], h['emails'])

# ---- pasted-list cross-check ----
pasted = [l.rstrip('\n') for l in open(os.path.join(MACDIR, 'pasted-list-2026-11-22.txt'))]
pasted = [p for p in pasted if p.strip()]
pasted_norm = Counter(norm_name(p) for p in pasted)
live_names = Counter()
live_name_by_norm = defaultdict(list)
for pid, c in merged.items():
    nm = contact_fields(c)[0]
    nn = norm_name(nm)
    live_names[nn] += 1
    live_name_by_norm[nn].append((pid, nm))
paste_only = {n: cnt for n, cnt in pasted_norm.items() if n not in live_names}
live_only = {n: cnt for n, cnt in live_names.items() if n not in pasted_norm}
print(f'pasted lines: {len(pasted)} unique_norm: {len(pasted_norm)}')
print(f'live unique display names (norm): {len(live_names)}')
print(f'in paste but NOT in live pull: {len(paste_only)} unique names, {sum(paste_only.values())} lines')
print(f'in live pull but NOT in paste: {len(live_only)} unique names, {sum(live_only.values())} contacts')
print('paste-only sample:', sorted(paste_only)[:20])
print('live-only sample:', sorted(live_only)[:20])
# first-letter distribution comparison
def first_letter_dist(names):
    d = Counter()
    for n in names:
        nn = norm_name(n)
        d[nn[0].upper() if nn else '?'] += 1
    return d
pd = first_letter_dist(pasted)
ld = first_letter_dist([contact_fields(c)[0] for c in merged.values()])
print('first-letter paste vs live:', {L: (pd.get(L, 0), ld.get(L, 0)) for L in sorted(set(pd) | set(ld))})

# ---- iPhone overlap (fingerprints + platformIds) ----
iphone = analyze(load_pages(os.path.join(BASE, 'iphone-2026-11-22')))
fp_mac = defaultdict(list)
for pid, c in res['by_id'].items():
    fp_mac[fingerprint(c)].append(pid)
fp_iph = defaultdict(list)
for pid, c in iphone['by_id'].items():
    fp_iph[fingerprint(c)].append(pid)
common_fp = set(fp_mac) & set(fp_iph)
print(f'fingerprints: mac {len(fp_mac)} iphone {len(fp_iph)} common {len(common_fp)} '
      f'mac-only {len(set(fp_mac) - set(fp_iph))} iphone-only {len(set(fp_iph) - set(fp_mac))}')
print(f'mac contacts in common fingerprints: {sum(len(fp_mac[f]) for f in common_fp)}')
print(f'iphone contacts in common fingerprints: {sum(len(fp_iph[f]) for f in common_fp)}')
mac_ids = set(res['by_id'])
iph_ids = set(iphone['by_id'])
print(f'platformIds: mac {len(mac_ids)} iphone {len(iph_ids)} shared {len(mac_ids & iph_ids)} '
      f'mac-only {len(mac_ids - iph_ids)} iphone-only {len(iph_ids - mac_ids)}')
mac_only_fp_names = sorted({contact_fields(res["by_id"][p])[0] for f in (set(fp_mac) - set(fp_iph)) for p in fp_mac[f]})[:25]
iph_only_fp_names = sorted({contact_fields(iphone["by_id"][p])[0] for f in (set(fp_iph) - set(fp_mac)) for p in fp_iph[f]})[:25]
print('mac-only fingerprint names sample:', mac_only_fp_names)
print('iphone-only fingerprint names sample:', iph_only_fp_names)

# ---- save outputs ----
json.dump(list(merged.values()),
          open(os.path.join(MACDIR, 'mac-merged-2026-11-22.json'), 'w'), indent=1)
out = {
    'device': 'Macintosh HD (M1 MacBook Pro)',
    'device_id': '81fa8bcf-c36e-95d7-7241-608d7655d33c',
    'method': 'live contacts.search letter slices (query = single letter A-Z, limit 100 each); '
              'contacts.search is substring/full-text match, not first-letter filter; each slice capped at 100; '
              'merged by platformId across slices',
    'slices': {f: {'query': d.get('query'), 'returned_count': d.get('returned_count'),
                   'contacts': len(d.get('contacts', [])),
                   'pulled_at_utc': d.get('pulled_at_utc') or d.get('synced_at')}
               for f, d in slices.items()},
    'total_rows_across_slices': total_rows,
    'distinct_platformIds': raw_platformid_count,
    'distinct_contacts_uuid_base': len(merged),
    'suffix_variant_double_counts': raw_platformid_count - len(merged),
    'suffix_variant_bases': len(suffix_variant_bases),
    'ids_in_multiple_slices': len(multi_slice),
    'ids_with_fingerprint_variants_across_slices': len(multi_fp),
    'fingerprint_variant_ids': sorted(multi_fp),
    'group_counts': res['group_counts'],
    'anomaly_counts': res['anomaly_counts'],
    'anomaly_examples': res['anomaly_examples'],
    'groups': {
        'exact_name': res['groups']['exact_name'],
        'first_last': res['groups']['first_last'],
        'exact_content': res['groups']['exact_content'],
        'shared_phone_diff_names': res['groups']['shared_phone_diff_names'],
        'shared_email_diff_names': res['groups']['shared_email_diff_names'],
    },
    'protected': {k: v for k, v in protected.items()},
    'pasted_list_crosscheck': {
        'pasted_lines': len(pasted),
        'pasted_unique_norm_names': len(pasted_norm),
        'live_unique_norm_names': len(live_names),
        'in_paste_not_in_live_unique': len(paste_only),
        'in_paste_not_in_live_lines': sum(paste_only.values()),
        'paste_only_names': sorted(paste_only),
        'in_live_not_in_paste_unique': len(live_only),
        'in_live_not_in_paste_contacts': sum(live_only.values()),
        'live_only_names': sorted(live_only),
        'first_letter_paste_vs_live': {L: [pd.get(L, 0), ld.get(L, 0)] for L in sorted(set(pd) | set(ld))},
    },
    'iphone_overlap': {
        'fingerprints_mac': len(fp_mac),
        'fingerprints_iphone': len(fp_iph),
        'fingerprints_common': len(common_fp),
        'fingerprints_mac_only': len(set(fp_mac) - set(fp_iph)),
        'fingerprints_iphone_only': len(set(fp_iph) - set(fp_mac)),
        'mac_contacts_in_common_fingerprints': sum(len(fp_mac[f]) for f in common_fp),
        'iphone_contacts_in_common_fingerprints': sum(len(fp_iph[f]) for f in common_fp),
        'platformIds_mac': len(mac_ids),
        'platformIds_iphone': len(iph_ids),
        'platformIds_shared': len(mac_ids & iph_ids),
        'platformIds_mac_only': len(mac_ids - iph_ids),
        'platformIds_iphone_only': len(iph_ids - mac_ids),
        'mac_only_fingerprint_names_sample': mac_only_fp_names,
        'iphone_only_fingerprint_names_sample': iph_only_fp_names,
    },
    'limits': [
        'Each letter slice capped at 100 (ranked substring match) — coverage is verified by the pasted-list cross-check, not guaranteed by the API.',
        'The live API returns 25 macOS records twice (same UUID with and without the :ABPerson suffix); all counts in this file are on the 1,419 UUID-base-deduped set, not the 1,444 raw platformId rows. The same suffix pattern appears in the iPad cache — its Nov 22 counts were NOT re-audited for it.',
        'A few corrupted phone values (very long backslash runs) were transcribed approximately by pull workers; presence-based anomaly counts are unaffected; exact backslash-run lengths may differ.',
        'URL/website fields are NOT exposed by any contacts command — not scanned.',
        'Live format has no addresses, organizations, job titles, birthdays, or notes.',
        'Shared phone/email across different names is usually field contamination, not duplication.',
    ],
}
json.dump(out, open(os.path.join(MACDIR, 'mac-analysis-2026-11-22.json'), 'w'), indent=1)
print('saved mac-merged-2026-11-22.json + mac-analysis-2026-11-22.json')

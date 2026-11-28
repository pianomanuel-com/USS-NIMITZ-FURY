#!/usr/bin/env python3
"""Contacts dedupe inventory, Phase 1 — INVENTORY ONLY (read-only).
Pulls: ~/workspace/contacts-dedupe/pulls/{iphone,ipad}-2026-11-22/page-*.json
Taxonomy matches the Nov 16 report (sections 3-4).
Phone handling: values are often ';'-joined multi-numbers or vCard-junk strings,
so each value is split on ';' and digit-runs of >=7 digits are extracted
(11-digit US numbers reduced to 10). Shorter digit runs / text parts are
flagged as short/non-phone anomalies instead of being merged into one blob.
"""
import json, glob, os, re, hashlib
from collections import defaultdict, Counter

BASE = os.path.expanduser('~/workspace/contacts-dedupe/pulls')
OUT = BASE

TITLES = {'dr', 'md', 'mr', 'mrs', 'ms', 'miss', 'rev', 'prof', 'fr', 'sr', 'jr',
          'dds', 'dmd', 'do', 'pa', 'esq', 'ii', 'iii', 'iv'}

def norm_name(s):
    s = (s or '').lower()
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    s = re.sub(r'[^a-z0-9\s@._+-]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def name_tokens(s):
    toks = norm_name(s).split()
    toks = [t for t in toks if t not in TITLES]
    toks = [re.sub(r'\(.*\)', '', t) for t in toks]
    return [t for t in toks if t]

def first_last_key(s):
    toks = name_tokens(s)
    if len(toks) < 2:
        return None
    return (toks[0], toks[-1])

def split_phone_value(v):
    """Split a raw phone string into parts on ';' (daemon's multi-value join)."""
    return [p.strip() for p in (v or '').split(';') if p.strip()]

def extract_numbers(part):
    """Extract usable phone numbers from one ';'-split part.

    A number is a run of digits, spaces, parens, dashes, dots and an
    optional leading '+', broken by any letter or other character
    (so vCard junk like 'item2.X-ABLabel' cannot glue extra digits on).
    11-digit US numbers lose the leading 1; 7-15 digit runs are kept.
    """
    out = []
    for m in re.finditer(r'\+?[\d\s().\-]{7,}', part or ''):
        d = re.sub(r'\D', '', m.group(0))
        if len(d) == 11 and d.startswith('1'):
            d = d[1:]
        if 7 <= len(d) <= 15:
            out.append(d)
    return out

def norm_email(e):
    return (e or '').strip().lower()

def contact_fields(c):
    """Return (display_name, phones_raw_list, emails_raw_list,
    labeled_phones, labeled_emails) from a cache record."""
    name = c.get('display_name') or c.get('displayName') or ''
    phones, emails = [], []
    lp, le = [], []
    for p in (c.get('phones') or []):
        phones.append(p if isinstance(p, str) else p.get('value', ''))
    for p in (c.get('labeled_phones') or []):
        v = p.get('value', '') if isinstance(p, dict) else p
        lab = p.get('label', '') if isinstance(p, dict) else ''
        phones.append(v)
        lp.append((lab, v))
    for e in (c.get('emails') or []):
        emails.append(e if isinstance(e, str) else e.get('value', ''))
    for e in (c.get('labeled_emails') or []):
        v = e.get('value', '') if isinstance(e, dict) else e
        lab = e.get('label', '') if isinstance(e, dict) else ''
        emails.append(v)
        le.append((lab, v))
    return name, phones, emails, lp, le

def norm_numbers(phones_raw):
    nums = set()
    for v in phones_raw:
        for part in split_phone_value(v):
            nums.update(extract_numbers(part))
    return nums

def norm_emails_set(emails_raw):
    return {norm_email(e) for e in emails_raw if norm_email(e)}

def fingerprint(c):
    name, phones, emails, _, _ = contact_fields(c)
    return (norm_name(name), tuple(sorted(norm_numbers(phones))),
            tuple(sorted(norm_emails_set(emails))))

VCARD_MARKERS = ('x-ablabel', 'x-socialprofile', 'x-abdate', 'x-abrelatednames',
                 'item1.', 'item2.', 'item3.', 'item4.', 'item5.', 'http://', 'https://',
                 '\\', '\u2020', 'x-apple', 'x-abuid')
EMAIL_RE = re.compile(r'^[^\s@]+@[^\s@]+\.[^\s@]+$')

def analyze(contacts):
    by_id = {}
    for c in contacts:
        cid = c.get('contact_id') or c.get('platformId')
        if cid:
            by_id[cid] = c
    n = len(by_id)

    # ---- duplicate signals ----
    exact_name = defaultdict(list)
    first_last = defaultdict(list)
    exact_content = defaultdict(list)
    phone_to_ids = defaultdict(set)
    email_to_ids = defaultdict(set)
    for cid, c in by_id.items():
        name, phones, emails, _, _ = contact_fields(c)
        exact_name[norm_name(name)].append(cid)
        fl = first_last_key(name)
        if fl:
            first_last[fl].append(cid)
        exact_content[fingerprint(c)].append(cid)
        for num in norm_numbers(phones):
            phone_to_ids[num].add(cid)
        for em in norm_emails_set(emails):
            email_to_ids[em].add(cid)

    def groups(d, min_size=2):
        return {k: sorted(v) for k, v in d.items() if len(v) >= min_size}

    exact_name_g = groups(exact_name)
    first_last_g = groups(first_last)
    exact_content_g = groups(exact_content)
    # same phone/email across DIFFERENT names: drop groups whose members all share one normalized name
    def cross_name_groups(d):
        out = {}
        for k, ids in d.items():
            if len(ids) < 2:
                continue
            names = {norm_name(contact_fields(by_id[i])[0]) for i in ids}
            if len(names) > 1:
                out[k] = sorted(ids)
        return out
    shared_phone_g = cross_name_groups(phone_to_ids)
    shared_email_g = cross_name_groups(email_to_ids)

    # ---- anomalies (contacts affected) ----
    anom = defaultdict(list)   # key -> list of contact ids
    anom_examples = defaultdict(list)
    for cid, c in by_id.items():
        name, phones, emails, lp, le = contact_fields(c)
        nn = norm_name(name)
        # vCard junk in phone values
        junk = any(any(m in v.lower() for m in VCARD_MARKERS) for v in phones)
        if junk:
            anom['vcard_junk_phone'].append(cid)
        # duplicate phone label in one contact
        plabels = [lab.lower() for lab, _ in lp]
        if len(plabels) != len(set(plabels)):
            anom['dup_phone_label'].append(cid)
        elabels = [lab.lower() for lab, _ in le]
        if len(elabels) != len(set(elabels)):
            anom['dup_email_label'].append(cid)
        # same number under multiple labels in one contact
        num_labels = defaultdict(set)
        for lab, v in lp:
            for part in split_phone_value(v):
                for num in extract_numbers(part):
                    num_labels[num].add(lab.lower())
        if any(len(v) > 1 for v in num_labels.values()):
            anom['same_number_multi_labels'].append(cid)
        # doubled token in display name
        toks = name_tokens(name)
        if any(toks[i] == toks[i + 1] for i in range(len(toks) - 1)) or \
           len(toks) != len(set(toks)):
            anom['doubled_name_token'].append(cid)
        # short / non-phone value in phone field
        short = False
        for v in phones:
            for part in split_phone_value(v):
                digits = re.findall(r'\d+', part)
                if not extract_numbers(part):
                    # part has no usable number: short digits, text, or date-like
                    if digits or re.search(r'[a-zA-Z]', part):
                        short = True
        if short:
            anom['short_nonphone_value'].append(cid)
        # display name is an email
        if EMAIL_RE.match((name or '').strip()):
            anom['name_is_email'].append(cid)
        # no phone and no email
        if not norm_numbers(phones) and not norm_emails_set(emails):
            anom['no_phone_no_email'].append(cid)
        # digits in display name
        if re.search(r'\d', name or ''):
            anom['digits_in_name'].append(cid)
        # slash in display name
        if '/' in (name or ''):
            anom['slash_in_name'].append(cid)
        # email-shaped value in phone field
        if any('@' in v for v in phones):
            anom['email_in_phone_field'].append(cid)
        # phone-shaped value in email field
        if any(re.search(r'\d{7,}', v) and '@' not in v for v in emails):
            anom['phone_in_email_field'].append(cid)
        # malformed email (no @ or spaces)
        if any(e.strip() and ('@' not in e or ' ' in e.strip()) for e in emails):
            anom['malformed_email'].append(cid)
        # empty display name
        if not (name or '').strip():
            anom['empty_display_name'].append(cid)
        # letters in phone value, other than vCard junk / email-in-phone
        letters_other = False
        for v in phones:
            if re.search(r'[a-zA-Z]', v) and not any(m in v.lower() for m in VCARD_MARKERS) and '@' not in v:
                letters_other = True
        if letters_other:
            anom['letters_in_phone_other'].append(cid)

    # examples (masked: last 4 digits only where applicable)
    def mask(v):
        d = re.sub(r'\D', '', v or '')
        return ('***' + d[-4:]) if len(d) >= 4 else v
    for cid in anom.get('vcard_junk_phone', [])[:3]:
        anom_examples['vcard_junk_phone'].append(
            (contact_fields(by_id[cid])[0], [v for v in contact_fields(by_id[cid])[1]
             if any(m in v.lower() for m in VCARD_MARKERS)][:1]))
    for cid in anom.get('name_is_email', [])[:5]:
        anom_examples['name_is_email'].append(contact_fields(by_id[cid])[0])
    for cid in anom.get('doubled_name_token', [])[:5]:
        anom_examples['doubled_name_token'].append(contact_fields(by_id[cid])[0])
    for cid in anom.get('short_nonphone_value', [])[:5]:
        anom_examples['short_nonphone_value'].append(
            (contact_fields(by_id[cid])[0],
             [p for v in contact_fields(by_id[cid])[1] for p in split_phone_value(v)
              if not extract_numbers(p)][:2]))
    for cid in anom.get('email_in_phone_field', [])[:3]:
        anom_examples['email_in_phone_field'].append(
            (contact_fields(by_id[cid])[0], [v for v in contact_fields(by_id[cid])[1] if '@' in v][:1]))

    return {
        'total': n,
        'groups': {
            'exact_name': {k: v for k, v in exact_name_g.items()},
            'first_last': {f'{k[0]} {k[1]}': v for k, v in first_last_g.items()},
            'exact_content': {' | '.join(map(str, k)): v for k, v in exact_content_g.items()},
            'shared_phone_diff_names': shared_phone_g,
            'shared_email_diff_names': shared_email_g,
        },
        'group_counts': {
            'exact_name_groups': len(exact_name_g),
            'exact_name_contacts': sum(len(v) for v in exact_name_g.values()),
            'first_last_groups': len(first_last_g),
            'first_last_contacts': sum(len(v) for v in first_last_g.values()),
            'exact_content_groups': len(exact_content_g),
            'exact_content_contacts': sum(len(v) for v in exact_content_g.values()),
            'exact_content_extra_copies': sum(len(v) - 1 for v in exact_content_g.values()),
            'shared_phone_groups': len(shared_phone_g),
            'shared_phone_contacts': len({i for v in shared_phone_g.values() for i in v}),
            'shared_email_groups': len(shared_email_g),
            'shared_email_contacts': len({i for v in shared_email_g.values() for i in v}),
        },
        'anomalies': {k: sorted(v) for k, v in anom.items()},
        'anomaly_counts': {k: len(v) for k, v in anom.items()},
        'anomaly_examples': {k: v for k, v in anom_examples.items()},
        'by_id': by_id,
    }

def load_pages(devdir):
    out = []
    for f in sorted(glob.glob(os.path.join(devdir, 'page-*.json'))):
        d = json.load(open(f))
        out.extend(d.get('contacts', []))
    return out

def protected_search(by_id, first, last):
    hits = []
    for cid, c in by_id.items():
        name = contact_fields(c)[0]
        toks = set(name_tokens(name))
        if first in toks and last in toks:
            name2, phones, emails, _, _ = contact_fields(c)
            hits.append({'contact_id': cid, 'display_name': name2,
                         'phones': sorted(norm_numbers(phones)),
                         'emails': sorted(norm_emails_set(emails))})
    return sorted(hits, key=lambda h: h['display_name'])

iphone = analyze(load_pages(os.path.join(BASE, 'iphone-2026-11-22')))
ipad = analyze(load_pages(os.path.join(BASE, 'ipad-2026-11-22')))

# ---- cross-device overlap (by fingerprint) ----
fp_iphone = defaultdict(list)
fp_ipad = defaultdict(list)
for cid, c in iphone['by_id'].items():
    fp_iphone[fingerprint(c)].append(cid)
for cid, c in ipad['by_id'].items():
    fp_ipad[fingerprint(c)].append(cid)
common_fp = set(fp_iphone) & set(fp_ipad)
iphone_only_fp = set(fp_iphone) - set(fp_ipad)
ipad_only_fp = set(fp_ipad) - set(fp_iphone)
cross = {
    'byte_identical_contents_both': len(common_fp),
    'iphone_only_contents': len(iphone_only_fp),
    'ipad_only_contents': len(ipad_only_fp),
    'iphone_contacts_in_common_contents': sum(len(fp_iphone[f]) for f in common_fp),
    'ipad_contacts_in_common_contents': sum(len(fp_ipad[f]) for f in common_fp),
}
# cross-device shared phone/email pairs (differing content)
def shared_pairs(map_a, map_b):
    pairs = 0
    for k in set(map_a) & set(map_b):
        pairs += len(map_a[k]) * len(map_b[k])
    return pairs
phone_a = defaultdict(set)
phone_b = defaultdict(set)
email_a = defaultdict(set)
email_b = defaultdict(set)
for cid, c in iphone['by_id'].items():
    _, ph, em, _, _ = contact_fields(c)
    for num in norm_numbers(ph):
        phone_a[num].add(cid)
    for e in norm_emails_set(em):
        email_a[e].add(cid)
for cid, c in ipad['by_id'].items():
    _, ph, em, _, _ = contact_fields(c)
    for num in norm_numbers(ph):
        phone_b[num].add(cid)
    for e in norm_emails_set(em):
        email_b[e].add(cid)
cross['cross_device_shared_phone_pairs'] = shared_pairs(phone_a, phone_b)
cross['cross_device_shared_email_pairs'] = shared_pairs(email_a, email_b)

# ---- protected names ----
protected = {}
for label, (first, last) in {'Aaron Wharton': ('aaron', 'wharton'),
                             'Christopher Snyder': ('christopher', 'snyder'),
                             'Lindsay Sembrat': ('lindsay', 'sembrat')}.items():
    protected[label] = {
        'iphone': protected_search(iphone['by_id'], first, last),
        'ipad': protected_search(ipad['by_id'], first, last),
    }

# ---- live spot-check comparison ----
live = json.load(open(os.path.join(BASE, 'iphone-2026-11-22', 'live-spotcheck-first100.json')))
live_ids = [c['platformId'] for c in live['contacts']]
cache_order = []
for f in sorted(glob.glob(os.path.join(BASE, 'iphone-2026-11-22', 'page-*.json'))):
    d = json.load(open(f))
    cache_order += [c.get('contact_id') for c in d.get('contacts', [])]
cache_pos = {cid: i for i, cid in enumerate(cache_order)}
in_cache = [cid for cid in live_ids if cid in cache_pos]
missing = [cid for cid in live_ids if cid not in cache_pos]
positions = [cache_pos[cid] for cid in in_cache]
ordered = all(positions[i] < positions[i + 1] for i in range(len(positions) - 1))
first_drift = None
for i, cid in enumerate(in_cache):
    if cache_pos[cid] != i:
        first_drift = {'live_index': i, 'cache_index': cache_pos[cid],
                       'display_name': live['contacts'][live_ids.index(cid)]['displayName']}
        break
spotcheck = {
    'live_count': len(live_ids),
    'live_in_cache': len(in_cache),
    'live_missing_from_cache': len(missing),
    'missing_ids': missing,
    'same_relative_order': ordered,
    'first_position_drift': first_drift,
    'first_3_live_ids': live_ids[:3],
    'first_3_cache_ids': cache_order[:3],
}

def strip_by_id(res):
    r = {k: v for k, v in res.items() if k != 'by_id'}
    return r

summary = {
    'generated_utc': '2026-11-23T02:10:00Z',
    'generated_local': '2026-11-22 21:10 EST',
    'iphone': {
        'device': 'iPhone 17 Pro',
        'device_id': '82fd0b18-8708-47a6-95f2-b1779a433077',
        'stored_contact_count': 1420,
        'exported_rows': iphone['total'],
        'cache_sync_completed_utc': '2026-11-22T19:26:37Z',
        'cache_sync_completed_local': '2026-11-22 14:26:37 EST',
        'freshness': 'FRESH (~6.5 h old at scan)',
        **strip_by_id(iphone),
    },
    'ipad': {
        'device': 'iPad Pro 12.9 inch 5th Gen',
        'device_id': '8d0a9552-811f-4090-9b06-454c474a8b99',
        'stored_contact_count': 2444,
        'exported_rows': ipad['total'],
        'cache_sync_completed_utc': '2026-11-17T13:49:11Z',
        'cache_sync_completed_local': '2026-11-17 08:49:11 EST',
        'freshness': 'STALE — 5 days old; iPad offline since Nov 17',
        **strip_by_id(ipad),
    },
    'cross_device': cross,
    'protected': protected,
    'live_spotcheck_iphone': spotcheck,
    'limits': [
        'URL/website fields are NOT exposed by any contacts command — not scanned.',
        'Cache has no addresses, organizations, job titles, birthdays, or notes.',
        'iPad data is stale (offline since Nov 17); re-pull after it next syncs before acting.',
        'Live iPhone state may drift from the 14:26 EST cache; re-verify IDs live before any delete.',
        'Shared phone/email across different names is usually field contamination, not duplication.',
    ],
}

json.dump(summary, open(os.path.join(BASE, 'scan-results-2026-11-22.json'), 'w'), indent=1)

# per-device summary JSON (compact, no full group member lists)
def device_summary_json(devkey):
    d = summary[devkey]
    return {
        'device': d['device'], 'device_id': d['device_id'],
        'stored_contact_count': d['stored_contact_count'],
        'exported_rows': d['exported_rows'],
        'cache_sync_completed_utc': d['cache_sync_completed_utc'],
        'cache_sync_completed_local': d['cache_sync_completed_local'],
        'freshness': d['freshness'],
        'group_counts': d['group_counts'],
        'anomaly_counts': d['anomaly_counts'],
        'protected': {k: len(v[devkey]) for k, v in protected.items()},
    }
json.dump(device_summary_json('iphone'),
          open(os.path.join(BASE, 'iphone-2026-11-22', 'summary.json'), 'w'), indent=1)
json.dump(device_summary_json('ipad'),
          open(os.path.join(BASE, 'ipad-2026-11-22', 'summary.json'), 'w'), indent=1)

print('iphone total', iphone['total'], 'ipad total', ipad['total'])
print('iphone groups', iphone['group_counts'])
print('ipad groups', ipad['group_counts'])
print('iphone anomalies', iphone['anomaly_counts'])
print('ipad anomalies', ipad['anomaly_counts'])
print('cross', cross)
print('protected', {k: (len(v['iphone']), len(v['ipad'])) for k, v in protected.items()})
print('spotcheck', {k: v for k, v in spotcheck.items() if k != 'missing_ids'})

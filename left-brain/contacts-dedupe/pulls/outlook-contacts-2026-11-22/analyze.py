import json, glob, re
from collections import defaultdict, Counter

allc = []
for f in sorted(glob.glob('page-*.json')):
    allc.extend(json.load(open(f))['contacts'])

def norm(s): return re.sub(r'\s+', ' ', (s or '').strip().lower())
def name_tokens(c):
    dn = norm(c.get('display_name'))
    return dn.split()
def first_last(c):
    # first+last tokens from display name (strip doubled tokens handled elsewhere)
    t = name_tokens(c)
    if not t: return None
    return (t[0], t[-1]) if len(t) >= 2 else (t[0], '')

# ---- duplicate signals ----
exact_name = defaultdict(list)
for c in allc:
    exact_name[norm(c.get('display_name'))].append(c)
exact_name_groups = {k: v for k, v in exact_name.items() if len(v) > 1}

fl = defaultdict(list)
for c in allc:
    k = first_last(c)
    if k: fl[k].append(c)
fl_groups = {k: v for k, v in fl.items() if len(v) > 1}

def content_key(c):
    return (norm(c.get('display_name')), tuple(sorted(e.lower() for e in c.get('emails') or [])))
exact_content = defaultdict(list)
for c in allc:
    exact_content[content_key(c)].append(c)
exact_content_groups = {k: v for k, v in exact_content.items() if len(v) > 1}

email_to = defaultdict(list)
for c in allc:
    for e in c.get('emails') or []:
        email_to[e.strip().lower()].append(c)
same_email = {}
for e, cs in email_to.items():
    names = {norm(c.get('display_name')) for c in cs}
    if len(cs) > 1 and len(names) > 1:
        same_email[e] = cs

# ---- anomalies ----
def has_doubled_token(c):
    t = name_tokens(c)
    return len(t) != len(set(t)) and len(t) > 1

anoms = {
 'doubled_token_in_display_name': [],
 'display_name_is_email': [],
 'no_email': [],           # phones unknown (not exposed) - flagged separately
 'digits_in_display_name': [],
 'slash_in_display_name': [],
 'malformed_email': [],
 'url_like_in_exposed_fields': [],
 'empty_display_name': [],
 'email_in_name_tokens': [],
}
email_re = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')
url_re = re.compile(r'https?://|www\.|\.com/|\.net/|\.org/', re.I)
for c in allc:
    dn = c.get('display_name') or ''
    if not dn.strip():
        anoms['empty_display_name'].append(c)
    if has_doubled_token(c):
        anoms['doubled_token_in_display_name'].append(c)
    if '@' in dn and email_re.match(dn.strip()):
        anoms['display_name_is_email'].append(c)
    if not (c.get('emails') or []):
        anoms['no_email'].append(c)
    if re.search(r'\d', dn):
        anoms['digits_in_display_name'].append(c)
    if '/' in dn:
        anoms['slash_in_display_name'].append(c)
    for e in c.get('emails') or []:
        if not email_re.match(e.strip()):
            anoms['malformed_email'].append(c); break
    for field in (dn, c.get('organization') or '', c.get('notes') or ''):
        if url_re.search(field):
            anoms['url_like_in_exposed_fields'].append(c); break
    for e in c.get('emails') or []:
        if url_re.search(e):
            anoms['url_like_in_exposed_fields'].append(c); break

# protected names
prot = {}
for pname in ['Aaron Wharton', 'Christopher Snyder', 'Lindsay Sembrat']:
    hits = [c for c in allc if norm(pname) in norm(c.get('display_name')) or
            (norm(c.get('given_name')) == norm(pname.split()[0]) and norm(c.get('family_name')) == norm(pname.split()[1]))]
    prot[pname] = hits

summary = {
 'total': len(allc),
 'exact_name_groups': len(exact_name_groups),
 'exact_name_contacts': sum(len(v) for v in exact_name_groups.values()),
 'first_last_groups': len(fl_groups),
 'first_last_contacts': sum(len(v) for v in fl_groups.values()),
 'exact_content_groups': len(exact_content_groups),
 'exact_content_contacts': sum(len(v) for v in exact_content_groups.values()),
 'same_email_diff_name_groups': len(same_email),
 'same_email_diff_name_contacts': sum(len(v) for v in same_email.values()),
 'same_phone_groups': None,  # phones not exposed by connector
 'anomalies': {k: len(v) for k, v in anoms.items()},
 'protected': {k: len(v) for k, v in prot.items()},
 'with_emails': sum(1 for c in allc if c.get('emails')),
 'with_phones_exposed': 0,
 'with_org': sum(1 for c in allc if c.get('organization')),
 'with_title': sum(1 for c in allc if c.get('title')),
 'with_notes_nonempty': sum(1 for c in allc if (c.get('notes') or '').strip()),
}
json.dump(summary, open('scan-summary.json','w'), indent=2)

# detailed machine-readable groups (ids included for later tap workflow)
detail = {
 'exact_name_groups': {k: [c['resource_name'] for c in v] for k,v in exact_name_groups.items()},
 'first_last_groups': {f'{k[0]}|{k[1]}': [c['resource_name'] for c in v] for k,v in fl_groups.items()},
 'exact_content_groups': {f'{k[0]}|{",".join(k[1])}': [c['resource_name'] for c in v] for k,v in exact_content_groups.items()},
 'same_email_diff_name_groups': {e: [c['resource_name'] for c in v] for e,v in same_email.items()},
 'anomalies': {k: [c['resource_name'] for c in v] for k,v in anoms.items()},
 'protected': {k: [{'id': c['resource_name'], 'display_name': c.get('display_name'), 'emails': c.get('emails')} for c in v] for k,v in prot.items()},
}
json.dump(detail, open('scan-detail.json','w'), indent=2)

# name lookup table for the md report (display name + emails per group, masked emails)
def mask(e):
    if '@' not in e: return e
    u,d = e.split('@',1); return (u[:2]+'***')+'@'+d
def show(c): return f"{c.get('display_name') or '(blank)'} [{', '.join(mask(e) for e in c.get('emails') or []) or 'no email'}]"

print(json.dumps(summary, indent=2))
print('\n--- EXACT NAME GROUPS ---')
for k,v in sorted(exact_name_groups.items()):
    print(f'  {k!r} x{len(v)}:', '; '.join(show(c) for c in v))
print('\n--- FIRST+LAST GROUPS (sample, all if <=40) ---')
for k,v in sorted(fl_groups.items()):
    print(f'  {k}:', '; '.join(show(c) for c in v))
print('\n--- EXACT CONTENT GROUPS ---')
for k,v in sorted(exact_content_groups.items()):
    print(f'  {k}:', '; '.join(show(c) for c in v))
print('\n--- SAME EMAIL, DIFFERENT NAMES ---')
for e,v in sorted(same_email.items()):
    print(f'  {e}:', '; '.join(show(c) for c in v))
print('\n--- ANOMALY EXAMPLES ---')
for k,v in anoms.items():
    print(f'  {k}: {len(v)}')
    for c in v[:8]:
        print('    -', show(c))
print('\n--- PROTECTED ---')
for k,v in prot.items():
    print(f'  {k}: {len(v)}', [show(c) for c in v])

#!/usr/bin/env python3
"""C1b execution prep — BACKUP + resolve unmasked values (read-only).

Builds:
  c1b-execution-backup-2026-11-27.json — snapshot of all 98 device records
      (49 iPhone + 49 Mac, raw from the Nov 22 pulls) before any change.
  c1b-google-creates-2026-11-27.json — per-group Google create payloads
      (name, emails, phones) with real unmasked values.
Verifies: every C1b member id resolves in its source pull; protected three
absent; master values match the plan (masked emails resolved from raw pulls).
"""
import json, glob, os, re, datetime

BASE = os.path.expanduser('~/workspace/contacts-dedupe')
PLAN = os.path.join(BASE, 'section-c-google-master-plan-2026-11-27.json')
TS = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

plan = json.load(open(PLAN))
c1b = [g for g in plan['groups'] if g.get('bucket') == 'C1b']
assert len(c1b) == 49, len(c1b)

# ---- load iPhone pulls ----
iphone = {}
for f in glob.glob(os.path.join(BASE, 'pulls', 'iphone-2026-11-22', 'page-*.json')):
    d = json.load(open(f))
    for c in d.get('contacts', []):
        iphone[c['contact_id']] = c
print('iphone records loaded:', len(iphone))

# ---- load Mac merged ----
mac = {}
for c in json.load(open(os.path.join(BASE, 'pulls', 'mac-contacts-2026-11-22', 'mac-merged-2026-11-22.json'))):
    mac[c['platformId']] = c
print('mac records loaded:', len(mac))

# ---- protected check ----
def norm_core(name):
    toks = [t for t in re.sub(r'[^a-z0-9 ]', ' ', name.lower()).split()]
    ded = []
    for t in toks:
        if not ded or ded[-1] != t:
            ded.append(t)
    return tuple(ded)

PROT = {('aaron', 'wharton'), ('christopher', 'snyder'),
        ('lindsay', 'sembrat'), ('lindsay', 'elyse', 'sembrat')}

backup_members = []
creates = []
problems = []

for g in c1b:
    if norm_core(g['group']) in PROT:
        problems.append(f"PROTECTED group name: {g['group']}")
        continue
    master = g['master']
    assert master['src'] == 'iphone', g['group']
    irec = iphone.get(master['id'])
    if irec is None:
        problems.append(f"iPhone master not in pull: {g['group']} {master['id']}")
        continue
    if norm_core(irec['display_name']) in PROT:
        problems.append(f"PROTECTED master: {g['group']}")
        continue
    mac_member = [m for m in g['members'] if m['src'] == 'mac']
    assert len(mac_member) == 1, g['group']
    mrec = mac.get(mac_member[0]['id'])
    if mrec is None:
        problems.append(f"Mac member not in pull: {g['group']} {mac_member[0]['id']}")
        continue
    if norm_core(mrec['displayName']) in PROT:
        problems.append(f"PROTECTED mac member: {g['group']}")
        continue
    # cross-check plan values vs raw pull (masked emails resolve here)
    raw_emails = sorted(set(e for e in irec.get('emails', [])))
    raw_phones = sorted(set(p for p in irec.get('phones', [])))
    # plan emails may be masked; unmasked ones must match raw
    for e in master['emails']:
        if '*' not in e and e not in raw_emails:
            problems.append(f"email mismatch {g['group']}: plan {e} not in raw {raw_emails}")
    backup_members.append({'group': g['group'], 'bucket': 'C1b',
                           'iphone': irec, 'mac': mrec})
    creates.append({'group': g['group'],
                    'iphone_id': master['id'],
                    'mac_id': mac_member[0]['id'],
                    'name': irec['display_name'],
                    'emails': raw_emails,
                    'phones': raw_phones})

print('problems:', problems)
print('backup members:', len(backup_members), 'creates:', len(creates))
print('masked-email groups resolved:',
      [c['group'] for c in creates if c['group'] in
       ('ABC Shark Tank', 'Canvas Prints Discount', 'Dementia News',
        'Dementia Program', 'Sugar Balance')])
for c in creates:
    if c['group'] in ('ABC Shark Tank', 'Canvas Prints Discount', 'Dementia News',
                      'Dementia Program', 'Sugar Balance'):
        print(' ', c['group'], '->', c['emails'])

backup = {'generated': TS, 'purpose': 'C1b pre-execution backup — 98 device records',
          'bucket': 'C1b', 'groups': 49,
          'note': 'Restore source: re-create iPhone record from iphone raw, '
                  'Mac record from mac raw. Google pre-state: no C1b group has a '
                  'Google member per the Nov 22 Google pull (verified again by '
                  'searchContacts at execution time).',
          'members': backup_members}
json.dump(backup, open(os.path.join(BASE, 'c1b-execution-backup-2026-11-27.json'), 'w'), indent=1)
json.dump({'generated': TS, 'bucket': 'C1b', 'creates': creates},
          open(os.path.join(BASE, 'c1b-google-creates-2026-11-27.json'), 'w'), indent=1)
print('wrote backup + creates files')

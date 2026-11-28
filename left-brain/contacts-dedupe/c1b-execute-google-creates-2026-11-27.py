#!/usr/bin/env python3
"""C1b execution — Google creates (44 unmasked groups only).

Skips the 5 masked-email groups entirely (no create, no delete):
  ABC Shark Tank, Canvas Prints Discount, Dementia News,
  Dementia Program, Sugar Balance — real email is masked with '********'
  in both the Nov 22 pulls AND the live iPhone read, so no real value
  exists to create in Google. Creating with a masked email would corrupt
  the contact; deleting the device copies would lose the real email.

Per group: search Google first (skip create if already present),
create via hatch_gws_cli, verify via people get. Writes an incremental
change log so a mid-run failure loses nothing.
"""
import json, os, subprocess, sys

BASE = os.path.expanduser('~/workspace/contacts-dedupe')
CREATES = os.path.join(BASE, 'c1b-google-creates-2026-11-27.json')
LOG = os.path.join(BASE, 'c1b-execution-log-2026-11-27.json')
CLI = '/opt/hatch/bin/hatch_gws_cli'

MASKED_GROUPS = {'ABC Shark Tank', 'Canvas Prints Discount', 'Dementia News',
                 'Dementia Program', 'Sugar Balance'}

def run(args):
    r = subprocess.run([CLI] + args, capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout) if r.stdout.strip() else {'ok': False, 'raw': r.stdout, 'stderr': r.stderr}
    except Exception:
        return {'ok': False, 'raw': r.stdout, 'stderr': r.stderr}

def split_name(name):
    parts = name.strip().split()
    if len(parts) == 1:
        return {'givenName': parts[0]}
    return {'givenName': parts[0], 'familyName': ' '.join(parts[1:])}

def main():
    data = json.load(open(CREATES))
    groups = [c for c in data['creates'] if c['group'] not in MASKED_GROUPS]
    print(f'executable groups: {len(groups)} (skipped masked: {len(data["creates"]) - len(groups)})')
    log = {'bucket': 'C1b', 'stage': 'google-creates', 'groups': []}
    if os.path.exists(LOG):
        log = json.load(open(LOG))
    done = {g['group'] for g in log['groups'] if g.get('google_create') == 'verified'}
    for c in groups:
        if c['group'] in done:
            print(f"SKIP already verified: {c['group']}")
            continue
        entry = {'group': c['group'], 'iphone_id': c['iphone_id'], 'mac_id': c['mac_id']}
        # pre-check: already in Google?
        pre = run(['people', 'people', 'searchContacts', '--params',
                   json.dumps({'query': c['name'], 'readMask': 'names,emailAddresses,phoneNumbers', 'pageSize': 5})])
        hits = pre.get('results', pre.get('contacts', [])) if isinstance(pre, dict) else []
        # searchContacts returns results list; check for exact name match
        exact = None
        for h in hits if isinstance(hits, list) else []:
            names = h.get('names', [])
            for n in names:
                if n.get('displayName', '').lower() == c['name'].lower():
                    exact = h
        if exact:
            entry['google_create'] = 'skipped-already-in-google'
            entry['google_resource'] = exact.get('resourceName')
            log['groups'].append(entry)
            json.dump(log, open(LOG, 'w'), indent=1)
            print(f"ALREADY IN GOOGLE: {c['group']} -> {exact.get('resourceName')}")
            continue
        body = {'names': [split_name(c['name'])]}
        if c['emails']:
            body['emailAddresses'] = [{'value': e} for e in c['emails']]
        if c['phones']:
            body['phoneNumbers'] = [{'value': p} for p in c['phones']]
        res = run(['people', 'people', 'createContact', '--json', json.dumps(body)])
        rn = res.get('resourceName') if isinstance(res, dict) else None
        if not rn:
            entry['google_create'] = 'FAILED'
            entry['error'] = str(res)[:500]
            log['groups'].append(entry)
            json.dump(log, open(LOG, 'w'), indent=1)
            print(f"CREATE FAILED: {c['group']} -> {str(res)[:200]}")
            continue
        # verify via get
        got = run(['people', 'people', 'get', '--params',
                   json.dumps({'resourceName': rn, 'personFields': 'names,emailAddresses,phoneNumbers'})])
        g_emails = sorted(e.get('value', '') for e in got.get('emailAddresses', [])) if isinstance(got, dict) else []
        g_phones = sorted(p.get('value', '') for p in got.get('phoneNumbers', [])) if isinstance(got, dict) else []
        ok = (sorted(c['emails']) == g_emails and sorted(c['phones']) == g_phones)
        entry['google_create'] = 'verified' if ok else 'MISMATCH'
        entry['google_resource'] = rn
        entry['google_emails'] = g_emails
        entry['google_phones'] = g_phones
        log['groups'].append(entry)
        json.dump(log, open(LOG, 'w'), indent=1)
        print(f"{'OK' if ok else 'MISMATCH'}: {c['group']} -> {rn} emails={g_emails} phones={g_phones}")

    verified = sum(1 for g in log['groups'] if g.get('google_create') == 'verified')
    failed = [g['group'] for g in log['groups'] if g.get('google_create') in ('FAILED', 'MISMATCH')]
    print(f'DONE: verified={verified} failed={failed}')

if __name__ == '__main__':
    main()

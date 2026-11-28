#!/usr/bin/env python3
"""Contacts Phase 2 — grouped duplicate list (READ-ONLY).

Builds the grouped duplicate list from the Nov 22, 2026 Phase 1 pulls.
NO merges, NO deletes, NO writes to any contacts source. Output is a
working list for Robert's tap only.

Sources (freshness per inventory-2026-11-22.md):
  iphone  1,420 FRESH (Nov 22)      google  1,329 FRESH (Nov 22)
  mac     1,419 FRESH (Nov 22)      outlook 1,330 FRESH (Nov 22)
  ipad    2,444 STALE (Nov 17, offline since) — flagged, never used for
          merge decisions; iPad groups are listed as STALE/needs re-audit.

Protected (never merge/delete): Aaron Wharton, Christopher Snyder,
Lindsay Sembrat.

Outputs:
  grouped-list-2026-11-27.md / .json  in ~/workspace/contacts-dedupe/
"""
import json, re, glob, os, hashlib
from collections import defaultdict

BASE = os.path.expanduser('~/workspace/contacts-dedupe')
PULLS = os.path.join(BASE, 'pulls')
PROTECTED = {'aaron wharton', 'christopher snyder', 'lindsay sembrat',
             'lindsay elyse sembrat'}
# Protected match is on the NORMALIZED core (doubled tokens collapsed,
# titles stripped) — so "Christopher Snyder Snyder" and
# "Lindsay Elyse Sembrat Sembrat" are still protected.
PROTECTED_CORES = {('aaron', 'wharton'), ('christopher', 'snyder'),
                   ('lindsay', 'sembrat'), ('lindsay', 'elyse', 'sembrat')}

TITLE_TOKENS = {'dr', 'doctor', 'md', 'phd', 'dds', 'esq', 'cpa', 'rn',
                'pmp', 'csm', 'cpo', 'cfp', 'facs', 'facp', 'mba', 'jr',
                'sr', 'ii', 'iii', 'iv', 'dmd', 'do', 'pa', 'lcsw', 'msw'}

# Known FALSE pairs (inventory §3) — never merge these two names, even
# though they share first+last tokens after normalization.
FALSE_PAIRS = [
    (('cleverware', 'in'), ('cleverware', 'stand', 'up', 'call', 'in')),
    (('good', 'feet', 'store'), ('ups', 'store')),
    (('buffer', 'team'), ('vmware', 'team')),
]

def forbidden_pair(core_a, core_b):
    for x, y in FALSE_PAIRS:
        if (core_a == x and core_b == y) or (core_a == y and core_b == x):
            return True
    return False

# ---------- normalization ----------
def norm_name(raw):
    """Return (display, match_key, first_last_key) for a display name.
    match_key: full cleaned token tuple (doubled tokens collapsed, titles out).
    first_last_key: (first, last) cleaned tokens, or None if <2 tokens."""
    if not raw:
        return '', (), None
    disp = raw.strip()
    s = disp.lower()
    s = s.replace('-', ' ').replace("'", ' ').replace('.', ' ')
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    toks = [t for t in s.split() if t]
    # collapse doubled adjacent tokens ('snyder snyder', 'markel markel')
    ded = []
    for t in toks:
        if not ded or ded[-1] != t:
            ded.append(t)
    core = tuple(t for t in ded if t not in TITLE_TOKENS)
    fl = None
    if len(core) >= 2:
        fl = (core[0], core[-1])
    return disp, core, fl

def norm_phones(raw_values):
    """Extract normalized 10-digit US numbers from raw phone strings.
    Splits on ';', takes digit runs broken by letters (vCard-junk aware),
    keeps runs >= 7 digits, normalizes 11-digit 1+10 to last 10."""
    out = set()
    for v in raw_values or []:
        if not isinstance(v, str):
            continue
        for chunk in v.split(';'):
            for run in re.findall(r'\d+', chunk):
                if len(run) < 7:
                    continue
                if len(run) == 11 and run.startswith('1'):
                    run = run[1:]
                if len(run) == 10:
                    out.add(run)
                elif len(run) == 7:
                    out.add(run)
    return out

def norm_emails(raw_values):
    out = set()
    for v in raw_values or []:
        if not isinstance(v, str):
            continue
        for chunk in v.split(';'):
            e = chunk.strip().lower()
            if re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', e) and 'item' not in e:
                out.add(e)
    return out

def is_email_name(name):
    return bool(name) and '@' in name

# ---------- loaders (read-only) ----------
def load_iphone():
    recs = []
    for f in sorted(glob.glob(os.path.join(PULLS, 'iphone-2026-11-22', 'page-*.json'))):
        d = json.load(open(f))
        for c in d['contacts']:
            recs.append({'src': 'iphone', 'id': c['contact_id'],
                         'name': c.get('display_name') or '',
                         'emails': norm_emails(c.get('emails') or []),
                         'phones': norm_phones(c.get('phones') or [])})
    return recs

def load_ipad():
    recs = []
    for f in sorted(glob.glob(os.path.join(PULLS, 'ipad-2026-11-22', 'page-*.json'))):
        d = json.load(open(f))
        for c in d['contacts']:
            pid = c['contact_id']
            base = pid.split(':')[0]
            recs.append({'src': 'ipad', 'id': pid, 'base': base,
                         'name': c.get('display_name') or '',
                         'emails': norm_emails(c.get('emails') or []),
                         'phones': norm_phones(c.get('phones') or [])})
    return recs

def load_google():
    recs = []
    d = json.load(open(os.path.join(PULLS, 'google-contacts-2026-11-22', 'all-contacts.json')))
    for c in d:
        names = c.get('names') or []
        disp = names[0].get('displayName', '') if names else ''
        emails = norm_emails([e.get('value', '') for e in (c.get('emailAddresses') or [])])
        ph = []
        for p in (c.get('phoneNumbers') or []):
            ph.append(p.get('canonicalForm') or p.get('value') or '')
        rid = c.get('resourceName', '')
        recs.append({'src': 'google', 'id': rid, 'name': disp,
                     'emails': emails, 'phones': norm_phones(ph)})
    return recs

def load_outlook():
    recs = []
    for f in sorted(glob.glob(os.path.join(PULLS, 'outlook-contacts-2026-11-22', 'page-*.json'))):
        d = json.load(open(f))
        for c in d['contacts']:
            recs.append({'src': 'outlook', 'id': c['resource_name'],
                         'name': c.get('display_name') or '',
                         'emails': norm_emails(c.get('emails') or []),
                         'phones': set()})  # Outlook exposes NO phones
    return recs

def load_mac():
    recs = []
    d = json.load(open(os.path.join(PULLS, 'mac-contacts-2026-11-22', 'mac-merged-2026-11-22.json')))
    for c in d:
        recs.append({'src': 'mac', 'id': c['platformId'],
                     'name': c.get('displayName') or '',
                     'emails': norm_emails([e.get('value', '') for e in (c.get('emails') or [])]),
                     'phones': norm_phones([p.get('value', '') for p in (c.get('phones') or [])])})
    return recs

def enrich(recs):
    for r in recs:
        disp, core, fl = norm_name(r['name'])
        r['disp'] = disp
        r['core'] = core
        r['fl'] = fl
        r['is_protected'] = core in PROTECTED_CORES
        r['is_email_name'] = is_email_name(disp)
        r['score'] = len(r['emails']) + len(r['phones'])  # completeness
    return recs

def short_id(src, rid):
    if src in ('iphone', 'ipad', 'mac'):
        return rid.split(':')[0][:8]
    if src == 'google':
        return rid.split('/')[-1][:8]
    return rid[-12:]

# ---------- within-source grouping ----------
def within_source_groups(recs, src):
    """Returns dict with exact_content groups and same-name-differing groups.
    exact_content: same normalized name + same phone set + same email set.
    same_fl: same first+last key, content differs (superset of exact_name)."""
    by_content = defaultdict(list)
    by_fl = defaultdict(list)
    for r in recs:
        if r['is_email_name'] or not r['fl']:
            continue
        key = (r['core'], frozenset(r['phones']), frozenset(r['emails']))
        by_content[key].append(r)
        by_fl[r['fl']].append(r)
    exact = {k: v for k, v in by_content.items() if len(v) > 1}
    # same first+last with differing content (exclude pure exact-content sets
    # only when ALL members are byte-identical; keep them flagged instead)
    fl_groups = {}
    for k, v in by_fl.items():
        if len(v) > 1:
            # never merge a known false pair: split by core if both sides present
            cores = {m['core'] for m in v}
            split = False
            for a in cores:
                for b in cores:
                    if forbidden_pair(a, b):
                        split = True
            if split:
                by_core = defaultdict(list)
                for m in v:
                    by_core[m['core']].append(m)
                for core, members in by_core.items():
                    if len(members) > 1:
                        fl_groups[(k, core)] = members
            else:
                fl_groups[k] = v
    return exact, fl_groups

# ---------- cross-source grouping ----------
def cross_source_groups(all_recs):
    """Union-find over fresh sources (+ipad flagged). Union rule: same
    first+last key AND (share >=1 email OR share >=1 phone OR both have
    no email and no phone). Shared phone/email across DIFFERENT names is
    contamination — never a union signal on its own."""
    recs = [r for r in all_recs if r['fl'] and not r['is_email_name']]
    n = len(recs)
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    by_fl = defaultdict(list)
    for i, r in enumerate(recs):
        by_fl[r['fl']].append(i)
    for fl, idxs in by_fl.items():
        for a in range(len(idxs)):
            for b in range(a + 1, len(idxs)):
                ra, rb = recs[idxs[a]], recs[idxs[b]]
                if ra['src'] == rb['src']:
                    continue
                if forbidden_pair(ra['core'], rb['core']):
                    continue
                share_e = bool(ra['emails'] & rb['emails'])
                share_p = bool(ra['phones'] & rb['phones'])
                neither = (not ra['emails'] and not ra['phones'] and
                           not rb['emails'] and not rb['phones'])
                if share_e or share_p or neither:
                    union(idxs[a], idxs[b])
    groups = defaultdict(list)
    for i, r in enumerate(recs):
        groups[find(i)].append(r)
    return [v for v in groups.values()
            if len({x['src'] for x in v}) > 1]

def field_diff(members):
    """Describe field differences across members of a group."""
    emails = set().union(*[m['emails'] for m in members]) if members else set()
    phones = set().union(*[m['phones'] for m in members]) if members else set()
    names = {m['disp'] for m in members}
    diffs = []
    if len(names) > 1:
        diffs.append('name variants: ' + ' | '.join(sorted(names)))
    all_e = [m['emails'] for m in members]
    all_p = [m['phones'] for m in members]
    if len({frozenset(x) for x in all_e}) > 1:
        diffs.append('emails differ across members')
    if len({frozenset(x) for x in all_p}) > 1:
        diffs.append('phones differ across members')
    return diffs, emails, phones

def pick_survivor(members, fresh_first=True):
    """Fullest record wins; fresh sources beat stale iPad; ties -> first id."""
    order = {'iphone': 0, 'mac': 1, 'google': 2, 'outlook': 3, 'ipad': 4}
    return sorted(members, key=lambda m: (-m['score'], order.get(m['src'], 9), m['id']))[0]

def main():
    iphone = enrich(load_iphone())
    ipad_raw = enrich(load_ipad())
    google = enrich(load_google())
    outlook = enrich(load_outlook())
    mac = enrich(load_mac())
    print(f"loaded: iphone={len(iphone)} ipad_raw={len(ipad_raw)} google={len(google)} outlook={len(outlook)} mac={len(mac)}")

    # --- iPad UUID-base collapse (:ABPerson suffix double-counts) ---
    seen_base = {}
    ipad_collapsed = []
    dup_base = 0
    for r in ipad_raw:
        b = r['base']
        if b in seen_base:
            dup_base += 1
            prev = seen_base[b]
            # keep the fuller record
            if r['score'] > prev['score']:
                ipad_collapsed.remove(prev)
                ipad_collapsed.append(r)
                seen_base[b] = r
            continue
        seen_base[b] = r
        ipad_collapsed.append(r)
    print(f"ipad: raw={len(ipad_raw)} uuid-base-collapsed={len(ipad_collapsed)} suffix-dupes-removed={dup_base}")

    sources = {'iphone': iphone, 'ipad': ipad_collapsed, 'google': google,
               'outlook': outlook, 'mac': mac}

    # --- within-source groups ---
    within = {}
    for src, recs in sources.items():
        exact, fl = within_source_groups(recs, src)
        within[src] = {'exact': exact, 'fl': fl}
        print(f"{src}: exact_content={len(exact)} (+{sum(len(v)-1 for v in exact.values())} extra) "
              f"first_last={len(fl)}")

    # --- cross-source groups (fresh 4 + ipad) ---
    all_recs = iphone + google + outlook + mac + ipad_collapsed
    xgroups = cross_source_groups(all_recs)
    print(f"cross-source groups: {len(xgroups)}")

    # --- protected presence ---
    prot = {}
    canon = {('aaron', 'wharton'): 'Aaron Wharton',
             ('christopher', 'snyder'): 'Christopher Snyder',
             ('lindsay', 'sembrat'): 'Lindsay Sembrat',
             ('lindsay', 'elyse', 'sembrat'): 'Lindsay Sembrat'}
    for src, recs in sources.items():
        for r in recs:
            if r['is_protected']:
                prot.setdefault(canon[r['core']], []).append(
                    (src, r['id'], r['disp'], sorted(r['emails']), sorted(r['phones'])))

    # --- build JSON output ---
    out = {
        'generated': '2026-11-27',
        'basis': 'Phase 1 pulls Nov 22, 2026 (inventory-2026-11-22.md)',
        'rule': 'READ-ONLY list. Nothing merged, deleted, or modified anywhere. Robert taps each group.',
        'sources': {s: len(v) for s, v in sources.items()},
        'ipad_note': 'STALE Nov 17 data; iPad groups flagged STALE — re-audit after iPad re-syncs before acting.',
        'ipad_suffix_correction': {'raw_rows': len(ipad_raw), 'uuid_base_records': len(ipad_collapsed),
                                   'suffix_dupes_removed': dup_base},
        'protected': {k: [{'src': s, 'id': i, 'display_name': dn, 'emails': e, 'phones': p}
                          for (s, i, dn, e, p) in v]
                      for k, v in prot.items()},
        'within_source': {},
        'cross_source': [],
        'counts': {},
    }

    for src, w in within.items():
        sec = {'exact_content': [], 'same_first_last_differing': [], 'verify_first_empty': []}
        for key, members in sorted(w['exact'].items(), key=lambda kv: kv[0][0]):
            if any(m['is_protected'] for m in members):
                continue  # protected handled separately
            entry = {
                'name': members[0]['disp'], 'src': src, 'stale': src == 'ipad',
                'members': [{'id': m['id'], 'short': short_id(src, m['id']),
                             'name': m['disp'], 'emails': sorted(m['emails']),
                             'phones': sorted(m['phones'])} for m in members]}
            # Degenerate: every member has NO email and NO phone — same name
            # and nothing else. NOT a safe delete: could be two same-named
            # people or a shell + an address-only record invisible here.
            if all(not m['emails'] and not m['phones'] for m in members):
                entry['action'] = ('verify-first: no email/phone on any copy — '
                                   'check on the device / in Outlook before deleting')
                sec['verify_first_empty'].append(entry)
                continue
            surv = pick_survivor(members)
            entry['survivor'] = surv['id']
            entry['delete'] = [m['id'] for m in members if m is not surv]
            sec['exact_content'].append(entry)
        for fl, members in sorted(w['fl'].items(), key=lambda kv: str(kv[0])):
            if any(m['is_protected'] for m in members):
                continue
            # skip groups that are purely exact-content (already in exact list)
            keys = {(m['core'], frozenset(m['phones']), frozenset(m['emails'])) for m in members}
            if len(keys) == 1:
                continue
            diffs, _, _ = field_diff(members)
            surv = pick_survivor(members)
            fl_key = fl[0] if (isinstance(fl, tuple) and len(fl) == 2
                              and isinstance(fl[0], tuple)) else fl
            sec['same_first_last_differing'].append({
                'name': members[0]['disp'], 'src': src, 'stale': src == 'ipad',
                'first_last': list(fl_key),
                'members': [{'id': m['id'], 'short': short_id(src, m['id']),
                             'name': m['disp'], 'emails': sorted(m['emails']),
                             'phones': sorted(m['phones'])} for m in members],
                'field_differences': diffs,
                'recommended_survivor': surv['id'],
                'action': 'review-merge: keep survivor, fold other members\' fields in, delete the rest'})
        out['within_source'][src] = sec

    for members in sorted(xgroups, key=lambda g: (sorted({m['disp'].lower() for m in g})[0])):
        if any(m['is_protected'] for m in members):
            continue
        srcs = sorted({m['src'] for m in members})
        diffs, _, _ = field_diff(members)
        surv = pick_survivor(members)
        # confidence: high when members share an email/phone; low when the
        # group is held together by name only and no member has any contact info
        any_contact = any(m['emails'] or m['phones'] for m in members)
        shared_contact = False
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                if (members[i]['emails'] & members[j]['emails']) or \
                   (members[i]['phones'] & members[j]['phones']):
                    shared_contact = True
        confidence = 'high — shared email/phone' if shared_contact else \
                     ('medium — same name, contact info present but not shared' if any_contact
                      else 'LOW — name only, no email/phone on any member; verify first')
        out['cross_source'].append({
            'name': sorted({m['disp'] for m in members}, key=len)[0],
            'sources': srcs,
            'stale_ipad_included': 'ipad' in srcs,
            'confidence': confidence,
            'members': [{'src': m['src'], 'id': m['id'], 'short': short_id(m['src'], m['id']),
                         'name': m['disp'], 'emails': sorted(m['emails']),
                         'phones': sorted(m['phones'])} for m in members],
            'field_differences': diffs,
            'recommended_survivor': {'src': surv['src'], 'id': surv['id']},
            'action': 'HIS CALL — same person legitimately sits in multiple address books; '
                      'deleting from a source removes them from that address book. '
                      'Only merge/delete across sources if he picks ONE source of truth '
                      '(Idea #10 pick still open: Google, Outlook, or keep separate).'})

    # --- counts ---
    safe_exact = {s: len(out['within_source'][s]['exact_content']) for s in sources}
    safe_extra = {s: sum(len(g['delete']) for g in out['within_source'][s]['exact_content']) for s in sources}
    review = {s: len(out['within_source'][s]['same_first_last_differing']) for s in sources}
    review_removable = {s: sum(len(g['members']) - 1 for g in out['within_source'][s]['same_first_last_differing']) for s in sources}
    xgroups_fresh = [g for g in out['cross_source'] if not g['stale_ipad_included']]
    xgroups_stale = [g for g in out['cross_source'] if g['stale_ipad_included']]
    xconflict = sum(1 for g in out['cross_source'] if g['field_differences'])
    xlow = sum(1 for g in out['cross_source'] if g['confidence'].startswith('LOW'))
    verify_empty = {s: len(out['within_source'][s]['verify_first_empty']) for s in sources}
    verify_empty_copies = {s: sum(len(g['members']) - 1 for g in out['within_source'][s]['verify_first_empty']) for s in sources}
    out['counts'] = {
        'safe_exact_content_groups': safe_exact,
        'safe_exact_extra_copies_removable': safe_extra,
        'total_safe_exact_groups': sum(safe_exact.values()),
        'total_safe_exact_copies_removable': sum(safe_extra.values()),
        'verify_first_empty_groups': verify_empty,
        'verify_first_empty_extra_copies': verify_empty_copies,
        'total_verify_first_empty_groups': sum(verify_empty.values()),
        'review_first_last_groups': review,
        'review_groups_removable_if_all_merged': review_removable,
        'total_review_groups': sum(review.values()),
        'total_review_removable_if_all_merged': sum(review_removable.values()),
        'cross_source_groups_total': len(out['cross_source']),
        'cross_source_groups_fresh_only': len(xgroups_fresh),
        'cross_source_groups_with_stale_ipad': len(xgroups_stale),
        'cross_source_groups_with_field_conflicts': xconflict,
        'cross_source_low_confidence_name_only': xlow,
        'protected_names': list(prot.keys()),
    }
    with open(os.path.join(BASE, 'grouped-list-2026-11-27.json'), 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out['counts'], indent=1))
    return out

if __name__ == '__main__':
    main()

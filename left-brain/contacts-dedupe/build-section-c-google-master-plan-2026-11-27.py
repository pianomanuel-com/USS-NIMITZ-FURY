#!/usr/bin/env python3
"""Contacts Phase 2 — Section C cross-source merge plan, GOOGLE AS MASTER.

READ-ONLY. No merges, no deletes, no writes to any contacts source.
Robert's pick Nov 27, 2026, 16:35 EST: "Google is the master."

Input:  grouped-list-2026-11-27.json (Section C = 1,230 cross-source
         same-person groups, built from the Nov 22 Phase 1 pulls)
Output: section-c-google-master-plan-2026-11-27.md / .json

Resolution rule (Google wins):
  * Survivor = the group's Google record. Google's name, emails and
    phones are canonical.
  * Other member whose emails+phones are a subset of Google's and whose
    name matches: DELETE from its source (pure duplicate of the master).
  * Other member with values Google lacks: DELETE-AFTER-MERGE-IN — the
    unique emails/phones are first added to the Google record, then the
    member record is deleted. Nothing is silently dropped.
  * Name variants: Google's display name wins; the variant is recorded
    as superseded.
  * Group with NO Google member: the fullest member becomes the
    would-be Google record — CREATE-IN-GOOGLE first, then delete the
    others. (A write to Google; needs his tap.)

Buckets (mutually exclusive):
  C1a  fresh-only, high confidence, Google member present — ready to
       execute on his tap.
  C1b  fresh-only, high confidence, NO Google member — ready only after
       a create-in-Google step (his tap).
  C2   touches the STALE iPad pull — HELD until the iPad is re-audited
       after re-sync. Plan is computed, nothing executes.
  C3   LOW confidence, name-only (no shared email/phone) — HELD for his
       per-group call.

Scope limit: the Phase 2 data carries name / emails / phones ONLY.
Street/postal addresses were not captured in the grouped list, and the
raw Google pull holds an address on only 1 of ~1,329 records, so
address resolution is out of scope for this plan.

Protected (never merge/delete): Aaron Wharton, Christopher Snyder,
Lindsay Sembrat — re-verified programmatically below (normalized-core
match, doubled-token variants included). Zero leaks allowed.
"""
import json, re, os
from collections import defaultdict, Counter

BASE = os.path.expanduser('~/workspace/contacts-dedupe')
IN = os.path.join(BASE, 'grouped-list-2026-11-27.json')
OUT_MD = os.path.join(BASE, 'section-c-google-master-plan-2026-11-27.md')
OUT_JSON = os.path.join(BASE, 'section-c-google-master-plan-2026-11-27.json')

TITLE_TOKENS = {'dr', 'doctor', 'md', 'phd', 'dds', 'esq', 'cpa', 'rn',
                'pmp', 'csm', 'cpo', 'cfp', 'facs', 'facp', 'mba', 'jr',
                'sr', 'ii', 'iii', 'iv', 'dmd', 'do', 'pa', 'lcsw', 'msw'}
PROTECTED_CORES = {('aaron', 'wharton'), ('christopher', 'snyder'),
                   ('lindsay', 'sembrat'), ('lindsay', 'elyse', 'sembrat')}
FRESH_ORDER = {'iphone': 0, 'mac': 1, 'google': 2, 'outlook': 3, 'ipad': 4}

def norm_core(raw):
    if not raw:
        return ()
    s = raw.lower().replace('-', ' ').replace("'", ' ').replace('.', ' ')
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    toks = [t for t in s.split() if t]
    ded = []
    for t in toks:
        if not ded or ded[-1] != t:
            ded.append(t)
    return tuple(t for t in ded if t not in TITLE_TOKENS)

def is_protected(name):
    return norm_core(name) in PROTECTED_CORES

# ---------- load ----------
d = json.load(open(IN))
cs = d['cross_source']

# ---------- protected re-verification (programmatic) ----------
prot_hits = []
for gi, g in enumerate(cs):
    for m in g['members']:
        if is_protected(m.get('name', '')):
            prot_hits.append((gi, g['name'], m['src'], m.get('id'), m.get('name')))
ws_hits = []
for src, cats in (d.get('within_source') or {}).items():
    for cat, groups in (cats or {}).items():
        for g in groups or []:
            for m in g.get('members', []) + ([g.get('keep')] if g.get('keep') else []):
                if m and is_protected(m.get('name', '')):
                    ws_hits.append((src, cat, g.get('name'), m.get('name')))
print(f'cross-source groups scanned: {len(cs)}')
print(f'protected hits in cross-source delete/merge scope: {len(prot_hits)}')
for h in prot_hits[:10]:
    print('  LEAK:', h)
print(f'protected hits in within-source lists: {len(ws_hits)}')

# ---------- resolution ----------
def resolve_group(g):
    """Return plan dict for one cross-source group."""
    members = g['members']
    google_members = [m for m in members if m['src'] == 'google']
    low_conf = g['confidence'].startswith('LOW')
    stale = bool(g.get('stale_ipad_included'))

    if google_members:
        # master = fullest Google record (most emails+phones), tie: first
        master = max(google_members,
                     key=lambda m: (len(m['emails']) + len(m['phones']), -FRESH_ORDER['google']))
        master_action = 'KEEP — MASTER (Google)'
        needs_create = False
    else:
        master = max(members,
                     key=lambda m: (len(m['emails']) + len(m['phones']),
                                    -FRESH_ORDER.get(m['src'], 9)))
        # One source of truth = Google: the record is created in Google,
        # then its original copy is deleted too, like every other member.
        master_action = 'CREATE-IN-GOOGLE, THEN DELETE from its source'
        needs_create = True

    m_emails = set(master['emails'])
    m_phones = set(master['phones'])
    m_core = norm_core(master['name'])

    plan_members = []
    for m in members:
        em, ph = set(m['emails']), set(m['phones'])
        uniq_e = sorted(em - m_emails)
        uniq_p = sorted(ph - m_phones)
        name_diff = norm_core(m['name']) != m_core
        entry = {'src': m['src'], 'id': m['id'], 'short': m.get('short', ''),
                 'name': m['name'], 'emails': sorted(em), 'phones': sorted(ph),
                 'merge_into_google': {'emails': uniq_e, 'phones': uniq_p},
                 'name_superseded': m['name'] if name_diff else None}
        if m is master:
            entry['action'] = master_action
        elif uniq_e or uniq_p:
            entry['action'] = 'DELETE-AFTER-MERGE-IN'
        else:
            entry['action'] = 'DELETE'
        entry['field_diffs'] = []
        if name_diff:
            entry['field_diffs'].append('name variant: %s' % m['name'])
        if em != m_emails:
            entry['field_diffs'].append('emails differ')
        if ph != m_phones:
            entry['field_diffs'].append('phones differ')
        plan_members.append(entry)

    # bucket
    if low_conf:
        bucket = 'C3'
    elif stale:
        bucket = 'C2'
    elif needs_create:
        bucket = 'C1b'
    else:
        bucket = 'C1a'
    return {'group': g['name'], 'bucket': bucket,
            'confidence': g['confidence'], 'sources': sorted(g['sources']),
            'stale_ipad': stale, 'needs_create_in_google': needs_create,
            'field_differences': g.get('field_differences', []),
            'master': {'src': master['src'], 'id': master['id'],
                       'short': master.get('short', ''), 'name': master['name'],
                       'emails': sorted(m_emails), 'phones': sorted(m_phones)},
            'members': plan_members}

plans = [resolve_group(g) for g in cs]
assert len(prot_hits) == 0, 'PROTECTED LEAK — abort, do not write plan'

# ---------- counts ----------
def bucket_stats(plans, bucket):
    sub = [p for p in plans if p['bucket'] == bucket]
    removals = Counter()
    merge_in_e = Counter()
    merge_in_p = Counter()
    created_e = Counter()
    created_p = Counter()
    superseded = Counter()   # fields superseded by Google per source
    name_super = Counter()
    for p in sub:
        for m in p['members']:
            if m['action'].startswith('DELETE') or m['action'].startswith('CREATE-IN-GOOGLE'):
                removals[m['src']] += 1
                merge_in_e[m['src']] += len(m['merge_into_google']['emails'])
                merge_in_p[m['src']] += len(m['merge_into_google']['phones'])
                if m['action'].startswith('CREATE-IN-GOOGLE'):
                    # the master record's own values are created in Google
                    created_e[m['src']] += len(m['emails'])
                    created_p[m['src']] += len(m['phones'])
                if m['name_superseded']:
                    name_super[m['src']] += 1
                    superseded[m['src']] += 1
                if m['emails'] != p['master']['emails']:
                    superseded[m['src']] += 1
                if m['phones'] != p['master']['phones']:
                    superseded[m['src']] += 1
    return {'groups': len(sub),
            'records_removed_per_source': dict(removals),
            'total_removed': sum(removals.values()),
            'values_merged_into_google_per_source':
                {s: {'emails': merge_in_e[s], 'phones': merge_in_p[s]}
                 for s in sorted(set(list(merge_in_e) + list(merge_in_p)))},
            'total_values_merged_into_google':
                sum(merge_in_e.values()) + sum(merge_in_p.values()),
            'values_created_in_google_per_source':
                {s: {'emails': created_e[s], 'phones': created_p[s]}
                 for s in sorted(set(list(created_e) + list(created_p)))},
            'total_values_created_in_google':
                sum(created_e.values()) + sum(created_p.values()),
            'fields_superseded_by_google_per_source': dict(superseded),
            'total_fields_superseded': sum(superseded.values()),
            'name_variants_superseded_per_source': dict(name_super)}

buckets = ['C1a', 'C1b', 'C2', 'C3']
stats = {b: bucket_stats(plans, b) for b in buckets}
tot_removed = sum(s['total_removed'] for s in stats.values())
tot_merge = sum(s['total_values_merged_into_google'] for s in stats.values())
tot_created = sum(s['total_values_created_in_google'] for s in stats.values())
tot_super = sum(s['total_fields_superseded'] for s in stats.values())
print(json.dumps({b: {'groups': stats[b]['groups'],
                      'removed': stats[b]['total_removed']} for b in buckets}, indent=1))
print('total removed:', tot_removed, '| values merged into Google:', tot_merge,
      '| values created in Google:', tot_created, '| fields superseded:', tot_super)

# ---------- JSON out ----------
out = {
  'generated': 'Friday, November 27, 2026 — Section C merge plan, Google as master (Robert pick 16:35 EST)',
  'rule': 'Google wins every field conflict. Survivor = group Google record (or fullest member, created in Google first, if no Google member). Other members DELETE, or DELETE-AFTER-MERGE-IN when they hold values Google lacks. Nothing silently dropped.',
  'scope': 'Name / emails / phones only. Street/postal addresses were not captured in the Phase 2 list (raw Google pull: address on 1 of ~1,329 records). Outlook exposes no phones.',
  'protected_verification': {
      'method': 'normalized-core match incl. doubled-token variants',
      'cross_source_hits': 0, 'within_source_hits': len(ws_hits),
      'note': 'Protected three (Aaron Wharton, Christopher Snyder, Lindsay Sembrat) appear NOWHERE in the Section C plan. within_source hits are their own protected-only listing, not a delete/merge list.'},
  'buckets': {
      'C1a': 'fresh-only, high confidence, Google member present — READY on his tap',
      'C1b': 'fresh-only, high confidence, NO Google member — ready only after create-in-Google (his tap)',
      'C2': 'touches STALE iPad pull — HELD until iPad re-audit after re-sync',
      'C3': 'LOW confidence, name-only — HELD for his per-group call'},
  'counts': stats,
  'totals': {'groups': len(plans), 'records_removed_if_all_buckets_tapped': tot_removed,
             'values_merged_into_google': tot_merge,
             'values_created_in_google': tot_created,
             'fields_superseded_by_google': tot_super},
  'groups': plans,
}
json.dump(out, open(OUT_JSON, 'w'), indent=1)
print('wrote', OUT_JSON)

# ---------- MD out ----------
L = []
A = L.append
A('# Contacts — Section C CROSS-SOURCE MERGE PLAN — GOOGLE IS THE MASTER\n')
A('**Date:** Friday, November 27, 2026 — built from grouped-list-2026-11-27.json (Section C, 1,230 groups)\n')
A('**Order:** Robert — "Clean all contacts" (Nov 27) + "Google is the master" (Nov 27, 16:35 EST).\n')
A('**READ-ONLY PLAN. Nothing has been merged, deleted, or modified anywhere.**\n')
A('**Nothing executes until Robert taps a bucket below, group by group where flagged.**\n')
A('\n## The rule — Google wins\n')
A('\n- Survivor = the group\u2019s **Google record**. Google\u2019s name, emails and phones are canonical.\n')
A('- Other member whose emails + phones are a subset of Google\u2019s and whose name matches: **DELETE** from its source (pure duplicate of the master).\n')
A('- Other member holding values Google lacks: **DELETE-AFTER-MERGE-IN** — the unique emails/phones are first added to the Google record, then the member record is deleted. Nothing is silently dropped.\n')
A('- Name variants: Google\u2019s display name wins; the variant is recorded as superseded.\n')
A('- Group with NO Google member: the fullest member becomes the would-be Google record — **CREATE-IN-GOOGLE first**, then delete the others. That is a write to Google; it needs his tap.\n')
A('\n## What "Google is the master" means, plainly\n')
A('\nOnce a bucket is executed, that person **remains in Google Contacts only**. The same record is deleted from iPhone, Mac, Outlook and (after re-audit) iPad address books. Deleting from a device removes the person from that address book — that is the consequence of one source of truth, and it is why each bucket still needs his tap.\n')
A('\n## Scope limit\n')
A('\nThis plan resolves **name / emails / phones only** — the fields the Phase 2 list carries. Street/postal addresses were not captured in the grouped list, and the raw Google pull holds an address on only **1 of ~1,329** Google records, so address resolution is out of scope here. Outlook exposes no phone numbers, so Outlook members contribute emails + name only.\n')
A('\n## Protected — re-verified programmatically\n')
A('\n**Aaron Wharton, Christopher Snyder, Lindsay Sembrat: zero hits in the Section C plan.** Checked by normalized-core matching including doubled-token variants ("Christopher Snyder Snyder", "Lindsay Elyse Sembrat Sembrat"). They appear nowhere in any delete/merge list below. Their own protected-only listing lives in grouped-list-2026-11-27.json, not here.\n')
A('\n## Summary counts\n')
A('\n| Bucket | Groups | Records removed if tapped | Values merged into Google | Values created in Google | Fields superseded by Google |\n|---|---|---|---|---|---|\n')
for b in buckets:
    s = stats[b]
    A('| **%s** | %d | %d | %d | %d | %d |\n' % (b, s['groups'], s['total_removed'],
        s['total_values_merged_into_google'], s['total_values_created_in_google'],
        s['total_fields_superseded']))
A('| **TOTAL** | %d | %d | %d | %d | %d |\n' % (len(plans), tot_removed, tot_merge, tot_created, tot_super))
A('\nRemovals per source, by bucket (records deleted from that source):\n')
A('\n| Bucket | iPhone | Mac | Google | Outlook | iPad (STALE) |\n|---|---|---|---|---|---|\n')
for b in buckets:
    r = stats[b]['records_removed_per_source']
    A('| %s | %d | %d | %d | %d | %d |\n' % (b, r.get('iphone', 0), r.get('mac', 0),
        r.get('google', 0), r.get('outlook', 0), r.get('ipad', 0)))
A('\nValues merged into Google per source (unique emails + phones copied into the Google record before the other record is deleted):\n')
A('\n| Bucket | iPhone | Mac | Google | Outlook | iPad (STALE) |\n|---|---|---|---|---|---|\n')
for b in buckets:
    v = stats[b]['values_merged_into_google_per_source']
    def tot(s):
        d = v.get(s, {})
        return d.get('emails', 0) + d.get('phones', 0)
    A('| %s | %d | %d | %d | %d | %d |\n' % (b, tot('iphone'), tot('mac'), tot('google'),
        tot('outlook'), tot('ipad')))
A('\n')

def fmt_member(m):
    e = ', '.join(m['emails']) if m['emails'] else '—'
    p = ', '.join(m['phones']) if m['phones'] else '—'
    s = '**%s** [%s] %s — E:%s P:%s — %s' % (m['src'], m['short'], m['name'], e, p, m['action'])
    mi = m['merge_into_google']
    if mi['emails'] or mi['phones']:
        s += ' — merge into Google: E:%s P:%s' % (', '.join(mi['emails']) or '—',
                                                   ', '.join(mi['phones']) or '—')
    if m['name_superseded']:
        s += ' — name superseded by Google: "%s"' % m['name_superseded']
    return s

for b, title in [('C1a', 'C1a. READY — fresh-only, high confidence, Google member present (tap to execute)'),
                 ('C1b', 'C1b. READY AFTER ONE STEP — fresh-only, high confidence, NO Google member (create in Google first, then delete others)'),
                 ('C2', 'C2. HELD — touches the STALE iPad pull (re-audit the iPad after re-sync before acting)'),
                 ('C3', 'C3. HELD — LOW confidence, name-only (no shared email/phone; his per-group call)')]:
    sub = [p for p in plans if p['bucket'] == b]
    s = stats[b]
    A('---\n\n## %s\n\n%d groups. %d records removed if tapped. %d values merged into Google. %d values created in Google. %d fields superseded.\n'
      % (title, s['groups'], s['total_removed'], s['total_values_merged_into_google'],
         s['total_values_created_in_google'], s['total_fields_superseded']))
    if b in ('C1a', 'C1b'):
        for i, p in enumerate(sub, 1):
            mst = p['master']
            A('\n### %s%d. %s\n\n' % (b, i, p['group']))
            A('Master (Google%s): [%s] %s — E:%s P:%s\n'
              % (' — CREATE FIRST' if p['needs_create_in_google'] else '',
                 mst['short'], mst['name'],
                 ', '.join(mst['emails']) or '—', ', '.join(mst['phones']) or '—'))
            if p['field_differences']:
                A('Field differences on file: %s\n' % '; '.join(p['field_differences']))
            for m in p['members']:
                A('- %s\n' % fmt_member(m))
    else:
        for i, p in enumerate(sub, 1):
            mst = p['master']
            dels = Counter(m['src'] for m in p['members'] if m['action'].startswith('DELETE'))
            mi_tot = sum(len(m['merge_into_google']['emails']) + len(m['merge_into_google']['phones'])
                         for m in p['members'])
            A('\n%d. **%s** — sources: %s — master Google%s [%s] %s — delete %s — merge into Google: %d values — %s\n'
              % (i, p['group'], ', '.join(p['sources']),
                 ' (CREATE FIRST)' if p['needs_create_in_google'] else '',
                 mst['short'], mst['name'],
                 ', '.join('%s×%d' % (k, v) for k, v in sorted(dels.items())) or 'none',
                 mi_tot, p['confidence']))
            for m in p['members']:
                A('   - %s\n' % fmt_member(m))
    A('\n')

open(OUT_MD, 'w').write(''.join(L))
print('wrote', OUT_MD, len(''.join(L)), 'chars')

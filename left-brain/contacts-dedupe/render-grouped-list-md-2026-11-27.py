#!/usr/bin/env python3
"""Render grouped-list-2026-11-27.json as the human-readable grouped list .md.
Read-only: reads the JSON, writes the .md next to it."""
import json, os
from collections import Counter

BASE = os.path.expanduser('~/workspace/contacts-dedupe')
d = json.load(open(os.path.join(BASE, 'grouped-list-2026-11-27.json')))
c = d['counts']
SRC_LABEL = {'iphone': 'iPhone', 'ipad': 'iPad (STALE)', 'google': 'Google',
             'outlook': 'Outlook', 'mac': 'Mac'}

def fmt_list(vals):
    return ', '.join(vals) if vals else '—'

def member_line(m):
    return f"{m['name']} [{m['short']}] E:{fmt_list(m['emails'])} P:{fmt_list(m['phones'])}"

lines = []
A = lines.append
A('# Contacts — Phase 2 GROUPED DUPLICATE LIST')
A('')
A('**Date:** Friday, November 27, 2026 — built from the Nov 22, 2026 Phase 1 pulls')
A('**Order:** Robert — "Clean all contacts." Aggressive clean dedupe everywhere.')
A('**READ-ONLY LIST. Nothing has been merged, deleted, or modified anywhere.')
A('**Nothing is deleted until Robert taps the grouped list below, group by group.**')
A('**Safety net:** his confirmed successful Time Machine run. Deletions happen on BOTH places (devices + mail contacts) once tapped.')
A('')
A('## Basis and freshness')
A('')
A('| Source | Contacts | Freshness |')
A('|---|---|---|')
A('| iPhone 17 Pro | 1,420 | FRESH — Nov 22 |')
A('| MacBook (M1) | 1,419 | FRESH — Nov 22, live pull |')
A('| Google Contacts | 1,329 | FRESH — Nov 22 |')
A('| Outlook Contacts | 1,330 | FRESH — Nov 22 (no phones exposed) |')
A('| iPad Pro 12.9" | 2,444 | **STALE — Nov 17, offline since Nov 17 — re-audit before acting** |')
A('| Mini iPad | — | NOT PAIRED — no data |')
A('| "18-inch iPad" | — | NOT PAIRED — no data |')
A('')
A('Matching: normalized name (titles stripped, doubled tokens collapsed, hyphens = spaces) +')
A('normalized phone (last 10 digits, vCard-junk aware) + normalized email. Shared phone/email')
A('across DIFFERENT names is contamination, never a delete signal.')
A('')
A('## Summary counts')
A('')
A('| Category | Groups | Records removed if tapped |')
A('|---|---|---|')
A('| **A. Safe exact-content deletes** | **%d** | **%d extra copies** |' % (
    c['total_safe_exact_groups'], c['total_safe_exact_copies_removable']))
A('| &nbsp;&nbsp;iPhone | %d | %d |' % (c['safe_exact_content_groups']['iphone'], c['safe_exact_extra_copies_removable']['iphone']))
A('| &nbsp;&nbsp;Mac | %d | %d |' % (c['safe_exact_content_groups']['mac'], c['safe_exact_extra_copies_removable']['mac']))
A('| &nbsp;&nbsp;Google | %d | %d |' % (c['safe_exact_content_groups']['google'], c['safe_exact_extra_copies_removable']['google']))
A('| &nbsp;&nbsp;Outlook | %d | %d |' % (c['safe_exact_content_groups']['outlook'], c['safe_exact_extra_copies_removable']['outlook']))
A('| &nbsp;&nbsp;iPad (STALE) | %d | %d |' % (c['safe_exact_content_groups']['ipad'], c['safe_exact_extra_copies_removable']['ipad']))
A('| **B. Review first+last merges** | **%d** | **%d if all merged** |' % (
    c['total_review_groups'], c['total_review_removable_if_all_merged']))
A('| &nbsp;&nbsp;iPhone | %d | %d |' % (c['review_first_last_groups']['iphone'], c['review_groups_removable_if_all_merged']['iphone']))
A('| &nbsp;&nbsp;Mac | %d | %d |' % (c['review_first_last_groups']['mac'], c['review_groups_removable_if_all_merged']['mac']))
A('| &nbsp;&nbsp;Google | %d | %d |' % (c['review_first_last_groups']['google'], c['review_groups_removable_if_all_merged']['google']))
A('| &nbsp;&nbsp;Outlook | %d | %d |' % (c['review_first_last_groups']['outlook'], c['review_groups_removable_if_all_merged']['outlook']))
A('| &nbsp;&nbsp;iPad (STALE) | %d | %d |' % (c['review_first_last_groups']['ipad'], c['review_groups_removable_if_all_merged']['ipad']))
A('| **C. Cross-source same person** | **%d** | — (his call, see §C) |' % c['cross_source_groups_total'])
A('| &nbsp;&nbsp;with field conflicts | %d | |' % c['cross_source_groups_with_field_conflicts'])
A('| &nbsp;&nbsp;name-only, low confidence | %d | |' % c['cross_source_low_confidence_name_only'])
A('| **D. Verify-first empty shells** | **%d** | %d extra copies held |' % (
    c['total_verify_first_empty_groups'],
    sum(c['verify_first_empty_extra_copies'].values())))
A('')
A('**If he taps every safe exact delete (A): %d records removed.** Fresh sources only (no iPad): %d.' % (
    c['total_safe_exact_copies_removable'],
    sum(v for k, v in c['safe_exact_extra_copies_removable'].items() if k != 'ipad')))
A('**If he then taps every review merge (B): %d more removed** (fresh sources only: %d; iPad adds %d).' % (
    c['total_review_removable_if_all_merged'],
    sum(v for k, v in c['review_groups_removable_if_all_merged'].items() if k != 'ipad'),
    c['review_groups_removable_if_all_merged']['ipad']))
A('**Maximum, A + B together: %d records removed** across all five sources.' % (
    c['total_safe_exact_copies_removable'] + c['total_review_removable_if_all_merged']))
A('')
A('Notes on counts vs the Nov 22 inventory: this list finds MORE exact-content groups than the')
A('inventory (iPhone 7 vs 4, Mac 9 vs 7, Google 6 vs 0, Outlook 6 vs 0) because names are')
A('normalized first — doubled-token and title variants ("Corinne Hughes Hughes Dlugonski",')
A('"MD David Diagnostics & Provenzano", "Garden Grill Grill Steakhouse") with identical')
A('phone/email are the same record. The iPad suffix question is settled: the pull holds NO')
A('same-UUID-base double-counts, so the iPad\'s duplicates are genuine duplicate records,')
A('not `:ABPerson` suffix artifacts. iPad safe exact is 413 groups / 445 copies after')
A('removing 3 protected groups and 17 verify-first empty groups from the raw 433.')
A('')

# ---------- Section A ----------
A('---')
A('')
A('## A. SAFE exact-content deletes — tap to delete the extra copies, keep the survivor')
A('')
A('Same normalized name AND same phones AND same emails. Keep one copy per group.')
A('Survivor = fullest record (most phones + emails); fresh sources beat stale iPad.')
A('')
for src in ('iphone', 'mac', 'google', 'outlook', 'ipad'):
    groups = d['within_source'][src]['exact_content']
    A(f"### A.{'ABCDE'[('iphone','mac','google','outlook','ipad').index(src)]} {SRC_LABEL[src]} — {len(groups)} groups, "
      f"{sum(len(g['delete']) for g in groups)} extra copies")
    A('')
    if src == 'ipad':
        A('> ⚠️ STALE — Nov 17 data. Re-pull the iPad after it re-syncs before acting on these.')
        A('')
    for i, g in enumerate(groups, 1):
        surv = next(m for m in g['members'] if m['id'] == g['survivor'])
        dels = [m for m in g['members'] if m['id'] != g['survivor']]
        A(f"{i}. **{g['name']}** — {len(g['members'])} copies; "
          f"KEEP [{surv['short']}] {surv['name']}; DELETE " +
          ', '.join(f"[{m['short']}]" for m in dels) +
          f" — E:{fmt_list(surv['emails'])} P:{fmt_list(surv['phones'])}")
    A('')

# ---------- Section B ----------
A('---')
A('')
A('## B. REVIEW first+last merges — same person, fields differ; keep the survivor, fold fields in')
A('')
A('Same first+last name tokens, but phones/emails/names differ across copies.')
A('Recommended survivor is the fullest record. Check the field differences before tapping.')
A('')
for src in ('iphone', 'mac', 'google', 'outlook', 'ipad'):
    groups = d['within_source'][src]['same_first_last_differing']
    A(f"### B.{'ABCDE'[('iphone','mac','google','outlook','ipad').index(src)]} {SRC_LABEL[src]} — {len(groups)} groups, "
      f"{sum(len(g['members'])-1 for g in groups)} removable if all merged")
    A('')
    if src == 'ipad':
        A('> ⚠️ STALE — Nov 17 data. Re-pull the iPad after it re-syncs before acting on these.')
        A('')
    for i, g in enumerate(groups, 1):
        surv = next(m for m in g['members'] if m['id'] == g['recommended_survivor'])
        A(f"{i}. **{g['name']}** — {len(g['members'])} copies; KEEP [{surv['short']}] {surv['name']}; "
          f"differences: {'; '.join(g['field_differences']) if g['field_differences'] else 'none noted'}")
        for m in g['members']:
            mark = ' ← KEEP' if m['id'] == g['recommended_survivor'] else ''
            A(f"   - {member_line(m)}{mark}")
    A('')

# ---------- Section C ----------
A('---')
A('')
A('## C. CROSS-SOURCE — same person in multiple address books')
A('')
A('**His call — NOT a delete list.** The same person legitimately sits in iPhone, Mac, Google,')
A('Outlook, and iPad at once; deleting from a source removes them from that address book.')
A('Only merge/delete across sources if he picks ONE source of truth (Idea #10 pick still')
A('open: Google, Outlook, or keep the books separate). Recommended survivor = fullest fresh record.')
A('Full member detail for every group is in `grouped-list-2026-11-27.json`.')
A('')
A('Confidence: HIGH = members share an email or phone. LOW = name only, no email/phone on any member — verify first.')
A('')
xgroups = d['cross_source']
for i, g in enumerate(xgroups, 1):
    surv = g['recommended_survivor']
    A(f"{i}. **{g['name']}** — sources: {', '.join(g['sources'])}"
      f"{' (incl. STALE iPad)' if g['stale_ipad_included'] else ''} — {g['confidence']}"
      f"{' — CONFLICT: ' + '; '.join(g['field_differences']) if g['field_differences'] else ' — fields agree'}"
      f" — survivor: {surv['src']} [{surv['id'][:8] if len(surv['id']) > 8 else surv['id']}]")
A('')

# ---------- Section D ----------
A('---')
A('')
A('## D. VERIFY-FIRST empty shells — same name, NO email and NO phone on any copy')
A('')
A('Do NOT delete on name alone: could be two same-named people, or a shell next to an')
A('address-only record invisible to the pull. Check on the device / in Outlook first.')
A('')
for src in ('iphone', 'mac', 'google', 'outlook', 'ipad'):
    groups = d['within_source'][src]['verify_first_empty']
    if not groups:
        continue
    A(f"### {SRC_LABEL[src]} — {len(groups)} groups")
    A('')
    for i, g in enumerate(groups, 1):
        A(f"{i}. **{g['name']}** — {len(g['members'])} copies: " +
          ', '.join(f"[{m['short']}] {m['name']}" for m in g['members']))
    A('')

# ---------- Section E ----------
A('---')
A('')
A('## E. PROTECTED — never merge, never delete')
A('')
A('Aaron Wharton, Christopher Snyder, Lindsay Sembrat. Present ×1 on every fresh source.')
A('Their duplicate copies on the iPad are listed here only — NO action proposed.')
A('')
A('**CORRECTION vs the Nov 22 inventory:** Lindsay Sembrat IS present in Google Contacts')
A('and Outlook Contacts — one record each ("Lindsay Elyse Sembrat", lindsay@synergystaffing.com).')
A('The inventory said she was absent from both; that was wrong (raw-name match missed her).')
A('Her device records carry both phones (4125391433, 4129045300); Google/Outlook carry email only.')
A('')
for name, recs in d['protected'].items():
    A(f"### {name} — {len(recs)} records total")
    A('')
    for r in recs:
        A(f"- {SRC_LABEL.get(r['src'], r['src'])}: \"{r['display_name']}\" "
          f"E:{fmt_list(r['emails'])} P:{fmt_list(r['phones'])}")
    A('')
A('iPad duplicate copies held (no action): Aaron ×2, Christopher ×2 (one is "Christopher Snyder Snyder"),')
A('Lindsay ×3 (one is "Lindsay Elyse Sembrat Sembrat"). Touching them needs his explicit tap.')
A('')

# ---------- Section F ----------
A('---')
A('')
A('## F. FIELD REPAIR — no deletions, updates only (counts from the Nov 22 inventory §4)')
A('')
A('Each repair is an update to one contact — batch only on his tap per category.')
A('')
A('| Repair | iPhone | iPad (STALE) | Google | Outlook | Mac |')
A('|---|---|---|---|---|---|')
A('| Strip vCard junk from phone values | 192 | 336 | 139 | n/a (no phones) | 188 |')
A('| Collapse same number under multiple labels | 5 | 110 | 118 | n/a | — |')
A('| Fix doubled tokens in display name | 23 | 272 | 24 | 23 | 24 |')
A('| Remove short / non-phone values | 47 | 134 | 1 real | n/a | 47 |')
A('| Email in phone field | 0 | 1 | 0 | n/a | 4 |')
A('| Unpack semicolon-packed emails (Outlook) | — | — | — | 214 | — |')
A('| Display name IS an email address (review) | 52 | 85 | 35 | 35 | 52 |')
A('| No phone and no email (verify on device first) | 97 | 118 | 102 bare | 336 no-email | 97 |')
A('')
A('Outlook URLs cannot be scanned or fixed from here in ANY source — his hands only,')
A('in the Contacts app / iCloud.com / Outlook on the web.')
A('')

# ---------- Section G ----------
A('---')
A('')
A('## G. NOT proposed — excluded on purpose')
A('')
A('- Any deletion based on shared phone/email across DIFFERENT names (contamination, not duplication).')
A('- Known false pairs, never merged: The Good Feet Store / The UPS Store; The Buffer Team /')
A('  The VMware Team; CleverWare In / CleverWare Stand Up Call In (kept as separate groups in §B/§C).')
A('- Any action on the protected three beyond listing them in §E.')
A('- Outlook\'s 336 no-email contacts: empty-shell status unverifiable from here — verify in Outlook first.')
A('- Mini iPad + "18-inch iPad": no data — nothing proposed for them.')
A('- Outlook URL removal: his hands only (§F).')
A('')
A('---')
A('')
A('## How to tap')
A('')
A('1. **Section A first** — the safe batch. Fresh sources: iPhone 8 + Mac 10 + Google 6 + Outlook 6 = **30 copies**.')
A('   iPad adds 445 copies — only after the iPad re-syncs and is re-audited.')
A('2. **Section B next** — review merges, group by group. Fresh sources: 105 groups / 123 removable; iPad: 418 groups / 588 removable (STALE).')
A('3. **Section D** — verify the 23 empty-shell groups on the device / in Outlook, then tap.')
A('4. **Section C** — only after the source-of-truth pick (Idea #10): one master book, or keep them separate.')
A('5. **Section F** — field repairs, one category at a time, on his tap.')
A('')
A('Machine-readable detail (every member, every ID, every field): `grouped-list-2026-11-27.json`.')
A('Builder: `build-grouped-list-2026-11-27.py`. Basis: `inventory-2026-11-22.md` + pulls in `pulls/`.')
A('')

with open(os.path.join(BASE, 'grouped-list-2026-11-27.md'), 'w') as f:
    f.write('\n'.join(lines))
print('wrote', os.path.join(BASE, 'grouped-list-2026-11-27.md'), len(lines), 'lines')
print('cross-source groups rendered:', len(d['cross_source']))

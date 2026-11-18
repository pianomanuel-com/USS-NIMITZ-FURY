# Dupes + email cleanup inventory — Nov 5, 2026, ~9:30 PM EST

Read-only inventory. NOTHING was deleted, archived, merged, or modified.
Prepared so Robert can approve a concrete list before anything is removed.

## 1. Gmail (pianomanuel@gmail.com)

Label counts (Nov 5, 9:24 PM EST):
- INBOX 583 msgs / 567 threads, 204 unread
- SENT 72 / 70 threads (hourly updates live here too)
- SPAM 24, all unread
- TRASH 7
- DRAFT 84 / 79 threads
- IMPORTANT 101, STARRED 90, UNREAD 219 total
- Distinct messages ≈ 770 (labels overlap)

True duplicates (same sender + subject + date): none found in the newest-50 inbox sample.
Near-duplicate patterns:
- Hourly Update emails: ~13 of the newest 50 inbox messages are Eve's hourly updates to himself (Nov 5, 7 AM–9 PM). Each is a distinct hourly report, not a dupe — but they are the single biggest bucket (~21/day).
- Same-subject clusters, distinct events, all confirmed his doing Nov 5: Janitor AI "A new identity has been linked" x3 + "password changed"; Google "Critical security alert" x2 + "Security alert" x2 + "2-Step Verification turned off"; Mozilla/Firefox x6 (sign-ins, passkey, password reset, email updated); Twitch x2; Grok (noreply@x.ai) newsletters.
- Drafts are the biggest cleanup bucket: newest 25 are almost all stale Eve hourly-briefing drafts from Oct 21–23, Oct 27, Oct 29–30, plus Nov 4 3:02 PM. Several same-hour duplicate drafts (Oct 23 10:30 AM twice under two subject wordings; Oct 23 8:32/8:35 AM twice).
- Spam (24): phishing cluster of 5, all Nov 5, same sender pattern `alert-180-9812@...` (Cloud Storage "URGENT suspension", "Your Account has been Blocked / photos deleted" x2, Norton "Account Suspended", "GmailSupportTeam WARNING: Failure Notice"), plus a spoofed MyChart "Medicare Kit" with a forged 1969/1970 date, plus TikTok "cash is in your phone contacts" marketing.
- The two unknown ER-document forwards (Kieser Footman / Desdemona Najjar; Williemae Reents / Mariana Estefania Cruz) appeared in the SPAM listing — Gmail routed them there. Attachments NOT opened.
- $260.95 PayPal invoice scam: NOT in Gmail (in:spam PayPal = 0; PayPal search shows only legitimate statements/receipts from service@paypal.com). It sits in Apple Mail Junk on his Mac — needs his delete tap in Apple Mail, not doable from here.
- Oldest observed: drafts back to Oct 21, 2026. Full-mailbox oldest not paged.

Proposed Gmail plan (needs his tap):
- Trash all 24 spam messages.
- Trash stale drafts: Oct 21–23 hourly briefing drafts (~70 of the 84). Keep Oct 30 "TTS site still broken" draft and the Nov 4 hourly draft pending his review.
- Archive (not delete) the Nov 5 security-alert cluster and older hourly updates; keep today + yesterday in the inbox.
- ER forwards: his call — leave in spam or move to inbox if he knows them. Do NOT open the PDFs without his say.

## 2. Contacts (device-data cached store, full pull)

- iPhone 17 Pro: 2,298 (synced Nov 5, 4:27 PM). iPad Pro 12.9": 1,242 (synced Nov 5, 9:09 PM). Full pull matched stored counts exactly.
- iPhone: 208 same-name groups contain mergeable dupes → 210 redundant records. iPad: 110 groups → 113 redundant records. **Total redundant: 323 records** (per-device merges).
- Same-name groups sharing NOTHING (split records, need review): 29 iPhone, 14 iPad (43 total).
- Data-quality patterns: doubled names ("Clark Clark", "Ransom Ransom") — 265 iPhone, 39 iPad; junk short-code "phones" (<7 digits, e.g. 34671, 40176) — 142 iPhone, 64 iPad; no phone on 847 iPhone / 662 iPad records; no email on 482 / 233.
- Cross-device overlap: 1,138 iPhone records match an iPad record (same name + shared phone/email) — normal sync, NOT dupes. Do not delete.
- Examples: Aaron Wharton (2 records, same 2 phones + abwharton@yahoo.com); Allan Clark (4 records: Allan Clark x2, Allan Clark Clark, Allan Clark MD, 3 shared phones); Ashley Manuel Connelly (2 iPhone + 3 iPad records, same phone + 2 emails); Andy Pulkowski (2 records, 2 phones + 3 emails); Andrew Rini (2 records, 3 phones incl. one concatenated junk number).
- PROTECTED flags: Aaron Wharton is a duplicate pair but is PROTECTED (restored by Robert's order) — do not merge without his explicit say. Dolores Manuel appears in the split-record groups — sensitive, handle separately.

Proposed contacts plan (needs his tap):
- Present the 323-record merge list; merge (keep the fuller record), do not delete outright.
- Review the 43 split-record groups separately before any merge.
- Fix doubled names + junk short-codes as a separate cleanup pass.
- Contacts stay PROTECTED until he approves the list.

## 3. Jira (export ~/workspace/your_files/jira-uss-export-2026-11-04.xlsx, 1,703 rows)

Only 2 exact duplicate summary groups (normalized):
- "Rovo" → USS-246 (To Do), USS-174 (DONE)
- "Review CI automation speed every hour and report blocks" → USS-1189, USS-1188 (both To Do)
- Extra rows beyond one per group: 2. Near-dupes (trailing number stripped): 0.
- Export status counts: To Do 1,454, DONE 207, In Progress 42. Assignee column blank throughout. (Live board is now 1,724 total; export is a day old.)

Proposed Jira plan (needs his tap):
- Close USS-1188 (or USS-1189) as a duplicate of the other — identical CI review story, both To Do.
- Review USS-246 vs USS-174 ("Rovo", one To Do, one DONE) — likely the same item re-created; close the To Do one if the DONE one covers it.
- Jira dupes are minimal — the bulk of "fix all dupes" is contacts + email, not Jira. Nothing filed or changed here.

## 4. Photo library — NOT scanned (per task)

Standing state from ~/workspace/goals/photo-library-dedupe-and-sync-fix/GOAL.md (goal_029cf4dfd7ab):
- Robert asked Eve to dedupe and delete photos and fix photo sync. iPhone/iPad Photos apps aren't directly reachable; Eve asked whether to work via iCloud Photos, with deletions staged for his tap. The sync fix itself lives in Settings > Photos on each device.
- No counts available from here. Needs his route pick (iCloud Photos) before any inventory.

## What needs Robert's tap (numbered)

1. Gmail spam: trash all 24.
2. Gmail drafts: trash stale Oct 21–23 hourly drafts (~70); keep Oct 30 + Nov 4 drafts.
3. Gmail inbox: archive Nov 5 security cluster + older hourly updates.
4. Contacts: approve the 323-record merge list (list to be presented); review 43 split groups; fix doubled names + junk short-codes.
5. Jira: close USS-1188 as duplicate; review USS-246 vs USS-174.
6. Photos: pick the route (iCloud Photos) before inventory.
7. PayPal $260.95 scam: delete in Apple Mail Junk on his Mac (not in Gmail).

Working files: /tmp/contacts-pull/iphone.json, ipad.json (full pulls); /tmp/jira-dups.txt (Jira dup list).

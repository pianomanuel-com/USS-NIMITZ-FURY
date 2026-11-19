# KAN-107 — Marketing Campaign Draft 1: Review Memo

**DRAFT ONLY. Nothing in this memo posts, sends, schedules, or pays for anything.**
Review date: November 18, 2026. Reviewer: the assistant (renamed Ani on Nov 18; source documents say Eve — quoted as written, nothing renamed in the records).

## Author flag — read first

**Draft 1 was NOT written by Eve.** The transcription records "Prepared by: UNKNOWN — not Eve; no record of Eve preparing this." No authorship evidence was found in this review either. Do not attribute Draft 1 to Eve (or to Ani). Confirming who prepared it is Robert's call, and it stays open until he says.

## What was reviewed

"USS-NIMITZ-FURY Marketing Campaign Draft 1 (2026-11-16)," photographed as a printout on Nov 17, 2026 (page 4 of the four photos Robert uploaded that morning). Source transcription: `~/memory/2026-11-17-handwritten-notes.md`, page 4 section. The printout states: "Status: DRAFT ONLY. Nothing has been posted, sent, scheduled, or paid for. No one has been contacted." Jira: KAN-107, linked to KAN-95. Prepared: Monday, Nov 16, 2026, about 10:30 PM ET.

The draft's own words:

- The big idea: "The mind is a starship. Its mission is to help people navigate life one memory, one relationship and one day at a time."
- One line to repeat everywhere: "One memory, one relationship, one day at a time."
- Short answer: "the ship itself is about 7 weeks old. The current Jira and Confluence home on fury is less than 3 weeks old."

## Claim-by-claim verification

Checked Nov 18, 2026, by read-only routes only (GitHub connector, Gmail, Google Drive). No Jira or Confluence check was possible from this session: no Atlassian API token was available, and there is no Jira/Confluence connector. Those two claims are marked unverified, not false.

| # | Claim as written in Draft 1 | Verdict | Evidence |
|---|---|---|---|
| 1 | Email "Weekly ship changelog — 28 Sep–5 Oct 2026", sent Oct 5, 9:29 AM, Gmail | **VERIFIED** | Gmail message id `1a10c4103448a73b`, from Robert Manuel, subject exactly "Weekly ship changelog — 28 Sep–5 Oct 2026", sent Mon Oct 5, 2026, 9:29:09 AM ET. Body window: 28 Sep–5 Oct 2026. Note: the body says "All activity was 30 Sep. No commits 1–5 Oct." |
| 2 | GitHub repo pianomanuel/star-ship ("Star ship imagination") created Thu Oct 1, 2026, 6:48 PM; API created_at 2026-10-01T22:48:32Z | **VERIFIED, exactly** | GitHub search returned one match: `pianomanuel/star-ship`, description "Star ship imagination", `created_at` 2026-10-01T22:48:32Z (= 6:48:32 PM EDT, Thursday Oct 1). The repo is public, not archived, default branch main. |
| 3 | Google Drive folder "USS-NIMITZ-FURY" (My Drive root) created Fri Oct 9, 2026, 12:25 PM | **VERIFIED** | Drive folder id `1kGBWNzXYSsYPADZCrhUkbV6ELagkhE9P`, name "USS-NIMITZ-FURY", created Fri Oct 9, 2026, 12:25:34 PM ET. Its parent folder was read back and is named "My Drive" — the root placement checks out. See Issue 3: two same-named folders also exist. |
| 4 | First "USS-NIMITZ-FURY hourly update" email, Fri Oct 9, 2026, 1:36 PM, Gmail | **VERIFIED, with a 2-minute precision note** | Gmail message id `1a121be546f9aad3`, subject "USS-NIMITZ-FURY hourly update — Fri Oct 9, 1:36 PM ET (first run)", body headed "1:36 PM ET · first run (no prior hourly mail)". The mailbox sent time is 1:38:03 PM ET — the 1:36 PM figure is the run time stated in the subject/body, not the send timestamp. The next hourly mail (2:27 PM ET) references the 1:36 PM email as its predecessor, confirming first-run order. |
| 5 | Earliest Confluence page on fury, Wed Oct 28, 2026, 7:37 PM; CQL "created ASC" (pages 262239, 262241) | **UNVERIFIED** | No independent source found. The only local mentions of pages 262239/262241 and the Oct 28, 7:37 PM time are the transcription itself and a memory-bank reflection derived from it. No Atlassian token was available to re-run the CQL query. The weekday checks out (Oct 28, 2026 was a Wednesday), but that does not verify the claim. Needs a live check on uss-nimitz-fury.atlassian.net (browser session or token). |
| 6 | Earliest Jira issue on fury, Fri Oct 30, 2026, 11:48 AM; JQL "created ASC" | **UNVERIFIED** | Same position as claim 5: the transcription is the only source. No Jira access was available to re-run the JQL query. The weekday checks out (Oct 30, 2026 was a Friday). Needs a live check. Note also: the STAR project import now underway (pianomanuel USS issues importing into fury) will change what "earliest issue on fury" means — re-check after the import settles, and state whether imported issues count. |

### The two "short answer" age claims

- "About 7 weeks old": Oct 1 → Nov 16 is 46 days (6 weeks, 4 days); Sep 28 → Nov 16 is 49 days (exactly 7 weeks); Sep 30 (the actual activity date in the changelog) → Nov 16 is 47 days. "About 7 weeks" is a fair rounding from any of these starts, but the draft never says which start event it counts from. See Issue 1.
- "Less than 3 weeks old": Oct 28 → Nov 16 is 19 days and Oct 30 → Nov 16 is 17 days — both under 3 weeks **if** claims 5 and 6 hold. Since those dates are unverified, this conclusion is unverified too.

### Other factual points in the draft

- "Prepared: Monday Nov 16, 2026" — Nov 16, 2026 was a Monday. Consistent; the 10:30 PM time itself cannot be verified from any record.
- "KAN-107, linked to KAN-95" — not re-verified in this review (no Jira access). A prior record lists KAN-107 as live on the fury site; treat the link to KAN-95 as unconfirmed until a live check.
- The big idea and repeat line match Robert's own mission language as recorded in the project documents (the animatronic identity doc and the anime-host design carry the same "one memory, one relationship, one day at a time" mission). No new wording is introduced by the draft on this point.

## Issues found

1. **Author unknown.** Draft 1's preparer is unknown and is not Eve. Until Robert confirms who wrote it, no part of it can be treated as his words — and his standing rule is that every public sentence comes from him. This alone holds the draft.
2. **Two of six evidence claims unverified.** Claims 5 and 6 (earliest Confluence page, earliest Jira issue) rest only on the draft's own transcription. The "less than 3 weeks" conclusion inherits that gap.
3. **The age claim has no stated start date.** The draft's evidence spans Sep 28 (changelog window), Sep 30 (actual activity), and Oct 1 (repo creation). A reader cannot tell which one "7 weeks old" counts from. If the draft is ever used, it must name its start event.
4. **Same-named Drive folders.** Three folders named "USS-NIMITZ-FURY" exist in Drive. Only the Oct 9 one sits at My Drive root; two more (both created Oct 29, 2026) are nested elsewhere. Anyone re-checking claim 3 by name alone could land on the wrong folder. Cite the folder ID, not just the name.
5. **No tested results.** The KAN-107 ticket summary reads "Marketing campaign draft: internal + external with tested results." Draft 1 contains no channels, no audience, no budget, no test, and no results. It is an evidence-and-message note, not a campaign with tested results. Either the ticket wording overstates the draft, or the draft is incomplete against its ticket.
6. **KAN-13 is still open.** The name/trademark/copyright conflict check (USS Surrender, Star Trek IP) has not been done. Marketing copy built on "USS," "starship," and ship language should not go anywhere public before that check. The draft itself uses "USS-NIMITZ-FURY" throughout.
7. **Scope wording could mislead.** "The current Jira and Confluence home on fury is less than 3 weeks old" is scoped to the fury site, but the USS project itself is older (it lived on the pianomanuel site). A reader could misread the line as "the project is 3 weeks old." If used, the fury-site scope must stay attached to the sentence.
8. **The email row was partially shadowed in the photo.** The transcription flags this. It no longer matters for claim 1 (Gmail verification is exact), but it is a reminder that the transcription is a reading of a photograph, not the draft's original file. The original file, if one exists, was not located in this review.

## Recommendation: HOLD

**Hold Draft 1. Do not use, post, send, or quote it publicly.**

Reasons, in order:

1. The author is unknown and is not Eve. Nothing in it is confirmed as Robert's words.
2. Two evidence claims (and the "less than 3 weeks" conclusion) are unverified from any route available here.
3. KAN-13 (name/trademark/copyright check) is open, and the draft leans on ship/Star Trek-adjacent language.
4. It contains no tested results, despite the ticket summary.
5. Robert's standing orders hold regardless: nothing public without his tap, and the Nov 5 slow-drip/teaser hold (no sharing until a final build exists and he re-approves) still stands.

**What would move it to ready:** (a) Robert confirms the author and reviews the wording himself; (b) claims 5 and 6 are re-verified live on the fury site after the STAR import settles; (c) KAN-13 is completed; (d) the draft either gains real tested results or the ticket wording is corrected to match what the draft is. Until then, Draft 1 stays a private draft on file.

## Method and limits

- Read-only checks only. Nothing was created, edited, sent, or published in any live system during this review.
- GitHub: connector search, `user:pianomanuel star-ship` — one exact match.
- Gmail: subject searches for the changelog and hourly-update mail; dates and IDs read from message headers/snippets. Full bodies were not needed beyond the snippets returned.
- Drive: folder search by exact name + MIME type; parent folder read back to confirm root placement.
- Jira/Confluence: not checkable from this session (no token, no connector). The live re-check is a browser-session task or needs a one-time token via secure entry, revoked after use.
- Local search: the workspace and memory notes were searched for the page IDs 262239/262241 and the Oct 28/Oct 30 times; only the transcription and a derived reflection mention them.

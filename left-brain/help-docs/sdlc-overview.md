# How our development process works

## What it is

A plain-language map of how ManuelOps gets built: who does what, the daily/weekly rhythm, and the rules that need Robert's say-so before anyone acts.

## The chain

1. **Robert** — Owner, Lead SQA Overseer. Final say on spending, legal, hiring, publishing, and signatures. No sprint starts without him.
2. **Eve** — CEO. Runs the day-to-day within normal development parameters; Robert's single point of contact for the dev lifecycle.
3. **Marcus Hale** — Engineering Manager. Owns the engineering squads and the build.
4. **Carol Benson** — Product Manager. Owns what gets built and in what order.
5. **Two squads (A/B)** — the working teams under their tech leads.
6. **Ruth Calloway and Eddie Marsh** — QA, running the **V&V lane** (Verify and Validate): every deliverable is verified (built right) and validated (built the right thing). Robert picked this lane on 2026-09-18.
7. **Hank Delaney** — DevOps. Builds, infrastructure, and the unattended jobs.

## The daily/weekly rhythm (heartbeat jobs)

| When | What |
|---|---|
| Daily ~6:14 AM ET | Trunk build — minor build + version bump + queue work + push ([details](daily-trunk-build.md)) |
| Daily 8:00 AM ET | Release book built and emailed ([details](release-book.md)) |
| Mon / Wed / Fri 10:00 AM ET | Standup briefing — Jira/GitHub/local-state read, delivered to Robert |
| Mon / Wed / Fri 8:00 PM ET | ManuelOps build check — site and drive mirror check |
| Friday 4:00 PM ET | Bug-kill triage ([details](weekly-bug-kill.md)) |

## The rules that need Robert

- **No sprint starts** in Jira without Robert's call.
- **No Jira writes** without his direction (the team works read-only unless he says otherwise).
- **No spending, no publishing, no sharing anything publicly.**
- **Check-only logins**: verify existing sessions, never submit login forms; one failure stops that card — no retries.
- **Security posture**: close vulnerabilities, guard against intruders, accept only normalized and packaged inputs in secure containers. Real verification, never simulated security presented as real.

## Honest limits

- The "team" roles above are working roles run by agents against the real Jira backlog — they are not real employees. Hiring real people is Robert's decision and hasn't happened.
- Nothing here overrides the owner. Robert's word is final on everything, including these docs.

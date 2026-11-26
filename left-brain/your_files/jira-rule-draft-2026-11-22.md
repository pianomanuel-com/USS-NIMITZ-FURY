# Jira Automation Rule — DRAFT (prep only, NOT created in Jira) — 2026-11-22

**Status:** DRAFT spec. Creating the rule needs the Captain's tap and the live browser session (Atlassian Automation UI in the USS project). Do NOT create it from this file alone.

## Rule name

USS — Standup Triage: new Stories get a team, a triage label, and a standup pointer

## Project / scope

- **Project:** USS (pianomanuel Jira, Star Ship Crew board).
- **Scope:** Stories only. All other issue types untouched.
- **Owner:** Robert (Captain). Rule actor: the project automation user — never Eve (Eve is not assignable in this org).

## Trigger

- **Issue created** in project USS.

## Conditions (ALL must be true)

1. Issue type = Story.
2. Team field is empty.
3. Assignee is empty (Unassigned).

## Actions (in order)

1. **Set Team = Star Ship Crew.**
2. **Add label `needs-triage`.**
3. **Add comment** (exact text):
   > Triaged by the standup rule. Team set to Star Ship Crew, labeled needs-triage. Confluence page first, then Jira, then build — per the standing workflow. Reviewed at the 10 AM standup.
4. **Link** the issue to the standup ticket USS-1771 (relates to).

## What this rule must NEVER do

- Never auto-merge, auto-deploy, or push anything to Dev or Prod.
- Never delete, archive, or move any issue.
- Never assign anything to Eve — she is Invited only in the robert-manuel org and is not assignable in USS-NIMITZ-FURY (blocker USS-1741 / USS-1764).
- Never change an issue that already has a team, an assignee, or a label.
- Never touch issues in any project other than USS.

## Why this rule

- Tonight's orders created USS-1771–1775 plus per-character tickets by hand. Every one needed Team = Star Ship Crew and Unassigned set manually. The rule makes that automatic for the next ones, and the `needs-triage` label gives the 10 AM standup a clean queue.
- It enforces the standing workflow (user stories + Confluence first, then Jira ticket, then new build) by pointing at it on every new Story.

## Creation steps (for the browser task, his tap)

1. Open the USS project → Project settings → Automation → Create rule.
2. Trigger: Issue created. Conditions: issue type = Story; Team is empty; Assignee is empty.
3. Actions: Edit issue (Team = Star Ship Crew), Add label (needs-triage), Comment (text above), Link issue (relates to USS-1771).
4. Name it exactly as above. Turn it ON only after Robert reviews it in the rule list.
5. Verify: create one test Story, confirm Team/label/comment/link land, then delete the test Story only on his tap.

## Related

- USS-1771 (Music Room Day 1 / standup anchor), USS-1773 (Eve persona), USS-1774 (Combined Eve), USS-1775 (Animates).
- Standing orders: "Always add to new jira ticket" (Nov 4); "Always create a new confluence" (Nov 17); "Only a 10 AM standup; delete the rest" (Nov 22 — 31 jobs paused, not deleted).

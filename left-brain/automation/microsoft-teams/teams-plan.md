# Teams plan — Microsoft trunk ops hub

**Status:** STAGED. Team and channels do not exist yet. Creation script
(`create_teams.py`) is staged and runs only after Robert completes his
personal Microsoft sign-in (the same blocker as the OneDrive db-sync
automation). Nothing here publishes anything to anyone.

## Context

Robert's directive: **"the entire trunk is Microsoft."** OneDrive +
Microsoft Graph is the backbone of his dev lifecycle. This Teams setup is the
trunk's ops hub: a private place where his automation (db-sync run results,
mirror health), his product Amble (provisional alias "Pianoamble", a private
walkable life-timeline app), and his SQA work all report in — visible on his
Mac, iPhone, iPad, and in the browser, with nothing outward-facing.

## Proposed team

| Team | Visibility | Members |
|------|------------|---------|
| **ManuelOps** | Private | Robert (pianomanuel@gmail.com — his personal Microsoft account) + Eve (his AI operator, posting read-only status) |

One team, kept small and purposeful. Private: no guests, no public channels,
no external sharing. Robert's devices join as clients of his own account, not
as separate people.

## Proposed channels

### `trunk-status`
- **Purpose:** Health of the Microsoft trunk itself — the backbone Robert asked for.
- **What gets posted:** nightly db-sync run results (how many encrypted `.enc`
  mirrors uploaded, integrity-check passes/fails, anything skipped), mirror
  health pings, Graph auth/session status, blocker notes (e.g. "waiting on
  sign-in").
- **Who it's for:** Robert + Eve. Eve posts read-only status summaries; Robert
  reads and decides.

### `pianoamble-memories`
- **Purpose:** The capture flow for Amble (provisional alias "Pianoamble"),
  Robert's private walkable life-timeline app.
- **What gets posted:** memories/notes captured from his devices flowing in,
  daily capture counts, capture failures, and — when built — the release
  status of the private app and its public static version.
- **Who it's for:** Robert + Eve. Robert is the only person who may approve
  anything about Amble leaving his private space.

### `sqa`
- **Purpose:** The SQA trail. Robert is the Lead SQA Overseer across his dev
  lifecycle; this channel is the working record.
- **What gets posted:** V&V sign-offs, validation results, test evidence,
  release checklists (e.g. Monopoly beta, VM environments, Amble), defect
  findings and their dispositions.
- **Who it's for:** Robert + Eve. Nothing here is a sign-off until Robert says
  it is.

### `general`
- **Purpose:** Everything else — weekly summaries, plan changes, notes that
  don't belong to a channel above.
- **What gets posted:** standing-rule reminders, schedule changes (e.g. cron
  edits), general ops notes.
- **Who it's for:** Robert + Eve.

## Governance (standing)

1. **Robert approves everything outward.** Nothing created from these channels
   — no post, no file, no invite — leaves Robert's private space without his
   explicit approval. Nothing is published.
2. **Eve posts read-only status, never acts on his behalf to others.** Eve's
   posts are machine status: run results, counts, health. Eve never messages,
   invites, mentions, or speaks for Robert to any person, inside or outside
   the team.
3. **Private data stays private.** Captured memories, contacts, database
   contents, and credentials are never posted in Teams in the clear. Status
   lines carry counts and outcomes, not contents.
4. **Small and purposeful.** New channels are added only when a channel above
   has a real, recurring job that no longer fits. The default is four.
5. **No credentials.** Access tokens live in the Secure Vault / env only,
   exactly like the db-sync automation. They never appear in posts, files, or
   chat.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

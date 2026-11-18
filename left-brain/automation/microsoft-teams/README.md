# Microsoft Teams — ManuelOps ops hub (STAGED)

**Status:** STAGED, not created. The team and channels do not exist yet.
Nothing here has touched any live Microsoft service. **Known blocker:**
Robert's personal (non-Omnicell) Microsoft sign-in has no saved login yet —
the same blocker holding the OneDrive db-sync automation. Everything below
stages and activates on his sign-in.

## What this is

Robert's directive: **"the entire trunk is Microsoft."** OneDrive + Microsoft
Graph is the backbone of his dev lifecycle. This directory stages the Teams
piece of that trunk: one private team, **ManuelOps**, with four channels that
give his automation, his product, and his SQA work a single place to report —
visible on his Mac, iPhone, iPad, and in the browser.

| File | What it is |
|------|-----------|
| `teams-plan.md` | The proposed team + channels: purpose, what gets posted, who it's for, and the governance rules (Robert approves everything outward; the operator posts read-only status, never on his behalf to anyone). |
| `create_teams.py` | **Staged** creation script. `--dry-run` prints exactly what it would create (no token, no network). The real run needs `--confirm` **and** a Graph token; it refuses without one and names the blocker. |

The four channels: `#trunk-status` (db-sync run results, mirror health),
`#pianoamble-memories` (Amble / "Pianoamble" captured-memories flow),
`#sqa` (SQA trails, V&V sign-offs), `#general` (everything else). Full
details in `teams-plan.md`.

## One-time setup (after his sign-in)

1. **Azure app registration** (under his personal Microsoft account, NOT
   Omnicell): register an app ("ManuelOps Teams"), add **delegated** API
   permissions `Team.Create`, `Channel.Create`, and `Team.ReadBasic.All`
   (the last lets the script poll the async team creation and check for an
   existing team), and include `offline_access` so a refresh token is issued.
2. **Robert completes the personal Microsoft secure sign-in** (the same card
   that unblocks the OneDrive automation). Capture the refresh token from the
   auth-code exchange.
3. **Store the secret in the Secure Vault** (never in a file, never in chat).
   Runs inject it as `MS_GRAPH_REFRESH_TOKEN` (+ `MS_GRAPH_CLIENT_ID`);
   the script exchanges it for a short-lived access token each run. Manual
   runs may instead set `MS_GRAPH_TOKEN` directly.
4. **`--dry-run` first** (no token needed, nothing touches the network):
   ```bash
   cd ~/workspace/automation/microsoft-teams
   python3 create_teams.py --dry-run
   ```
   Review the printed plan against `teams-plan.md`.
5. **Real run** (token present):
   ```bash
   python3 create_teams.py --confirm
   ```
   The script checks for an existing "ManuelOps" team first (idempotent),
   creates the team from the `standard` template via `POST /teams`, polls the
   async operation until it succeeds, then creates the four channels via
   `POST /teams/{team-id}/channels`.

## Verify in the Teams clients

Open Microsoft Teams on any of his clients — **Mac**, **iPhone**, **iPad**,
or the browser at teams.microsoft.com — signed in as his personal account:
the private team **ManuelOps** should appear in the team list with
`#trunk-status`, `#pianoamble-memories`, `#sqa`, and `#general` inside.
Note: his Mac is not reachable from here, so this verification is his step.

## Exact next step for Robert

Complete the **personal Microsoft secure sign-in** (non-Omnicell account) —
the same sign-in that unblocks the OneDrive encrypted db-sync mirrors.
Once the refresh token is in the Secure Vault, run the two commands above
(`--dry-run`, then `--confirm`), and the ManuelOps team goes live. Until
then, the script stays staged: it will refuse to run and tell you exactly
what is blocking it.

## Security notes

- Read-only with respect to live services until creation is deliberately
  invoked: `--dry-run` makes zero network calls.
- No credentials, tokens, or secrets in any file — env / Secure Vault only.
- Team is private; no guests, no external sharing, no publishing.
- Governance (full text in `teams-plan.md`): Robert approves everything
  outward; Eve posts read-only status, never on his behalf to other people;
  private data is never posted in the clear (counts and outcomes, not
  contents).

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

# KAN-109 — Bridge app new build + private-deck login gate

- Jira: https://uss-nimitz-fury.atlassian.net/browse/KAN-109
- Confluence: https://uss-nimitz-fury.atlassian.net/wiki/spaces/USSDOCS/pages/7340077
- Related: KAN-105, KAN-61, KAN-59, KAN-48, KAN-41

## Plan
1. Build the new Bridge version on the Captain's Mac in its own folder and port,
   next to the last working version. Nothing is overwritten or deleted.
2. Every Bridge route sits behind the existing sign-in gate.
   The private deck has no public route and no content in this repo.
3. Exposure: Tailscale-only by default.
4. Run `bridge/verify_bridge.sh <base-url>` and post the results on KAN-109.

## Rules
- No secrets in this repo. The sign-in credential stays in the Mac's local store.
- Private-deck content and filenames never go in this repo, Pages, or Confluence.

## Status (Nov 16, 2026, 10:50 PM ET)
Waiting on the MacBook Pro to come online for build, start and verify.

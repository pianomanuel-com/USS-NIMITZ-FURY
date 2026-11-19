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

## Verification update — Nov 17, 2026
- Shell syntax checks for both Bridge scripts (`bash -n`): PASS.
- Offline mocked route checks (root 302, Bridge 401, private path 404): PASS.
- Simulated curl/TLS failure: the verifier returns non-zero, records code 000, and prints a FAIL line for each check.
- The offline test used to grep for `^FAIL root (000,`. The verifier prints the full check name (`health: bridge root up or redirects to login`), so the grep missed and `set -e` failed the test after a correct fail-closed run. The assertion now requires that FAIL line with code 000 for every check, plus `passed=0 failed=3`.
- TLS certificate verification remains enabled; the insecure `curl -k` option was removed.
- Added `bridge/verify_bridge_test.sh` and a read-only GitHub Actions workflow. The workflow has no deploy step and requests only contents-read permission.
- An earlier hosted run also failed because the test invoked the verifier directly while the Git file mode was not executable. The test invokes the verifier through Bash.
- These are syntax/mock tests only. A real Bridge build/start, Tailscale-only reachability, complete route inventory, and live host verification remain pending.
- No private-deck content, credentials, or protected filenames were added.

## Status
Waiting for the local build environment to be available for the real build, start, and host verification. Do not merge until hosted CI, those checks, and the required independent review pass.

#!/usr/bin/env bash
# tests/vm-tst-integr.sh — rev 1.04 — test portion: Jira/GitHub integration checks
# Vendored from rev-1.03 (library path updated to ../lib/common.sh).
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
# READ-ONLY: public GitHub API + unauthenticated Jira Cloud probe. Never writes.
set -u
export VM_ROLE="integr"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

log "starting Jira/GitHub integration portion (rev $MANUELOPS_REV)"

for c in curl jq; do require_cmd "$c" || true; done

# 1. GitHub repo visibility (read-only API, no token).
# NOTE: an unauthenticated probe returns 404 for a PRIVATE repo, so a 404
# here means "private or missing" — it cannot distinguish the two.
REPO="${GITHUB_REPO:-pianomanuel/ManuelOps}"
raw_code=$(curl -s -o /tmp/repo.json -w "%{http_code}" --max-time 20 "https://api.github.com/repos/$REPO" 2>/dev/null || true)
REPO_CODE=$(printf '%s' "$raw_code" | grep -o '[0-9]\{3\}$' || echo "000")
REPO_JSON=$(cat /tmp/repo.json 2>/dev/null || echo "")
rm -f /tmp/repo.json
if echo "$REPO_JSON" | jq -e --arg r "$REPO" '.full_name == $r' >/dev/null 2>&1; then
  record PASS "github-repo-visible"
elif [ "$REPO_CODE" = "404" ]; then
  record FAIL "github-repo-visible" "HTTP 404 (repo is private or missing; unauthenticated probe)"
elif [ "$REPO_CODE" = "000" ]; then
  record FAIL "github-repo-visible" "network unreachable"
else
  record FAIL "github-repo-visible" "HTTP $REPO_CODE"
fi
OPEN_ISSUES=$(echo "$REPO_JSON" | jq -r '.open_issues_count // "unknown"')
record PASS "github-open-issues" "open_issues_count=$OPEN_ISSUES (baseline was 36 on 2026-09-16)"

# 2. SQA issues #13 and #16-#23 exist and are open (read-only; hidden when the repo is private)
OPEN_N=0
for n in 13 16 17 18 19 20 21 22 23; do
  state=$(curl -s --max-time 15 "https://api.github.com/repos/$REPO/issues/$n" 2>/dev/null | jq -r '.state // "missing"')
  [ "$state" = "open" ] && OPEN_N=$((OPEN_N + 1))
done
[ "$OPEN_N" = "9" ] \
  && record PASS "sqa-issues-open" "#13 #16-#23 all open" \
  || record FAIL "sqa-issues-open" "$OPEN_N/9 open (unauthenticated probe; private repo hides issues)"

# 3. Jira PMC project reachable (Cloud; unauthenticated probe only)
JIRA_BASE="${JIRA_BASE:-https://pianomanuel.atlassian.net}"
code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 15 "$JIRA_BASE/rest/api/3/project/PMC" 2>/dev/null || echo "000")
[ "$code" != "000" ] && record PASS "jira-pmc-reachable" "HTTP $code" || record FAIL "jira-pmc-reachable"

summary

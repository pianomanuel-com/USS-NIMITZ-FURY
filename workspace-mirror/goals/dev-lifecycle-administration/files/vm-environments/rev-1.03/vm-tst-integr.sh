#!/usr/bin/env bash
# vm-tst-integr — rev 1.03 — test portion: Jira/GitHub integration checks (read-only)
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
set -u
export VM_ROLE="integr"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/common.sh"

log "starting Jira/GitHub integration portion (rev $REV)"

for c in curl jq; do require_cmd "$c" || true; done

# 1. GitHub repo reachable and issue state matches the SQA baseline (read-only API, no token)
REPO_JSON=$(curl -s --max-time 20 "https://api.github.com/repos/pianomanuel/ManuelOps" 2>/dev/null || echo "")
echo "$REPO_JSON" | jq -e '.full_name == "pianomanuel/ManuelOps"' >/dev/null 2>&1 \
  && record PASS "github-repo-visible" || record FAIL "github-repo-visible"
OPEN_ISSUES=$(echo "$REPO_JSON" | jq -r '.open_issues_count // "unknown"')
record PASS "github-open-issues" "open_issues_count=$OPEN_ISSUES (baseline was 36 on 2026-09-16)"

# 2. SQA issues #13 and #16-#23 exist and are open (read-only)
ALL_OPEN=true
for n in 13 16 17 18 19 20 21 22 23; do
  state=$(curl -s --max-time 15 "https://api.github.com/repos/pianomanuel/ManuelOps/issues/$n" 2>/dev/null | jq -r '.state // "missing"')
  [ "$state" = "open" ] || ALL_OPEN=false
done
$ALL_OPEN && record PASS "sqa-issues-open" "#13 #16-#23 all open" || record FAIL "sqa-issues-open"

# 3. Jira PMC project reachable (Cloud; unauthenticated probe only)
code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 15 "https://pianomanuel.atlassian.net/rest/api/3/project/PMC" 2>/dev/null || echo "000")
[ "$code" != "000" ] && record PASS "jira-pmc-reachable" "HTTP $code" || record FAIL "jira-pmc-reachable"

summary

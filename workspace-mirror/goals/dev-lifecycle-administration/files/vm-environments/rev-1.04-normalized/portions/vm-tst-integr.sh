#!/usr/bin/env bash
# vm-tst-integr — rev 1.04 — test portion: Jira/GitHub integration checks (read-only)
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
#
# Configuration (env overrides):
#   GITHUB_REPO        default pianomanuel/ManuelOps
#   GITHUB_API         default https://api.github.com
#   JIRA_BASE_URL      default https://pianomanuel.atlassian.net
#   SQA_ISSUES         space-separated issue numbers (default "13 16 17 18 19 20 21 22 23")
#   GITHUB_BASELINE    baseline open-issue count for the report line (default 36)
#   CURL_TIMEOUT       per-probe timeout seconds (default 15)
#
# Usage: vm-tst-integr.sh [--dry-run]     (dry-run lists the checks, runs nothing)
set -u
export VM_ROLE="integr"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$SCRIPT_DIR/../lib/common.sh" ]; then
  # shellcheck disable=SC1091
  . "$SCRIPT_DIR/../lib/common.sh"
elif [ -f "$SCRIPT_DIR/common.sh" ]; then
  # shellcheck disable=SC1091
  . "$SCRIPT_DIR/common.sh"   # on-VM layout: provision.sh syncs common.sh beside this script
else
  echo "[vm-tst-integr] FATAL: lib/common.sh not found" >&2; exit 1
fi

GITHUB_REPO="${GITHUB_REPO:-pianomanuel/ManuelOps}"
GITHUB_API="${GITHUB_API:-https://api.github.com}"
JIRA_BASE_URL="${JIRA_BASE_URL:-https://pianomanuel.atlassian.net}"
SQA_ISSUES="${SQA_ISSUES:-13 16 17 18 19 20 21 22 23}"
GITHUB_BASELINE="${GITHUB_BASELINE:-36}"

CHECKS=( "cmd:curl" "cmd:jq"
         "github-repo-visible" "github-open-issues"
         "sqa-issues-open" "jira-pmc-reachable" )

if [ "${1:-}" = "--dry-run" ]; then
  log "dry-run: would run ${#CHECKS[@]} checks (read-only probes):"
  printf '  - %s\n' "${CHECKS[@]}"
  log "dry-run: repo=$GITHUB_REPO jira=$JIRA_BASE_URL issues=[$SQA_ISSUES]"
  exit 0
fi

log "starting Jira/GitHub integration portion (rev $REV)"

ensure_cmd curl || true
ensure_cmd jq   || true

# 1. GitHub repo reachable and full_name matches (read-only API, no token)
REPO_JSON="$(curl -s --max-time "$CURL_TIMEOUT" "$GITHUB_API/repos/$GITHUB_REPO" 2>/dev/null || true)"
if echo "$REPO_JSON" | jq -e --arg r "$GITHUB_REPO" '.full_name == $r' >/dev/null 2>&1; then
  record PASS "github-repo-visible"
else
  record FAIL "github-repo-visible"
fi
# 1.04 fix: the old script recorded PASS even when the API call failed
# (open_issues_count="unknown"). Unknown is now a FAIL.
OPEN_ISSUES="$(echo "$REPO_JSON" | jq -r '.open_issues_count // "unknown"' 2>/dev/null)"
if [ "$OPEN_ISSUES" = "unknown" ] || [ -z "$OPEN_ISSUES" ]; then
  record FAIL "github-open-issues" "could not read open_issues_count"
else
  record PASS "github-open-issues" "open_issues_count=$OPEN_ISSUES (baseline was $GITHUB_BASELINE on 2026-09-16)"
fi

# 2. SQA issues exist and are open (read-only)
ALL_OPEN=true
for n in $SQA_ISSUES; do
  state="$(curl -s --max-time "$CURL_TIMEOUT" "$GITHUB_API/repos/$GITHUB_REPO/issues/$n" 2>/dev/null \
    | jq -r '.state // "missing"' 2>/dev/null)"
  [ "$state" = "open" ] || ALL_OPEN=false
done
if [ "$ALL_OPEN" = true ]; then
  record PASS "sqa-issues-open" "#$SQA_ISSUES all open"
else
  record FAIL "sqa-issues-open"
fi

# 3. Jira PMC project reachable (Cloud; unauthenticated probe only)
code="$(http_code "$JIRA_BASE_URL/rest/api/3/project/PMC")"
if [ "$code" != "000" ]; then
  record PASS "jira-pmc-reachable" "HTTP $code"
else
  record FAIL "jira-pmc-reachable"
fi

summary

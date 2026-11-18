#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

cat > "$TMP_DIR/curl" <<'MOCK_CURL'
#!/usr/bin/env bash
for arg in "$@"; do
  if [[ "$arg" == "-k" || "$arg" == "--insecure" ]]; then
    echo "insecure TLS flag detected" >&2
    exit 99
  fi
done

url="${@: -1}"
case "$url" in
  https://bridge-test.invalid/) printf '302' ;;
  https://bridge-test.invalid/bridge/) printf '401' ;;
  https://bridge-test.invalid/deck/) printf '404' ;;
  https://tls-fail.invalid/*) exit 60 ;;
  *) printf '500' ;;
esac
MOCK_CURL
chmod +x "$TMP_DIR/curl"

PATH="$TMP_DIR:$PATH" bash "$SCRIPT_DIR/verify_bridge.sh" https://bridge-test.invalid

log="$TMP_DIR/tls-fail.log"
if PATH="$TMP_DIR:$PATH" bash "$SCRIPT_DIR/verify_bridge.sh" https://tls-fail.invalid >"$log" 2>&1; then
  echo "ERROR: TLS/curl failure must return non-zero" >&2
  exit 1
fi

# Names are the full check labels from verify_bridge.sh. A curl/TLS error
# must surface as HTTP code 000 on every check, not as a short "root" label.
require_line() {
  local pattern="$1" description="$2"
  if ! grep -q -e "$pattern" "$log"; then
    echo "ERROR: ${description}" >&2
    echo "----- verifier output -----" >&2
    cat "$log" >&2
    exit 1
  fi
}

require_line '^FAIL health: bridge root up or redirects to login (000,' \
  "root check must fail closed with code 000"
require_line '^FAIL gate: bridge page needs sign-in (000,' \
  "bridge page check must fail closed with code 000"
require_line '^FAIL gate: private deck needs sign-in (000,' \
  "private deck check must fail closed with code 000"
require_line '^passed=0 failed=3$' \
  "TLS/curl failure must fail every check"
echo "PASS: TLS/curl failure is fail-closed"

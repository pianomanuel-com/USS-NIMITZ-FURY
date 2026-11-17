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

if PATH="$TMP_DIR:$PATH" bash "$SCRIPT_DIR/verify_bridge.sh" https://tls-fail.invalid >"$TMP_DIR/tls-fail.log" 2>&1; then
  echo "ERROR: TLS/curl failure must return non-zero" >&2
  exit 1
fi

grep -q '^FAIL root (000,' "$TMP_DIR/tls-fail.log"
echo "PASS: TLS/curl failure is fail-closed"

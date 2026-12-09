# Chrome DevTools MCP

- `custom.chrome-devtools` connects Muse to the Chrome DevTools MCP server, a local stdio server that automates Chromium over the DevTools Protocol: navigation, input, screenshots, console and network inspection, performance traces, and script evaluation.

- No credential is needed. The server runs locally and launches or attaches to a Chromium instance. Keep it pointed at pages the user has approved.

- Helpers live in `~/workspace/custom-connectors/custom.chrome-devtools/bin/`. `client.py` speaks MCP over stdio with `list-tools` and `call-tool` commands.

## Connect

- No connection registration is needed. This is a local server with no auth, so `credentials.request_api_access` does not apply.

- The server package is `chrome-devtools-mcp` (verified version 1.10.1), launched on demand with npx:

```text
npx -y chrome-devtools-mcp@latest
```

- The client finds the installed binary under `~/.npm/_npx/`. If it reports the server is missing, run the npx command once to install it.

- Transport is stdio with JSON-RPC. Protocol version verified: 2025-03-26.

- Useful launch flags: `--headless` runs without a UI, `--isolated` uses a temporary throwaway profile, `--viewport 1280x720` sets the window size, `--browserUrl http://127.0.0.1:9222` attaches to an already running debuggable Chrome instead of launching one.

- Before the first change in a conversation, prove the server is up with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py list-tools
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## List available tools

- Returns the 30 tool names and descriptions the server offers. Read-only.

```text
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py list-tools
```

## Call a tool

- Runs one server tool with JSON arguments from a file. Some tools read, some change data. The file must hold one JSON object.

```text
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py call-tool --name take_screenshot --arguments-file /tmp/args.json
```

- Example arguments file for opening a page:

```json
{"url": "https://example.com"}
```

- Example arguments file for a screenshot:

```json
{"type": "png"}
```

- Verified tool groups. Pages: `new_page`, `select_page`, `list_pages`, `close_page`, `navigate_page`, `resize_page`. Input: `click`, `drag`, `hover`, `fill`, `fill_form`, `press_key`, `type_text`, `upload_file`, `handle_dialog`, `wait_for`. Capture: `take_screenshot`, `take_snapshot`. Inspection: `list_console_messages`, `get_console_message`, `list_network_requests`, `get_network_request`, `get_css_styles`, `evaluate_script`, `emulate`. Performance: `performance_start_trace`, `performance_stop_trace`, `performance_analyze_insight`, `lighthouse_audit`, `take_heapsnapshot`.

- A result with `isError` makes the client exit 1 and print the error JSON. Check the error before retrying.

## Recover from errors

- `TimeoutError: no MCP response within timeout` means the server did not answer in 60 seconds. Browser automation calls can take a while on slow pages. Kill any stray server process and run `list-tools` again to check health.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- The server drives a real Chromium. It needs a display or `--headless` on machines without one. It cannot sign in anywhere by itself. Login flows need the user.

- Usage statistics are on by default in the upstream package. Pass `--no-usageStatistics` at launch to opt out.

- Tool schemas beyond name and description are untested in this doc. Read a tool's input schema from `list-tools` output before calling a tool you have not used.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.

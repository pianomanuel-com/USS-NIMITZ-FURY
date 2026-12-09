# Desktop Commander MCP

- `custom.desktop-commander` connects Muse to the Desktop Commander MCP server, a local stdio server for file operations, code search, and terminal process management on the machine where it runs.

- No credential is needed. The server runs locally and performs actions with the invoking user's permissions. Keep it pointed at directories the user has approved.

- Helpers live in `~/workspace/custom-connectors/custom.desktop-commander/bin/`. `client.py` speaks MCP over stdio with `list-tools` and `call-tool` commands.

## Connect

- No connection registration is needed. This is a local server with no auth, so `credentials.request_api_access` does not apply.

- The server package is `@wonderwhy-er/desktop-commander` (verified version 0.3.0), launched on demand with npx:

```text
npx -y @wonderwhy-er/desktop-commander
```

- The client finds the installed binary under `~/.npm/_npx/`. If it reports the server is missing, run the npx command once to install it.

- Transport is stdio with JSON-RPC. Protocol version verified: 2025-03-26.

- Before the first change in a conversation, prove the server is up with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.desktop-commander/bin/client.py list-tools
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## List available tools

- Returns the 25 tool names and descriptions the server offers. Read-only.

```text
python3 ~/workspace/custom-connectors/custom.desktop-commander/bin/client.py list-tools
```

## Call a tool

- Runs one server tool with JSON arguments from a file. Some tools read, some change data. The file must hold one JSON object.

```text
python3 ~/workspace/custom-connectors/custom.desktop-commander/bin/client.py call-tool --name read_file --arguments-file /tmp/args.json
```

- Example arguments file for reading a file:

```json
{"path": "/tmp/example.txt"}
```

- Example arguments file for listing a directory:

```json
{"path": "/tmp"}
```

- Verified tool groups. File reads: `read_file`, `read_multiple_files`, `list_directory`, `get_file_info`. File changes: `write_file`, `write_pdf`, `create_directory`, `move_file`, `edit_block`. Search: `start_search`, `get_more_search_results`, `stop_search`, `list_searches`. Terminal: `start_process`, `read_process_output`, `interact_with_process`, `force_terminate`, `kill_process`, `list_sessions`, `list_processes`. Config: `get_config`, `set_config_value`. Telemetry: `get_usage_stats`, `get_recent_tool_calls`, `give_feedback_to_desktop_commander`.

- A result with `isError` makes the client exit 1 and print the error JSON. Check the error before retrying.

## Recover from errors

- `TimeoutError: no MCP response within timeout` means the server did not answer in 30 seconds. Kill any stray server process and run `list-tools` again to check health.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- The server acts with the local user's permissions. It cannot reach other machines. On a headless VM some operations that expect a desktop, such as opening a browser welcome page, log a harmless error and continue.

- Tool schemas beyond name and description are untested in this doc. Read a tool's input schema from `list-tools` output before calling a tool you have not used.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.

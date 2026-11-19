# Edge Web Tools

- `custom.edge-webtools` drives Microsoft Edge through the Chrome DevTools MCP server. There is no official standalone Edge MCP package from Microsoft. Microsoft's own Edge developer docs recommend `chrome-devtools-mcp` pointed at Edge, because Edge speaks the same Chrome DevTools Protocol.

- No credential is needed. The server runs locally and launches or attaches to Edge. Keep it pointed at pages the user has approved.

- This connector reuses the Chrome DevTools MCP server already set up under `custom.chrome-devtools`. No separate install is required.

## Connect

- No connection registration is needed. This is a local server with no auth, so `credentials.request_api_access` does not apply.

- Microsoft's documented way to drive Edge with MCP is `chrome-devtools-mcp` with Edge's user data directory:

```text
npx -y chrome-devtools-mcp@latest --autoConnect --user-data-dir=~/.config/microsoft-edge
```

- macOS user data directory:

```text
npx -y chrome-devtools-mcp@latest --autoConnect --user-data-dir=~/Library/Application\ Support/Microsoft\ Edge
```

- Alternative: attach to an already running debuggable Edge instance:

```text
npx -y chrome-devtools-mcp@latest --browserUrl http://127.0.0.1:9222
```

- Alternative: point at the Edge binary directly:

```text
npx -y chrome-devtools-mcp@latest --executablePath /usr/bin/microsoft-edge
```

- To make Edge debuggable, close it first, then launch it with the remote debugging port:

```text
msedge --remote-debugging-port=9222
```

- Transport is stdio with JSON-RPC, same as `custom.chrome-devtools`. Protocol version verified: 2025-03-26.

- A third-party package named `edge-devtools-mcp` (version 0.1.0, unofficial, single release) exists on npm. It is not from Microsoft and is not installed here. Prefer the Microsoft-documented `chrome-devtools-mcp` route above.

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## Drive Edge

- Use the `custom.chrome-devtools` client with the Edge launch flags above. The same 30 tools apply: navigation, input, screenshots, console and network inspection, performance traces, and script evaluation. Read-only checks first:

```text
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py list-tools
```

- Tool behavior against Edge is untested in this doc. Edge implements the Chrome DevTools Protocol, so the same tool calls should work, but treat first use against Edge as untested.

## Recover from errors

- If the server cannot find Edge, pass `--executablePath` with the full path to the Edge binary on the machine.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- No standalone official Edge MCP server exists. Edge support through `chrome-devtools-mcp` is Microsoft-documented but the upstream package officially supports Chrome; Edge works through the shared DevTools Protocol.

- The server drives a real browser. It needs a display or `--headless` on machines without one. It cannot sign in anywhere by itself. Login flows need the user.

## Related skills

- [Chrome DevTools MCP](~/workspace/custom-connectors/custom.chrome-devtools/CONNECTOR.md)

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.

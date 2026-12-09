# Atlassian MCP — connection card (Oct 3, 2026)

Official server: **Atlassian Rovo MCP** (remote, maintained by Atlassian).
Covers Jira, Confluence, Jira Service Management, Bitbucket, Compass.

## Endpoint
- `https://mcp.atlassian.com/v1/mcp` (current; older path `/v1/mcp/authv2` also seen)
- Transport: HTTP/SSE. Auth: **OAuth 2.1** via browser consent screen.
- Actions inherit the permissions of the Atlassian account that consents.

## Add it to a bot (Grok / Meta / Grok bot / any MCP client)
```json
{
  "mcpServers": {
    "atlassian": {
      "command": "npx",
      "args": ["-y", "mcp-remote@latest", "https://mcp.atlassian.com/v1/mcp"]
    }
  }
}
```
Then complete the OAuth consent in the browser once per client.

## Fallback (API token, local server)
Community server `mcp-atlassian` (`pip install mcp-atlassian` / `uvx mcp-atlassian`).
Needs an API token from https://id.atlassian.com/manage-profile/security/api-tokens
(Robert's hands — token never stored in chat or repo files):
```json
{
  "mcpServers": {
    "mcp-atlassian": {
      "command": "uvx",
      "args": ["mcp-atlassian"],
      "env": {
        "JIRA_URL": "https://pianomanuel.atlassian.net",
        "JIRA_USERNAME": "pianomanuel@gmail.com",
        "JIRA_API_TOKEN": "<from Secure Vault / env, never hardcoded>",
        "CONFLUENCE_URL": "https://pianomanuel.atlassian.net/wiki",
        "CONFLUENCE_USERNAME": "pianomanuel@gmail.com",
        "CONFLUENCE_API_TOKEN": "<same>"
      }
    }
  }
}
```

## Eve's runtime (this environment)
No MCP server plug-in surface exists in Muse's runtime (checked ~/docs/connectors.md).
Eve's live Atlassian routes stay:
1. Browser session (SSO, working — zero extra usage).
2. Secure Vault API-token route (`credentials.request_api_access`) for true
   unattended API automation when Robert hands the token.

## Rollout discipline
1. Read-only first: search, sprint status, blockers, workload.
2. Writes (create/comment/transition/page edits) previewed and confirmed.
3. Least privilege; respect the bot-usage quota (currently exhausted — run local/browser only).

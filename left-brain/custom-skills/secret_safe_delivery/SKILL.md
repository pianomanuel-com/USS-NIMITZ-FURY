# Deliver code without exposing secrets

## Scan before you paste

- Treat every passphrase, token, password, key and one time code as a secret that never appears in chat text.

- Scan any code, HTML, config or command you are about to quote for a secret value before you send it.

- Replace each secret value with a short placeholder such as REDACTED before you quote or paste anything.

- Never paste a complete file in chat when that file contains a secret, even when the user asked for the complete file.

- Never explain a secret by quoting part of it, and never repeat a secret the user pasted in order to confirm it.

## Deliver the real file instead

- Write the complete file with its real secret values to the workspace and give the user the file link instead of pasting the file in chat.

- Tell the user in one plain line what the file contains and where the redacted placeholder sits in the chat copy.

- Check the chat copy once more after redaction and confirm no secret value remains before you send it.

- If you cannot deliver a file link, give the user the exact steps to create the file and to insert the secret themselves.

- If a secret already appeared in chat, say so plainly, stop quoting it, and offer the redacted file delivery as the next step.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to supply a secret through a secure connection flow when a service offers one, rather than asking for the value in chat.

- Keep one redacted example beside the real file so later edits start from the safe copy.

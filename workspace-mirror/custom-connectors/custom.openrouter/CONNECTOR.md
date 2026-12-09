# Openrouter

- `custom.openrouter` connects Muse to OpenRouter, a unified OpenAI-compatible API gateway with one key for hundreds of models from many providers. It authenticates with the registered `api_key` credential and calls only `openrouter.ai`.

- Helpers live in `~/workspace/custom-connectors/custom.openrouter/bin/`. `openrouter.py` lists models and sends chat completions. The full model list from Nov 24, 2026 lives in `models-2026-11-24.json`.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect:

```json
{
  "provider": "openrouter",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["openrouter.ai"]
}
```

- The working base URL is `https://openrouter.ai/api/v1`. Keys are created in the OpenRouter dashboard under Settings, API Keys, and start with `sk-or-v1-`.

- Before the first change in a conversation, prove access with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.openrouter/bin/openrouter.py models
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## List models

- Lists every model the key can call, with id, name, pricing, context length and capabilities. This is a read and it is the harmless proof call.

```text
python3 ~/workspace/custom-connectors/custom.openrouter/bin/openrouter.py models
```

- Verified Nov 24, 2026: 438 models. Model ids carry the provider prefix, for example `openai/gpt-4o-mini`, `meta-llama/llama-3.3-70b-instruct`, `deepseek/deepseek-chat-v3.1`.

## Send a chat completion

- Sends one chat completion to a named model and returns the OpenAI-shaped response with choices, usage and cost. This spends OpenRouter credits, so keep test prompts tiny.

```text
python3 ~/workspace/custom-connectors/custom.openrouter/bin/openrouter.py chat --model openai/gpt-4o-mini --message "Reply with exactly one word: hello"
```

- Verified Nov 24, 2026: model `openai/gpt-4o-mini` replied `Hi!`, 16 tokens total, cost $0.0000033, finish reason `stop`. The `--system` flag adds a system message before the user message.

## Recover from errors

- `401` or `403` means the key was rejected or the request carried no credential. Check the helper attached the credential and the host is registered before re-entering the key.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- OpenRouter is a model gateway only. It cannot reach Tavo itself, which lives local to the user's iPhone, and it cannot list Tavo characters or chats.

- Pricing is per model and per token, shown in each model entry and in the usage block of each completion. Nothing here was verified about the OpenRouter credit balance or rate limits.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.

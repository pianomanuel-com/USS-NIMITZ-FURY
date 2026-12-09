# Poprouter

- `custom.poprouter` connects Muse to PopRouter, an OpenAI-compatible API gateway with one key for hundreds of models. It authenticates with the registered `api_key` credential and calls only `api.poprouter.ai`.

- Helpers live in `~/workspace/custom-connectors/custom.poprouter/bin/`. `poprouter.py` lists models and sends chat completions. The full model list from Nov 24, 2026 lives in `models-2026-11-24.json`.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect:

```json
{
  "provider": "poprouter",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["api.poprouter.ai", "www.api.poprouter.ai"]
}
```

- The working base URL is `https://api.poprouter.ai/v1`. The `www.api.poprouter.ai` host closes the connection without a response, so do not use it as the base URL even though it is registered.

- Before the first change in a conversation, prove access with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.poprouter/bin/poprouter.py --base-url https://api.poprouter.ai/v1 models
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## List models

- Lists every model the key can call, with id, name, pricing, context length, output modalities and capabilities. This is a read and it is the harmless proof call.

```text
python3 ~/workspace/custom-connectors/custom.poprouter/bin/poprouter.py --base-url https://api.poprouter.ai/v1 models
```

- Verified Nov 24, 2026: 255 models, including DeepSeek V4 Flash and Pro, Qwen Plus, GLM 5, Gemini 3.5 Flash and 3.1 Pro, Claude Fable 5.1, Opus 5.5 and Sonnet 5.5. The `--base-url` flag must come before the subcommand.

## Send a chat completion

- Sends one chat completion to a named model and returns the OpenAI-shaped response with choices, usage and service tier. This spends PopRouter credits, so keep test prompts tiny.

```text
python3 ~/workspace/custom-connectors/custom.poprouter/bin/poprouter.py --base-url https://api.poprouter.ai/v1 chat --model deepseek-v4-flash --message "Reply with exactly one word: hello"
```

- Verified Nov 24, 2026: model `deepseek-v4-flash` replied `hello`, 127 tokens total, finish reason `stop`. The `--system` flag adds a system message before the user message.

## Recover from errors

- `RemoteDisconnected` on `www.api.poprouter.ai` means the wrong host. Use `https://api.poprouter.ai/v1` as the base URL.

- `401` or `403` means the key was rejected or the request carried no credential. Check the helper attached the credential and the host is registered before re-entering the key.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- PopRouter is a model gateway only. It cannot reach Tavo itself, which lives local to the user's iPhone, and it cannot list Tavo characters or chats.

- Pricing is per model and per token, shown in each model entry. Nothing here was verified about PopRouter billing, credit balance or rate limits.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.

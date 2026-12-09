# xAI

- `custom.xai` connects Muse to the xAI API (Grok) through its OpenAI-compatible REST API. It authenticates with the registered `api_key` credential and calls only `api.x.ai`.

- Helpers live in `~/workspace/custom-connectors/custom.xai/bin/`. `xai.py` lists models, sends chat completions, generates images and polls deferred image jobs.

- The purpose is generating USS-NIMITZ-FURY ship content. Chat completions produce 3-D room descriptions and Three.js scene code. Image generation produces room concept art for the bridge, TTS rooms and other ship spaces.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect:

```json
{
  "provider": "xai",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["api.x.ai"]
}
```

- The working base URL is `https://api.x.ai/v1`. Keys are created in the xAI console at `https://console.x.ai` and start with `xai-`.

- Verification failed on Dec 8, 2026. The proof call below returned HTTP 400 with `Incorrect API key provided`. The request carried the credential through the surrogate exchange and the host and placement are correct, so the stored key is not accepted by xAI. Reconnect with a console.x.ai key before trusting any operation here.

- Before the first change in a conversation, prove access with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.xai/bin/xai.py models
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## List models

- Lists every model the key can call, with id, owner and creation time. This is a read and it is the harmless proof call. Untested live because the key was rejected on Dec 8, 2026.

```text
python3 ~/workspace/custom-connectors/custom.xai/bin/xai.py models
```

- The endpoint is `GET /v1/models`. Expect Grok chat models such as `grok-4`, `grok-3` and `grok-3-mini`, plus image models such as `grok-imagine-image-2.0`.

## Send a chat completion

- Sends one chat completion to a named model and prints the OpenAI-shaped response with choices, usage and finish reason. This spends xAI credits, so keep test prompts tiny. Untested live because the key was rejected on Dec 8, 2026.

```text
python3 ~/workspace/custom-connectors/custom.xai/bin/xai.py chat --model grok-4 --message "Reply with exactly one word: hello"
```

- The endpoint is `POST /v1/chat/completions`. The `--system` flag adds a system message before the user message. `--temperature` and `--max-tokens` are optional. `--out` saves the full JSON response to a file.

- Default model is `grok-4`. Vision models accept image URLs and base64 images in messages, but this helper sends text only.

## Generate an image

- Generates one or more images from a text prompt and prints the response. Use it for bridge, TTS room and ship concept art. This spends xAI credits. Untested live because the key was rejected on Dec 8, 2026.

```text
python3 ~/workspace/custom-connectors/custom.xai/bin/xai.py image --prompt "Starship bridge interior, black and gold, command chairs facing a large viewscreen" --aspect-ratio 16:9 --resolution 1k --out /tmp/bridge-concept.jpg
```

- The endpoint is `POST /v1/images/generations`. Default model is `grok-imagine-image-2.0`. `--n` takes 1 to 10 images. `--aspect-ratio` takes values such as `1:1`, `16:9`, `9:16`, `4:3`, `3:4`, `2:3`, `3:2`, `21:9` or `auto`. `--resolution` takes `1k` or `2k`.

- `--response-format` takes `url` or `b64_json`. With `url` the API returns temporary hosted URLs, so download them promptly. With `--out` the helper downloads the first image URL or decodes the base64 bytes and saves the file. Without `--out` it prints the JSON only and the image is not saved.

- The legacy image model name is `grok-2-image`. Prefer `grok-imagine-image-2.0`.

## Check a deferred image

- Polls a deferred image job started with `--deferred` on the image command. The deferred call returns a `request_id` at once instead of waiting for the image.

```text
python3 ~/workspace/custom-connectors/custom.xai/bin/xai.py image-status --request-id <request-id>
```

- The endpoint is `GET /v1/images/{request_id}`. A pending job returns HTTP 202. A finished job returns HTTP 200 with `data` and `usage` in the same shape as a synchronous response. A failed job returns HTTP 200 with an `error` holding a `code` and a `message`. Untested live because the key was rejected on Dec 8, 2026.

## Generate 3-D room content

- Use the chat command to draft a room, then the image command for its concept art. Keep the room in one chat call so the description and the scene code match.

- Ask for Three.js scene code with a system message naming the target. Example system text is `You write Three.js r160 scene code for the USS-NIMITZ-FURY starship. Use only Three.js primitives and the black and gold palette. Return code only, no explanation.`

```text
python3 ~/workspace/custom-connectors/custom.xai/bin/xai.py chat --model grok-4 --system "You write Three.js r160 scene code for the USS-NIMITZ-FURY starship. Use only Three.js primitives and the black and gold palette. Return code only, no explanation." --message "Build the bridge deck: command chair, helm and navigation consoles, viewscreen, gold trim, black panels" --out /tmp/bridge-scene.json
```

- Read the returned code from the JSON `choices[0].message.content` field before pasting it into the site. Validate it in the slim site build before publishing. Untested live because the key was rejected on Dec 8, 2026.

## Recover from errors

- `400 Incorrect API key provided` means xAI rejected the stored key. The request carried the credential and the host and placement are correct. Reconnect with a fresh console.x.ai key using `credentials.request_api_access` with the details above and `"reconnect": true`.

- `401` or `403` means the key was rejected or the request carried no credential. Check the helper attached the credential and the host is registered before re-entering the key.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- Only the four commands in this doc are implemented. The image edit endpoint `POST /v1/images/edits` is not implemented. Embeddings, speech, files and batch endpoints are not implemented.

- This connector cannot show the xAI credit balance or usage. Billing lives in the xAI console.

- Image URLs from `url` responses are temporary. Download them promptly or use `b64_json` with `--out`.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.

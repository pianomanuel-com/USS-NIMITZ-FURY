# META_MUSE

- `META_MUSE` connects the ship to the Meta AI / Muse API at `https://api.meta.ai/v1`. It lists models and sends chat completions. It does not store a key.

- The module is `left-brain/custom-connectors/META_MUSE/META_MUSE.py`. The validated catalog from Dec 3, 2026 lives in `catalog-2026-12-03.json`.

## Configuration

- Base URL: `https://api.meta.ai/v1`
- Models: `GET /v1/models`
- Chat completions: `POST /v1/chat/completions`
- Default model: `muse-spark-1.3`
- Muse contact: `myeve@muse.ai`
- API key: environment variable `META_AI_API_KEY` only

Set the variable in the process environment before a call. Do not paste a key into this doc, the catalog, a command line, a log, or the ship database.

The catalog dated 2026-12-03 lists these ten models:

- `muse-wonder-1.0`
- `muse-spark-1.3`
- `muse-spark-1.3-contributor`
- `muse-spark-1.2`
- `muse-spark-1.2-contributor`
- `muse-spark-1.1`
- `muse-ember-1.0`
- `muse-image-1.0`
- `muse-voice-transcribe-1.0`
- `sam-3.1`

## Calls

- List models (read). Verified 2026-12-03: HTTP 200.

```text
python3 left-brain/custom-connectors/META_MUSE/bin/META_MUSE.py models
```

- Chat completion. This spends credits when billing is configured. Verified 2026-12-03: pending billing.

```text
python3 left-brain/custom-connectors/META_MUSE/bin/META_MUSE.py chat --message "Reply with exactly one word: hello"
```

`--model` overrides the default `muse-spark-1.3`. `--system` adds a system message before the user message.

## HTTP 402 billing_not_configured

- A response of HTTP 402 whose error code is `billing_not_configured` raises `BillingNotConfigured`.
- That status means chat completions are pending billing. It is not an authentication failure and it is not a reason to print or rotate the key in this repo.
- `/v1/models` was verified HTTP 200 on 2026-12-03 while chat completions remained pending billing.
- The command exits `3` for `billing_not_configured`, `2` when `META_AI_API_KEY` is unset or blank, and `1` for any other API error. Success prints JSON and exits `0`.

## Limits

- Requests stay on `https://api.meta.ai`. Redirects are refused.
- The module never writes the key into a URL, a log line, or an exception message.
- Public DNS stays off. Nothing here publishes the endpoint.

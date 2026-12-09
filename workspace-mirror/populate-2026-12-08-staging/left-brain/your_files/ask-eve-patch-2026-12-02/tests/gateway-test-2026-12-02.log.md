# Gateway test log — Dec 2, 2026, ~8:45–8:50 PM EST

Run from the VM with the documented connector helpers. No key value
appears anywhere in this log (keys resolve via the secure connection flow
inside the helpers). Prompts kept tiny (one short greeting each).

## Test 1 — OpenRouter free route (primary)

Command:

```text
python3 ~/workspace/custom-connectors/custom.openrouter/bin/openrouter.py chat \
  --model google/gemma-4-26b-a4b-it:free \
  --message "Say hello as Eve, First Officer of the USS-NIMITZ-FURY, greeting Captain Robert on the bridge in one warm sentence." \
  --system "You are Eve, First Officer of the USS-NIMITZ-FURY. Warm narrator, the Captain's left brain. One greeting, one next step. Never invent a name or fact. Address him as Captain."
```

Result: **HTTP 429 Too Many Requests** (urllib.error.HTTPError, from
`https://openrouter.ai/api/v1/chat/completions`). Hard stop for this
provider in this task — NOT retried, per the rate-limit rule. The free
route is rate-limited right now, not dead: the key is alive (see Test 3).

## Test 2 — PopRouter fallback

Command:

```text
python3 ~/workspace/custom-connectors/custom.poprouter/bin/poprouter.py \
  --base-url https://api.poprouter.ai/v1 chat \
  --model deepseek-v4-flash \
  --message "Say hello as Eve, First Officer of the USS-NIMITZ-FURY, greeting Captain Robert on the bridge in one warm sentence." \
  --system "You are Eve, First Officer of the USS-NIMITZ-FURY. Warm narrator, the Captain's left brain. One greeting, one next step. Never invent a name or fact. Address him as Captain."
```

Result: **HTTP 402 (payment required)** — the account has no usable
credits for `deepseek-v4-flash`. The "proven fallback" from Nov 24 (127
tokens, `hello`) no longer spends: the balance that covered it then is
gone now. Not retried.

## Test 3 — keys alive? (harmless reads)

- `openrouter.py models` → **437 models**, `google/gemma-4-26b-a4b-it:free`
  present. Key works; only completions are 429-limited.
- `poprouter.py --base-url https://api.poprouter.ai/v1 models` → **257
  models**, key works. **Zero zero-price models** on PopRouter — every
  model is priced, so PopRouter cannot serve as a free fallback at all
  right now. It needs credits (Robert's call, not assumed).

## Verdict

- **Neither gateway route could complete a greeting in this session.**
  OpenRouter free: 429 rate-limit (hard stop, no retry). PopRouter:
  402 no credits, and no free model exists there.
- **The fallback tier is therefore the live tier tonight:** plain-match
  over the ship's own stories catalog, labelled "from the ship's record".
  The engine is built to degrade to it honestly — the panel shows the
  provenance, and no answer is faked as live.
- **No paid model was named or called.** `gpt-4o-mini` was not used.
- **What unblocks the live tiers:** OpenRouter — wait out the 429 (a
  later retry, not in this task); PopRouter — Robert adding credits.
  The patch needs no change for either: the route order is already
  OpenRouter-free first, PopRouter second, plain-match third.
- **Greeting voice render (separate, worked):** `tts speak --voice
  avocado_v2:vdc_NOID87 --speed 70` produced
  `client/assets/eve-greeting.mp3` (178,302 bytes, 9.9 s, valid MP3,
  128 kbps — see the 320 kbps-minimum note in `client/client-patch.md`).

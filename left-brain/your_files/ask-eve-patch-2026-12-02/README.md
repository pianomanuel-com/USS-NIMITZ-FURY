# Ask Eve — ready-to-apply patch for dev (NOT applied)

**Status: PATCH READY — not applied to dev.** The dev rebuild coordinator
is still editing `uss-nimitz-fury-dev-server` (build `273093e0-…`,
phase `building`, 60%, `build_running: true` as of Dec 2, 8:45 PM EST /
Dec 3, 01:45 UTC — verified again at the end of this build, still
running). Per the sequencing order, nothing was written into the dev
tree. Apply this patch after the coordinator's rebuild lands, in the
order below. **Do NOT touch prod** (fly-in push still running there).

**What this is:** the Ask Eve conversation engine for the ship's onboard
AI — one Talk to Eve conversation across rooms, Eve speaks first (one
greeting, one next step), system prompt as First Officer, gateway call
path (OpenRouter free first, PopRouter fallback, plain-match fallback),
locked-voice speech. Dev only; publish only on the Captain's tap.

## Contents

| File | What it is |
|---|---|
| `eve-system-prompt.md` | System prompt, source of truth (also mirrored in `server/eve-prompt.ts`) |
| `server/eve-prompt.ts` | Drop-in: prompt, greeting, refusal lines, voice + route constants |
| `server/eve-gateway.ts` | Drop-in: gateway chain + plain-match fallback + SEND-line protocol |
| `server/privileged-additions.md` | Merge fragments for `server/src/privileged.ts` (2 contracts + 2 handlers) |
| `server/actions-askEve.patch.md` | Edits for `server/src/actions.ts`: replace `askEve`, add `speakEve` |
| `client/client-patch.md` | Edits for `client/src/App.tsx` (5 edits, exact anchors) |
| `client/assets/eve-greeting.mp3` | Greeting pre-rendered in Eve's locked voice (9.9 s, valid MP3) → copy to `client/src/assets/audio/eve-greeting.mp3` |
| `tests/gateway-test-2026-12-02.log.md` | Real gateway test results (429 + 402 — see below) |

## Apply order

1. Copy `server/eve-prompt.ts` and `server/eve-gateway.ts` into dev
   `server/src/`.
2. Merge `server/privileged-additions.md` fragments into dev
   `server/src/privileged.ts` (imports → contracts → handlers).
3. Apply `server/actions-askEve.patch.md` to dev `server/src/actions.ts`.
4. Copy `client/assets/eve-greeting.mp3` to dev
   `client/src/assets/audio/eve-greeting.mp3`; apply
   `client/client-patch.md` to dev `client/src/App.tsx`.
5. Rebuild (the build regenerates
   `server/.generated/privileged.contract.ts` from the merged
   `privileged.ts` — the new contracts land there automatically).

## Verify after apply (coordinator's pass)

- `bun run typecheck` clean (the patch was typechecked standalone
  against the real SDK + real `schema.ts` + real `stories-data.ts` — exit
  0; see Verification below).
- Ask Eve once on dev: a normal question should answer live when a
  gateway is up, or from the ship's record (labelled "from the ship's
  record") when both are down. **Do not fake a live answer.**
- "Hear Eve" on the greeting plays the bundled MP3; "Hear Eve" on a
  reply renders via `speakEve` in the locked voice. Text always shows.
- Change rooms (bridge → TTS Room) mid-conversation: the thread must
  not restart. Reload the page: the thread must not restart.
- **Runtime-unverified seam:** the privileged handlers spawn `python3`
  (gateway helpers) and the `tts` CLI (voice renders) in the host Bun
  process. That spawn path was verified by typecheck only, not by a live
  dev build (the coordinator owns dev right now). If spawn is blocked in
  the host process, `callEveGateway` returns ok:false and the engine
  degrades to plain-match — verify this path explicitly on the first
  post-apply build. Do NOT work around a spawn failure with a key in an
  env var, a file, or an argument.

## Verification done in this build

- **Gateway test (real, tonight):** OpenRouter free route
  `google/gemma-4-26b-a4b-it:free` → **HTTP 429** (hard stop, not
  retried). PopRouter `deepseek-v4-flash` → **HTTP 402** (no usable
  credits). Both keys alive (models lists: 437 / 257). PopRouter has
  **zero free models**. Full log: `tests/gateway-test-2026-12-02.log.md`.
  Consequence: **both live tiers are down tonight; the plain-match
  fallback is the live tier.** No paid model was named or called.
- **Typecheck:** `eve-prompt.ts` + `eve-gateway.ts` + merged
  `privileged.ts` + patched `actions.ts` + patched `App.tsx` (all five
  client edits applied to a copy) typecheck clean under the project's
  strict settings (exit 0). One real bug caught and fixed by this check:
  the chips-block removal left a dangling JSX opener; the patch doc now
  describes the correct removal.
- **Voice render:** greeting rendered with `tts speak --voice
  avocado_v2:vdc_NOID87 --speed 70`, verified valid MP3, 9.9 s.
- **Keys:** no key value was read, printed, passed, or stored anywhere
  in this patch or its logs. The gateway key resolves inside the
  documented helpers via the secure connection flow at call time only.

## Known gaps / open items (for the parent, not silent)

1. **Greeting bitrate:** the rendered greeting is 128 kbps from the
   `tts` CLI, below the standing 320 kbps MP3 minimum. Re-encode to
   320 kbps (or find the CLI's bitrate control) before calling the voice
   wiring done.
2. **PopRouter needs credits** to serve as a fallback again (402). That
   is Robert's call, not assumed. OpenRouter's 429 should clear on its
   own; retry later, not in this task.
3. **Old prompt corrected:** the previous dev `askEve` prompt described
   Eve with long dark wavy hair + freckles and a Trek-named crew
   (Uhura/Data/Scotty). This patch replaces it with the Dec 2 design
   doc's locked look (short dark bob, NO freckles) and org-chart crew.
4. **`ctx.inference` not kept as a silent tier:** the old action used the
   platform model. This patch routes through the gateways as ordered and
   degrades to plain-match — so outages surface honestly instead of
   hiding behind a different model. If the Captain orders the platform
   model as a third tier, add it as an explicit labelled tier in
   `eve-gateway.ts`.
5. **Thread persistence is client-side** (localStorage, capped at 50
   messages). Server-side thread storage is a follow-up; it would need a
   new table + migration while the coordinator is mid-rebuild.
6. **Per-reply voice costs a TTS render per tap** (`speakEve` renders
   on demand, max 600 chars). Auto-play on reply is attempted but may
   be blocked by the browser; the per-message "Hear Eve" button is the
   reliable path.

## What was NOT done (per constraints)

- Nothing written to the dev tree; nothing touched in prod; nothing
  published; no deletions; no Jira/Confluence writes; no emails; no new
  paid services; no helper modifications (the connector helpers are
  used exactly as documented).

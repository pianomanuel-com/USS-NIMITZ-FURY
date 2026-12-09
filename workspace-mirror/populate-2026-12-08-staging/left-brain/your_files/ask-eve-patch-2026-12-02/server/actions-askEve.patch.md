# `askEve` replacement + `speakEve` — apply to dev `server/src/actions.ts`

Apply after the coordinator's rebuild lands, in this order:
`eve-prompt.ts` → `eve-gateway.ts` (drop-in files, same dir) →
`privileged-additions.md` fragments → this file's two edits → client edits
(`client-patch.md`) → rebuild → verify (see `../README.md` §Verify).

## Edit 1 — response schema

Replace the existing `askEveResponse` (near the top of `actions.ts`):

```ts
const askEveResponse = z.object({
  reply: z.string(),
  wantsExternalSend: z.boolean(),
  externalSummary: z.string(),
  // "live" = a gateway model answered; "record" = plain-match fallback —
  // the Bridge says plainly which one served, so a model outage is never
  // hidden behind a faked-live answer.
  source: z.enum(["live", "record"]),
  // Which model served, or "plain-match" on the fallback tier.
  model: z.string(),
});

const speakEveResponse = z.object({
  ok: z.boolean(),
  // Base64 MP3 in Eve's locked voice (avocado_v2:vdc_NOID87, speed 70),
  // or "" when the render failed — the client then says so plainly and
  // the text reply still stands.
  audioBase64: z.string(),
});
```

## Edit 2 — replace the `askEve` action, add `speakEve`

Replace the whole existing `askEve: defineAction({...})` block with:

```ts
  askEve: defineAction({
    description:
      "Sends the user's prompt to Eve, First Officer, over the model gateways (OpenRouter free route first, PopRouter fallback), with the full thread for context. Requires a server-verified session only — no age gate; the NSFW 18+ confirmation lives only at the TTS Room passcode prompt. When both gateways are down the reply comes from the ship's own record by plain matching, and says so plainly. If the prompt asks for anything to be sent outside the ship, the reply flags it so the client can run the triple-check before any outside send is approved.",
    request: z.object({
      token: z.string().min(1).max(200),
      prompt: z.string().trim().min(1).max(1000),
      // The one thread, shared across rooms; the client sends the recent
      // turns so Eve answers in context. Capped server-side.
      history: z
        .array(z.object({ role: z.enum(["captain", "eve"]), text: z.string().max(2000) }))
        .max(20)
        .default([]),
    }),
    response: askEveResponse,
    privileged: [Privileged.callEveGateway],
    async handler(ctx, args): Promise<z.infer<typeof askEveResponse>> {
      await requireSession(ctx, args.token);
      const result = await askEveViaGateways(ctx, {
        history: args.history,
        prompt: args.prompt,
      });
      return {
        reply: result.reply,
        wantsExternalSend: result.wantsExternalSend,
        externalSummary: result.externalSummary,
        source: result.source,
        model: result.model,
      };
    },
  }),

  speakEve: defineAction({
    description:
      "Renders Eve's reply aloud in her locked voice (avocado_v2:vdc_NOID87, warm narrator, speed 70) and returns the MP3 as base64. Text always accompanies voice; if the render fails the text reply still stands and the client says so plainly. Requires a server-verified session.",
    request: z.object({
      token: z.string().min(1).max(200),
      text: z.string().trim().min(1).max(600),
    }),
    response: speakEveResponse,
    privileged: [Privileged.renderEveVoice],
    async handler(ctx, args): Promise<z.infer<typeof speakEveResponse>> {
      await requireSession(ctx, args.token);
      const res = await ctx.executePrivileged(Privileged.renderEveVoice, {
        text: args.text,
      });
      return { ok: res.ok, audioBase64: res.audioBase64 };
    },
  }),
```

## Edit 3 — import (top of `actions.ts`)

Add after the existing imports:

```ts
import { askEveViaGateways } from "./eve-gateway";
```

Note: the old `askEve` used `ctx.inference.complete` with a structured
schema. That path is deliberately NOT kept as a silent tier: when both
gateways are down the Bridge must say so plainly and answer from the
ship's own record (plain-match), per the connectors map §2. If the
Captain later orders the platform model as a third tier, it goes in
`eve-gateway.ts` as an explicit, labelled tier — never silently.

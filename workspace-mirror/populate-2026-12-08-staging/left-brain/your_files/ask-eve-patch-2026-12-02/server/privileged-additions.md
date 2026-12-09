# Privileged additions — merge into dev `server/src/privileged.ts`

Do NOT add this as a second module: the build extracts the contracts from
`server/src/privileged.ts` only (one `definePrivilegedContracts` /
`definePrivilegedHandlers` pair). Paste the three fragments below into that
file at the anchors given, then rebuild. A contract missing from the
extraction fails loudly at build time, not silently at runtime.

## Why privileged, why spawn

The space server has no vault plumbing, and no key may ever be stored,
printed, or passed as an argument. The privileged handlers run in a host
Bun process and shell out to the documented connector helpers, which
resolve the registered credential through the secure connection flow
(surrogate exchange) at call time. A handler never sees, logs, or returns
a key value — it passes only provider, model, system, and message as argv
(array form, no shell) and reads back only the provider's JSON reply.

**Runtime-unverified seam (flag for the coordinator's verify pass):** that
a privileged handler may spawn `python3` / the `tts` CLI in the host
process, and that the helper's surrogate exchange resolves inside that
process exactly as it does from the VM shell. If spawn is blocked there,
`callEveGateway` returns ok:false and the action degrades to the
plain-match tier — the engine never fakes a live answer. Do NOT work
around a spawn failure by putting a key in an env var, a file, or an
argument; that violates the standing secrets rule.

## Fragment 1 — imports (top of privileged.ts)

Add after the existing `node:crypto` import:

```ts
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
```

## Fragment 2 — contracts (inside `definePrivilegedContracts({...})`, after `passcodeMatches`)

```ts
  callEveGateway: {
    request: z.object({
      provider: z.enum(["openrouter", "poprouter"]),
      model: z.string().min(1).max(120),
      system: z.string().min(1).max(12000),
      message: z.string().min(1).max(8000),
    }),
    response: z.object({
      ok: z.boolean(),
      text: z.string(),
      error: z.string(),
    }),
  },
  renderEveVoice: {
    request: z.object({
      text: z.string().trim().min(1).max(600),
    }),
    response: z.object({
      ok: z.boolean(),
      audioBase64: z.string(),
      error: z.string(),
    }),
  },
```

## Fragment 3 — helpers + handlers

Add the constants and the `gatewayText` helper above
`definePrivilegedHandlers`, and the two handler entries inside it (after
`passcodeMatches`):

```ts
const OPENROUTER_HELPER =
  "/home/hatch/workspace/custom-connectors/custom.openrouter/bin/openrouter.py";
const POPROUTER_HELPER =
  "/home/hatch/workspace/custom-connectors/custom.poprouter/bin/poprouter.py";
// PopRouter base ONLY — the www host closes the connection without a
// response; never use it.
const POPROUTER_BASE = "https://api.poprouter.ai/v1";
const TTS_BIN = "/opt/hatch/bin/tts";
const EVE_VOICE_ID = "avocado_v2:vdc_NOID87";
const EVE_VOICE_SPEED = 70;

function shortError(e: unknown): string {
  const s = e instanceof Error ? e.message : String(e);
  return s.slice(0, 200);
}

function gatewayText(provider: string, stdout: string): string {
  const data = JSON.parse(stdout) as {
    choices?: { message?: { content?: string } }[];
  };
  const text = data.choices?.[0]?.message?.content ?? "";
  if (!text.trim()) throw new Error(`${provider}: empty reply`);
  return text;
}
```

```ts
    callEveGateway: ({ provider, model, system, message }) => {
      const helper =
        provider === "openrouter" ? OPENROUTER_HELPER : POPROUTER_HELPER;
      const args: string[] =
        provider === "openrouter"
          ? ["python3", helper, "chat", "--model", model, "--message", message, "--system", system]
          : ["python3", helper, "--base-url", POPROUTER_BASE, "chat", "--model", model, "--message", message, "--system", system];
      try {
        const proc = Bun.spawnSync(args, { timeout: 60_000 });
        const stdout = proc.stdout.toString();
        if (proc.exitCode !== 0) {
          return {
            ok: false,
            text: "",
            error: `${provider}: helper exited ${proc.exitCode}: ${shortError(proc.stderr.toString())}`,
          };
        }
        try {
          return { ok: true, text: gatewayText(provider, stdout), error: "" };
        } catch (e) {
          return { ok: false, text: "", error: shortError(e) };
        }
      } catch (e) {
        return { ok: false, text: "", error: shortError(e) };
      }
    },

    renderEveVoice: ({ text }) => {
      // Locked voice, always: avocado_v2:vdc_NOID87, warm narrator, speed 70.
      const dir = mkdtempSync(join(tmpdir(), "eve-voice-"));
      const out = join(dir, "eve.mp3");
      try {
        const proc = Bun.spawnSync(
          [TTS_BIN, "speak", "--voice", EVE_VOICE_ID, "--speed", String(EVE_VOICE_SPEED), "--text", text, "--output", out],
          { timeout: 120_000 },
        );
        if (proc.exitCode !== 0) {
          return {
            ok: false,
            audioBase64: "",
            error: `tts exited ${proc.exitCode}: ${shortError(proc.stderr.toString())}`,
          };
        }
        const audioBase64 = readFileSync(out).toString("base64");
        return { ok: true, audioBase64, error: "" };
      } catch (e) {
        return { ok: false, audioBase64: "", error: shortError(e) };
      } finally {
        rmSync(dir, { recursive: true, force: true });
      }
    },
```

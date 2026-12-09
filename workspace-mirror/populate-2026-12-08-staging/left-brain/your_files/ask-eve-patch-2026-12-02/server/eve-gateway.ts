// Ask Eve — gateway call path (dev server-side).
//
// Route (load-bearing order, never change without the Captain's call):
//   1. OpenRouter  google/gemma-4-26b-a4b-it:free   (balance $0.00 — free only)
//   2. PopRouter   deepseek-v4-flash                (proven fallback Nov 24)
//   3. Plain-match over the ship's own stories catalog (no model at all)
//
// NEVER name a paid model on this path. gpt-4o-mini was named once in error
// (Nov 25) and corrected the same morning — it would fail against the $0.00
// OpenRouter balance.
//
// Keys: the server NEVER holds a gateway key. The call runs through the
// privileged `callEveGateway` contract, which shells out to the documented
// connector helpers
//   ~/workspace/custom-connectors/custom.openrouter/bin/openrouter.py
//   ~/workspace/custom-connectors/custom.poprouter/bin/poprouter.py
// which resolve the registered credential through the secure connection
// flow (surrogate exchange) at call time. No key value is read, printed,
// passed, or stored anywhere in this module, in the privileged handler, or
// in the browser. The gateway call runs server-side so keys never reach the
// browser — the client only ever sees the reply.
//
// Transport note: the connector helpers take a single user message plus an
// optional system message (no multi-turn history argument), so the recent
// thread is folded into the one user message as a compact transcript.
// The model answers in raw text (the helpers return the provider JSON,
// the privileged handler extracts choices[0].message.content), so the
// external-send flag travels as a trailing `SEND: ...` line, parsed here.
// ctx.inference is deliberately NOT a silent tier on this path: when both
// gateways are down the Bridge must say so plainly and answer from the
// ship's own record (plain-match), never fake a live answer.

import type { Ctx } from "@hatch/space-sdk";
import { Privileged } from "@space/privileged";
import { STORIES } from "./stories-data";
import {
  EVE_GATEWAY_ROUTE,
  EVE_HISTORY_TURNS,
  EVE_MODEL_DOWN_NO_MATCH,
  EVE_MODEL_DOWN_PREAMBLE,
  EVE_SYSTEM_PROMPT,
} from "./eve-prompt";

export type EveSource = "live" | "record";

export interface EveTurn {
  role: "captain" | "eve";
  text: string;
}

export interface EveAnswer {
  reply: string;
  wantsExternalSend: boolean;
  externalSummary: string;
  /** "live" = a gateway model answered; "record" = plain-match fallback. */
  source: EveSource;
  /** Which model served, or "plain-match" on the fallback tier. */
  model: string;
}

/** Extra instruction appended to the system message on gateway calls only:
 *  the raw-text protocol for the external-send flag (the helpers return
 *  plain text, not the structured output ctx.inference enforces). */
const GATEWAY_SEND_PROTOCOL = [
  "",
  "Reply protocol (gateway calls return plain text, so the send flag travels",
  "as a line, not a field): if — and only if — the Captain's message asks you",
  "to send, deliver, post, or share anything outside this page, end your reply",
  "with a line exactly of the form:",
  "SEND: <one-line summary of exactly what would be sent and to whom>",
  "Otherwise do not include a SEND line anywhere in your reply.",
].join("\n");

const PLAIN_MATCH_LIMIT = 5;

/** Conservative send-intent heuristic for the record tier only (no model
 *  to read the intent). The triple-check still gates everything; this just
 *  makes sure a send request made while the model is down is flagged
 *  instead of silently answered. */
const SEND_INTENT =
  /\b(send|email|e-?mail|message|post|share|text|forward)\b[^.]{0,120}\b(to|for|at)\b/i;

function foldHistory(history: EveTurn[], prompt: string): string {
  const recent = history.slice(-EVE_HISTORY_TURNS * 2);
  if (recent.length === 0) return prompt;
  const transcript = recent
    .map((t) => `${t.role === "captain" ? "Captain" : "Eve"}: ${t.text}`)
    .join("\n");
  return `Conversation so far:\n${transcript}\n\nCaptain now: ${prompt}`;
}

function parseSendLine(text: string): {
  reply: string;
  wantsExternalSend: boolean;
  externalSummary: string;
} {
  const match = text.match(/^SEND:\s*(.+?)\s*$/m);
  if (!match) {
    return { reply: text.trim(), wantsExternalSend: false, externalSummary: "" };
  }
  return {
    reply: text.replace(/^SEND:\s*.+?\s*$/m, "").trim(),
    wantsExternalSend: true,
    externalSummary: (match[1] ?? "").trim().slice(0, 300),
  };
}

function plainMatch(prompt: string): EveAnswer {
  const q = prompt.trim().toLowerCase();
  const matches = STORIES.filter(
    (s) =>
      s.title.toLowerCase().includes(q) ||
      s.id.toLowerCase().includes(q) ||
      s.description.toLowerCase().includes(q) ||
      (s.epic ?? "").toLowerCase().includes(q) ||
      (s.parent ?? "").toLowerCase().includes(q) ||
      s.labels.some((l) => l.toLowerCase().includes(q)),
  ).slice(0, PLAIN_MATCH_LIMIT);

  const sendIntent = SEND_INTENT.test(prompt);
  if (matches.length === 0) {
    return {
      reply: EVE_MODEL_DOWN_NO_MATCH,
      wantsExternalSend: sendIntent,
      externalSummary: sendIntent
        ? "You asked to send something outside the ship while the model link is down — I can't draft it right now; nothing has been sent."
        : "",
      source: "record",
      model: "plain-match",
    };
  }
  const lines = matches.map((s) => `• ${s.title} (${s.type} — ${s.id})`);
  return {
    reply:
      `${EVE_MODEL_DOWN_PREAMBLE} Here's what matches "${prompt.trim()}" on board:\n` +
      lines.join("\n"),
    wantsExternalSend: sendIntent,
    externalSummary: sendIntent
      ? "You asked to send something outside the ship while the model link is down — I can't draft it right now; nothing has been sent."
      : "",
    source: "record",
    model: "plain-match",
  };
}

export async function askEveViaGateways(
  ctx: Ctx,
  args: { history: EveTurn[]; prompt: string },
): Promise<EveAnswer> {
  const message = foldHistory(args.history, args.prompt);
  const system = `${EVE_SYSTEM_PROMPT}${GATEWAY_SEND_PROTOCOL}`;

  const route = [EVE_GATEWAY_ROUTE.primary, EVE_GATEWAY_ROUTE.fallback];
  for (const hop of route) {
    try {
      const res = await ctx.executePrivileged(Privileged.callEveGateway, {
        provider: hop.provider,
        model: hop.model,
        system,
        message,
      });
      if (res.ok && res.text.trim()) {
        const parsed = parseSendLine(res.text);
        return {
          reply: parsed.reply,
          wantsExternalSend: parsed.wantsExternalSend,
          externalSummary: parsed.externalSummary,
          source: "live",
          model: hop.model,
        };
      }
      // Gateway answered without usable text — try the next hop.
    } catch {
      // Privileged call failed (helper error, timeout, no route) — next hop.
    }
  }
  // Both gateways down: the Bridge still works, from the ship's own record.
  return plainMatch(args.prompt);
}

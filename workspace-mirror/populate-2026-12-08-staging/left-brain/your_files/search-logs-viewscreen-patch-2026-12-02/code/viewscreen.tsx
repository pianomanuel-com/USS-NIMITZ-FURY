/* ------------------------------------------------------------------
   The viewscreen — the single answer surface.
   Patch file for uss-nimitz-fury-dev-server (dev only).
   Drop into client/src/viewscreen.tsx.

   Rule (POV Bridge design §1.2 / §5 step 5): Eve's answers, Mira's
   search results, and log entries present on the viewscreen — one
   focus, one surface. Everything else on the bridge stays quiet while
   the viewscreen speaks.

   Mounted ONCE at App level, above the page content, so the same
   surface answers wherever the visitor is (Home search, Bridge, Eve's
   talk panel, log consoles). One focus state; setting a new focus
   replaces the old one — the viewscreen never shows two answers at
   once. Clearing it returns the bridge to full voice.
   ------------------------------------------------------------------ */

import type { ShipLogEntry } from "./shipLogConsoles";
import type { SlimResult } from "./slimSearch";

export type ViewscreenFocus =
  | { kind: "idle" }
  | { kind: "eve"; text: string }
  | { kind: "search"; query: string; results: SlimResult[] }
  | { kind: "log"; entry: ShipLogEntry };

export function viewscreenSourceLabel(focus: ViewscreenFocus): string {
  switch (focus.kind) {
    case "eve":
      return "Eve — First Officer";
    case "search":
      return "Mira — Ops · Search the ship";
    case "log":
      return focus.entry.entityCode === "EVE"
        ? "Ship's Log — Eve"
        : "Commander's Log — Ani";
    default:
      return "Viewscreen";
  }
}

export function Viewscreen(props: {
  focus: ViewscreenFocus;
  onClear: () => void;
  onSelectResult: (r: SlimResult) => void;
}) {
  const { focus } = props;
  if (focus.kind === "idle") return null;
  return (
    <section
      aria-label="Viewscreen"
      aria-live="polite"
      className="viewport-frame viewscreen-panel m-0 mb-7"
    >
      <p className="font-sans-ship m-0 px-5 pt-4 text-[0.72rem] tracking-[0.18em] text-[var(--accent)] uppercase">
        Viewscreen · {viewscreenSourceLabel(focus)}
      </p>

      {focus.kind === "eve" && (
        <div className="px-5 py-4">
          <p className="m-0 text-[1.08rem]">{focus.text}</p>
        </div>
      )}

      {focus.kind === "search" && (
        <div className="px-5 py-4">
          <p className="m-0 mb-3 text-[1.02rem] text-[var(--accent-soft)]">
            Search the ship — “{focus.query}”
          </p>
          {focus.results.length === 0 ? (
            <p role="status" className="m-0">
              Nothing on board matches that yet.
            </p>
          ) : (
            <ul className="m-0 list-none p-0" aria-label="Search results on the viewscreen">
              {focus.results.map((r) => (
                <li key={`${r.kind}-${r.stableKey}`} className="border-b border-[var(--border)] py-3 last:border-b-0">
                  <button
                    type="button"
                    onClick={() => props.onSelectResult(r)}
                    className="block w-full cursor-pointer px-1 text-left"
                  >
                    <span className="font-sans-ship block text-[0.7rem] tracking-[0.16em] text-[var(--accent)] uppercase">
                      {r.kind} · {r.location}
                    </span>
                    <span className="block text-[1.02rem] text-[var(--accent-soft)]">{r.title}</span>
                    <span className="block text-[0.92rem] text-[var(--dim)]">{r.snippet}</span>
                    {r.note && (
                      <span className="block text-[0.88rem] text-[var(--dim)] italic">{r.note}</span>
                    )}
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>
      )}

      {focus.kind === "log" && (
        <div className="px-5 py-4">
          <span className="font-sans-ship block text-[0.7rem] tracking-[0.16em] text-[var(--accent)] uppercase">
            {focus.entry.entityCode === "EVE" ? "Eve — First Officer" : "Ani — The Captain's Commander"}
            {" · "}
            {focus.entry.missionCode} · Circle {focus.entry.circleNumber} — {focus.entry.circleName}
          </span>
          <span className="block text-[1.08rem] text-[var(--accent-soft)]">{focus.entry.title}</span>
          <span className="block text-[0.92rem] text-[var(--dim)]">
            Log date {focus.entry.logDate} · Stardate {focus.entry.stardate} ·{" "}
            <span className="font-sans-ship text-[0.78rem] tracking-[0.14em] uppercase">
              Seed — awaiting the Captain&rsquo;s ear
            </span>
          </span>
          <span className="mt-2 block text-[0.98rem]">{focus.entry.text}</span>
        </div>
      )}

      <div className="flex justify-end px-5 pb-4">
        <button
          type="button"
          onClick={props.onClear}
          className="btn-3d-ghost font-sans-ship inline-flex min-h-[2.8rem] cursor-pointer items-center justify-center border border-[var(--accent)] px-5 py-2 text-[0.8rem] tracking-[0.16em] text-[var(--accent)] uppercase hover:text-[var(--accent-soft)]"
        >
          Clear the viewscreen
        </button>
      </div>
    </section>
  );
}

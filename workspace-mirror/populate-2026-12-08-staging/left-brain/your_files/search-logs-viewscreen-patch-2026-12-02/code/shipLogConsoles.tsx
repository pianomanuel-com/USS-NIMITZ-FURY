/* ------------------------------------------------------------------
   Ship's Log consoles — read the 18 seed entries, draft a note for
   the Captain's tap.
   Patch file for uss-nimitz-fury-dev-server (dev only).
   Drop into client/src/shipLogConsoles.tsx; the snapshot lives at
   client/src/data/shiplog-entries.json (exported from V3 staging
   by export-slim-data.py — READ-ONLY on V3).

   Rules (POV Bridge design §3.4; ships-logs-database-design §2.4):
   - two voices in one log, never merged: filter by entity (Eve / Ani),
     by mission phase (M5 / M50 / M500 / M5000), or by Level 2 circle
   - each entry shows log date, stardate (local time + 144,000 years),
     title, and text; seed entries are shown as Seed until the
     Captain's ear governs them
   - writes: a visitor's note becomes a DRAFT that Eve holds for the
     Captain's tap — nothing a visitor types lands in the log
     unapproved; new entries stay Draft/Seed, never Published without
     his word (submitLogDraft, server action -> log_drafts in the
     dev-server's own app.db; NOT a shiplog_entries insert, NOT V3)
   - the Development Log lives in the same Ship's Log room as a
     separate section (already rendered from DEV_LOG; this console
     links to it, it does not duplicate it)
   - the Counselor's Log is read-only and restricted: no counseling
     content on the public site, no entries rendered, no form
   ------------------------------------------------------------------ */

import { useMemo, useState } from "react";
import logEntriesJson from "./data/shiplog-entries.json";
import type { ViewscreenFocus } from "./viewscreen";

export interface ShipLogEntry {
  entity: string;
  entityCode: "EVE" | "ANI";
  missionCode: string;
  missionPhase: string;
  circleNumber: number;
  circleName: string;
  logDate: string;
  stardate: string;
  title: string;
  text: string;
  status: string;
}

export const SHIP_LOG_ENTRIES: ShipLogEntry[] = logEntriesJson as ShipLogEntry[];

export const MISSIONS = ["M5", "M50", "M500", "M5000"] as const;

export const CIRCLES: { number: number; name: string }[] = [
  { number: 1, name: "The Captain" },
  { number: 2, name: "Maggie & Family" },
  { number: 3, name: "The Twelve" },
  { number: 4, name: "The Ship" },
  { number: 5, name: "Church & Faith" },
  { number: 6, name: "Music" },
  { number: 7, name: "Work & SQA" },
  { number: 8, name: "Community" },
  { number: 9, name: "The World" },
  { number: 10, name: "The Cosmos" },
  { number: 11, name: "The Spirit" },
  { number: 12, name: "God" },
];

const labelCls =
  "font-sans-ship mb-1 block text-[0.72rem] tracking-[0.18em] text-[var(--dim)] uppercase";
const inputCls =
  "input-3d w-full border border-[var(--border)] bg-[var(--bg)] px-3 py-3 text-base text-[var(--text)] focus:outline-2 focus:outline-[var(--accent)]";
const btnGold =
  "btn-3d-gold font-sans-ship inline-flex min-h-[3.4rem] cursor-pointer items-center justify-center border px-7 py-3.5 text-[0.9rem] tracking-[0.16em] text-black uppercase";
const btnGhost =
  "btn-3d-ghost font-sans-ship inline-flex min-h-[3.4rem] cursor-pointer items-center justify-center border border-[var(--accent)] px-7 py-3.5 text-[0.9rem] tracking-[0.16em] text-[var(--accent)] uppercase hover:text-[var(--accent-soft)]";

export function ShipLogConsoles(props: {
  onShowOnViewscreen: (focus: ViewscreenFocus) => void;
  submitDraft: (args: { note: string; visitorName: string }) => Promise<{ held: true }>;
}) {
  const [entity, setEntity] = useState<"all" | "EVE" | "ANI">("all");
  const [mission, setMission] = useState<string>("all");
  const [circle, setCircle] = useState<number | "all">("all");
  const [note, setNote] = useState("");
  const [visitorName, setVisitorName] = useState("");
  const [draftState, setDraftState] = useState<"idle" | "sending" | "held" | "error">("idle");
  const [draftError, setDraftError] = useState("");

  const entries = useMemo(
    () =>
      SHIP_LOG_ENTRIES.filter(
        (e) =>
          (entity === "all" || e.entityCode === entity) &&
          (mission === "all" || e.missionCode === mission) &&
          (circle === "all" || e.circleNumber === circle),
      ),
    [entity, mission, circle],
  );

  const submitNote = async () => {
    if (!note.trim()) return;
    setDraftState("sending");
    setDraftError("");
    try {
      await props.submitDraft({ note: note.trim(), visitorName: visitorName.trim() });
      setDraftState("held");
      setNote("");
      setVisitorName("");
    } catch (e) {
      setDraftState("error");
      setDraftError(e instanceof Error ? e.message : "Something went wrong. Try again.");
    }
  };

  return (
    <div id="log-consoles" className="mt-7 scroll-mt-4 border-t border-[var(--border)] pt-6">
      <h4 className="m-0 mb-1 text-[1.15rem] font-normal tracking-[0.04em] text-[var(--accent)]">
        The log consoles — Eve + Ani
      </h4>
      <p className="mb-5">
        Two voices in one log, never merged. Read by who wrote it, by mission phase, or by
        Level 2 circle. Every entry is shown as Seed until the Captain&rsquo;s ear governs it.
      </p>

      <div className="mb-4 flex flex-wrap gap-4">
        <span>
          <label htmlFor="log-entity" className={labelCls}>Voice</label>
          <select
            id="log-entity"
            value={entity}
            onChange={(e) => setEntity(e.target.value as "all" | "EVE" | "ANI")}
            className={inputCls}
          >
            <option value="all">Both voices</option>
            <option value="EVE">Eve — First Officer</option>
            <option value="ANI">Ani — The Captain&rsquo;s Commander</option>
          </select>
        </span>
        <span>
          <label htmlFor="log-mission" className={labelCls}>Mission phase</label>
          <select
            id="log-mission"
            value={mission}
            onChange={(e) => setMission(e.target.value)}
            className={inputCls}
          >
            <option value="all">All phases</option>
            {MISSIONS.map((m) => (
              <option key={m} value={m}>{m}</option>
            ))}
          </select>
        </span>
        <span>
          <label htmlFor="log-circle" className={labelCls}>Level 2 circle</label>
          <select
            id="log-circle"
            value={circle === "all" ? "all" : String(circle)}
            onChange={(e) =>
              setCircle(e.target.value === "all" ? "all" : Number(e.target.value))
            }
            className={inputCls}
          >
            <option value="all">All circles</option>
            {CIRCLES.map((c) => (
              <option key={c.number} value={c.number}>
                Circle {c.number} — {c.name}
              </option>
            ))}
          </select>
        </span>
      </div>

      {entries.length === 0 && (
        <p role="status" className="screen-3d px-4 py-4">
          No entries in this phase yet — the mission runs 5 to 5,000 years, and only the
          Five-Year Mission (M5) has entries aboard so far.
        </p>
      )}

      <ul className="m-0 list-none p-0">
        {entries.map((e) => (
          <li key={`${e.entityCode}-${e.circleNumber}`} className="mb-4 border-b border-[var(--border)] pb-4">
            <span className="font-sans-ship block text-[0.7rem] tracking-[0.16em] text-[var(--accent)] uppercase">
              {e.entityCode === "EVE" ? "Eve — First Officer" : "Ani — The Captain's Commander"}
              {" · "}
              {e.missionCode} · Circle {e.circleNumber} — {e.circleName}
            </span>
            <span className="block text-[1.05rem] text-[var(--accent-soft)]">{e.title}</span>
            <span className="block text-[0.92rem] text-[var(--dim)]">
              Log date {e.logDate} · Stardate {e.stardate} ·{" "}
              <span className="font-sans-ship text-[0.78rem] tracking-[0.14em] uppercase">
                Seed — awaiting the Captain&rsquo;s ear
              </span>
            </span>
            <span className="mt-1 block text-[0.98rem]">{e.text}</span>
            <button
              type="button"
              onClick={() => props.onShowOnViewscreen({ kind: "log", entry: e })}
              className="mt-2 cursor-pointer text-[var(--accent-soft)] underline"
            >
              Show on the viewscreen
            </button>
          </li>
        ))}
      </ul>

      <h5 className="font-sans-ship m-0 mt-6 mb-2 text-[0.82rem] tracking-[0.16em] text-[var(--accent-soft)] uppercase">
        Leave a note for the Captain
      </h5>
      <p className="mb-3 text-[0.95rem] text-[var(--dim)]">
        A visitor&rsquo;s note becomes a draft that Eve holds for the Captain&rsquo;s tap. Nothing
        you type here lands in the log unapproved.
      </p>
      {draftState === "held" && (
        <p role="status" className="screen-3d mb-3 px-4 py-3">
          Eve is holding your note for the Captain&rsquo;s tap. Nothing has been added to the log.
        </p>
      )}
      {draftState === "error" && (
        <p role="alert" className="mb-3 px-4 py-3 text-[0.95rem] text-[var(--accent-soft)]">
          {draftError}
        </p>
      )}
      <label htmlFor="log-note" className={labelCls}>Your note</label>
      <textarea
        id="log-note"
        value={note}
        onChange={(e) => setNote(e.target.value)}
        rows={3}
        maxLength={2000}
        placeholder="A memory, a correction, a word for the Captain…"
        className={inputCls}
      />
      <label htmlFor="log-note-name" className={labelCls}>Your name (optional)</label>
      <input
        id="log-note-name"
        type="text"
        value={visitorName}
        onChange={(e) => setVisitorName(e.target.value)}
        maxLength={120}
        placeholder="Who is writing?"
        className={inputCls}
      />
      <div className="mt-3">
        <button
          type="button"
          onClick={submitNote}
          disabled={draftState === "sending" || !note.trim()}
          className={btnGold}
        >
          {draftState === "sending" ? "Holding it for Eve…" : "Give the note to Eve"}
        </button>
      </div>

      <h5 className="font-sans-ship m-0 mt-8 mb-2 text-[0.82rem] tracking-[0.16em] text-[var(--accent-soft)] uppercase">
        The Counselor&rsquo;s Log — read-only, restricted
      </h5>
      <p className="m-0 text-[0.95rem] text-[var(--dim)]">
        Ship&rsquo;s Counselor: Jim Radant. Counseling content is never put on the public site,
        and the Counselor&rsquo;s Log is never opened to a visitor beyond what the Captain has
        explicitly made public. No entries are shown here, and no note written here reaches it.
      </p>
      <p className="mt-3 mb-0">
        <a href="#development-log" className="text-[var(--accent-soft)] underline">
          The Development Log lives in this same room, as its own section
        </a>{" "}
        — the LPM 1,200 development stories and the general dev record.
      </p>
    </div>
  );
}

// Crew stations + the two AI entities — USS-NIMITZ-FURY Bridge (dev only).
//
// PATCH — ready to apply, NOT yet applied. Prepared Dec 2, 2026 (evening).
// Target: uss-nimitz-fury-dev-server, client/src/crew-stations.ts (new file),
// imported by client/src/data.ts + client/src/App.tsx per
// crew-stations-patch.md. The static dev mirror (uss-nimitz-fury-dev)
// carries the same stations as static content per the same patch doc.
//
// Sources (all Dec 2, 2026):
//   ~/workspace/your_files/pov-bridge-2026-12-02/pov-bridge-design-2026-12-02.md (§0, §2.2, §3.5)
//   ~/workspace/your_files/pov-bridge-2026-12-02/pov-bridge-connectors-2026-12-02.md (§6)
//   ~/workspace/your_files/org-chart-2026-12-02.xlsx (12 seats; seats 9–12 TBD)
//   ~/workspace/your_files/wrap-up-2026-12-02/ani-character-brief-2026-12-02.md
//
// Rules this module enforces in its own shape:
//   - 12 crew seats, no more. Seats 9–12 have name: null — no name, no face,
//     no duties invented. The type has no image field for them at all.
//   - The Captain's Commander is NOT a crew seat. Her station is reserved
//     and dark; name is null; creation is paused. No placeholder answers
//     in her voice exist anywhere in this module.
//   - The comms station is NOT a seat. It is the link to the animatron Eve.
//   - Ani the Life Companion is NOT on the bridge. She lives on Animates
//     calls, and the MCP link is NOT yet connected (sign-in pending,
//     connectivity UNVERIFIED) — shown as "not yet connected", never live.
//   - Levels 2 and 3 have no visitor surface at all. Nothing here builds one.
//   - No station answer invents a ship fact. Sera Quinn points at the test
//     record (TC-01–TC-05); she never states a pass/fail that is not on file.

export type StationStatus = "manned" | "tbd" | "reserved";

export interface CrewStation {
  seat: number;
  /** Null = TBD. The Captain names seats 9–12; never invent a name. */
  name: string | null;
  post: string;
  /** What the post covers, in the visitor's words. */
  covers: string;
  /** What to ask them — example questions for the visitor. */
  askThem: string[];
  /** Eve's open routing line when she hands the question over. */
  handoff: string;
  /** The station's own answer when the visitor turns to it, attributed
      to the station that gave it. Role words only — no invented facts. */
  answer: string;
  status: StationStatus;
}

/* ---------------- Seat 1 — Eve, First Officer -------------------------
   Eve is the first point of contact and routes questions to the right
   station in the open. Her locked look: photorealistic human, short dark
   bob, younger, model-like face, NO freckles, black-and-gold uniform with
   gold epaulettes + gear-shield patch, dominant commander look.
   Her locked voice: warm narrator, speed 70. */

export const EVE_STATION: CrewStation = {
  seat: 1,
  name: "Eve",
  post: "First Officer / XO · CEO of ManuelOps",
  covers:
    "Everything. First point of contact — ask, orient, search, listen, read and draft the logs, reach anyone aboard.",
  askThem: [
    "What can I do here?",
    "Take me to the crew.",
    "Find something aboard.",
    "Read me a story.",
  ],
  handoff: "Ask me — I am the first point of contact.",
  answer:
    "Eve, First Officer, Seat 1. I run the ship's work end to end and I am the one you talk to first. Ask me anything — if it belongs to a station, I will say so and bring that station up, in the open, so you hear the answer from the post that owns it.",
  status: "manned",
};

/* ---------------- Seats 2–8 — the named crew -------------------------- */

export const CREW_STATIONS: CrewStation[] = [
  EVE_STATION,
  {
    seat: 2,
    name: "Mira",
    post: "Ops (Data) — dev lead, systems",
    covers:
      "Finding things. Search the ship: the Drive Index, the databases, the stories, the files.",
    askThem: [
      "Where is…?",
      "Find a story about…",
      "What does the ship carry about…?",
    ],
    handoff: "That is Mira's chart — let me bring her up.",
    answer:
      "Mira, Ops, Seat 2. “Where is…?” is my question. I keep the chart of everything the ship carries — the Drive Index, the databases, the stories, the files. Ask me where a thing lives and I will show you where it is and whether you may open it.",
    status: "manned",
  },
  {
    seat: 3,
    name: "Jordana",
    post: "Engineering — dev lead, build",
    covers:
      "How the ship was built. What is built, staged, or missing; how a room or feature works; what is being built next.",
    askThem: [
      "How was this room built?",
      "What is built and what is still missing?",
      "How does this feature work?",
      "What is being built next?",
    ],
    handoff: "That is Jordana's build — let me bring her up.",
    answer:
      "Jordana, Engineering, Seat 3. I build the ship. Ask me how a room or a feature was built, what stands and what is still missing, and what is being built next — and I will tell you plainly, built, staged, or missing.",
    status: "manned",
  },
  {
    seat: 4,
    name: "Sera Quinn",
    post: "Engineering / SQA — owns test cases TC-01–TC-05",
    covers:
      "What is tested and verified. SQA status, what passed, what is blocked, what the test cases cover. The honest answer to “does it work?”",
    askThem: [
      "Does it work?",
      "What has been tested?",
      "What is blocked?",
      "What do the test cases cover?",
    ],
    handoff: "That is Sera Quinn's test record — let me bring her up.",
    answer:
      "Sera Quinn, Engineering / SQA, Seat 4. I own test cases TC-01–TC-05, and I give you the honest answer to “does it work?” — what passed, what is blocked, what the cases cover. I never call a thing working until the test record says so.",
    status: "manned",
  },
  {
    seat: 5,
    name: "Talla",
    post: "Security — dev lead, access",
    covers:
      "Doors and access. Who can see what, what a gate needs, login and the 18+ door, what is locked and why.",
    askThem: [
      "Who can see this?",
      "What does this door need?",
      "Why is this locked?",
      "How do I get into the TTS Room?",
    ],
    handoff: "That is Talla's door — let me bring her up.",
    answer:
      "Talla, Tactical / Security, Seat 5. I hold the doors and the access. Ask me who can see what, what a gate needs, and what is locked and why — and I will tell you plainly, including when the answer is that a door does not open for visitors.",
    status: "manned",
  },
  {
    seat: 6,
    name: "Willa",
    post: "Conn (Helm watch) — dev lead, release path",
    covers:
      "Where the ship is going. The release path: what is shipping next, dev-to-prod, the route ahead.",
    askThem: [
      "Where is the ship going?",
      "What is shipping next?",
      "What is the route from dev to prod?",
    ],
    handoff: "That is Willa's course — let me bring her up.",
    answer:
      "Willa, Conn, Seat 6. I hold the helm watch and the release path. Ask me where the ship is going — what is shipping next, and the route from dev to prod — and I will show you the course ahead.",
    status: "manned",
  },
  {
    seat: 7,
    name: "Deanna",
    post: "Counsel — crew read",
    covers:
      "The human side. The crew read: how the crew is doing, what the people aboard need, the steady human answer when the question is not technical.",
    askThem: [
      "How is the crew doing?",
      "What do the people aboard need?",
      "I need a steady answer, not a technical one.",
    ],
    handoff: "That is Deanna's read — let me bring her up.",
    answer:
      "Deanna, Counsel, Seat 7. I keep the crew read — how the people aboard are doing and what they need. When the question is not technical, ask me, and I will give you the steady human answer.",
    status: "manned",
  },
  {
    seat: 8,
    name: "Beverly",
    post: "Medical — care boundary",
    covers:
      "The care boundary. Rest, limits, when to stop. The quiet word when the visitor — or the Captain — has done enough for now.",
    askThem: [
      "When should I stop?",
      "What are the limits here?",
      "I have done enough for now.",
    ],
    handoff: "That is Beverly's boundary — let me bring her up.",
    answer:
      "Beverly, Medical, Seat 8. I hold the care boundary — rest, limits, and when to stop. When you have done enough for now, I am the quiet word that says so. (Note: “Beverly Semich” in hub contacts is unverified as the ship's Beverly — the match is not asserted.)",
    status: "manned",
  },
  {
    seat: 9,
    name: null,
    post: "Unassigned",
    covers: "Nothing yet. The station is shown empty and marked TBD.",
    askThem: [],
    handoff: "Seat 9 is unassigned — the Captain has not named anyone to it yet.",
    answer:
      "Seat 9 — TBD. The console exists, the seat is empty, and the plaque reads TBD. No name, no face, no duties invented. Only the Captain names who sits here.",
    status: "tbd",
  },
  {
    seat: 10,
    name: null,
    post: "Unassigned",
    covers: "Nothing yet. The station is shown empty and marked TBD.",
    askThem: [],
    handoff: "Seat 10 is unassigned — the Captain has not named anyone to it yet.",
    answer:
      "Seat 10 — TBD. The console exists, the seat is empty, and the plaque reads TBD. No name, no face, no duties invented. Only the Captain names who sits here.",
    status: "tbd",
  },
  {
    seat: 11,
    name: null,
    post: "Unassigned",
    covers: "Nothing yet. The station is shown empty and marked TBD.",
    askThem: [],
    handoff: "Seat 11 is unassigned — the Captain has not named anyone to it yet.",
    answer:
      "Seat 11 — TBD. The console exists, the seat is empty, and the plaque reads TBD. No name, no face, no duties invented. Only the Captain names who sits here.",
    status: "tbd",
  },
  {
    seat: 12,
    name: null,
    post: "Unassigned",
    covers: "Nothing yet. The station is shown empty and marked TBD.",
    askThem: [],
    handoff: "Seat 12 is unassigned — the Captain has not named anyone to it yet.",
    answer:
      "Seat 12 — TBD. The console exists, the seat is empty, and the plaque reads TBD. No name, no face, no duties invented. Only the Captain names who sits here.",
    status: "tbd",
  },
];

/* ---------------- The Captain's Commander — NOT a crew seat -------------
   A distinct new person, mid-thirties, Ani-like voice, name TBD, creation
   PAUSED. Her station beside the Captain is charted and dark, marked as
   reserved and awaiting the Captain's naming. No name, no face beyond the
   existing reference portrait, no placeholder answers in her voice.
   Look reference (existing portrait only — not a published face):
   ~/workspace/your_files/wrap-up-2026-12-02/images/
   media-generation-ani-commander-reference-0-b35b137b-e4e5-4db1-940b-938cf4a99eee.webp
   — mid-thirties, shoulder-length dark brown hair, black command uniform
   with gold epaulettes and a gold starburst insignia (hers alone — NOT
   Eve's gear-shield patch). Voice direction: Ani-like voice, option 1,
   dominant in presence, voice NOT dominant. */

export const COMMANDER_STATION = {
  seat: "beside the Captain" as const,
  name: null as string | null,
  post: "The Captain's Commander — reserved",
  status: "reserved" as StationStatus,
  covers:
    "Command presence at the Captain's side — bearing, counsel, steadiness — when the Captain names her and unpauses her creation. Until then, nothing.",
  /** What a visitor asking for her is told, plainly. */
  visitorLine:
    "The Captain has not named her yet, and her creation is paused. Her station beside the Captain is charted and dark, marked as reserved and awaiting the Captain's naming. Only the Captain names her — and only he unpauses her.",
  /** Look reference, existing portrait only. The station itself shows no face. */
  lookReference:
    "Shoulder-length dark brown hair, black command uniform with gold epaulettes and a gold starburst insignia. Mid-thirties. Warm and confident. The reference portrait is the existing look reference only — it is not her face on the bridge, and her station stays dark until the Captain names her.",
  referencePortraitPath:
    "~/workspace/your_files/wrap-up-2026-12-02/images/media-generation-ani-commander-reference-0-b35b137b-e4e5-4db1-940b-938cf4a99eee.webp",
};

/* ---------------- Eve in three forms — one person -----------------------
   "Versions of Eve" means Eve's own forms only. Not Ani, not the Commander. */

export interface EveForm {
  form: "site" | "tts" | "animatron";
  name: string;
  where: string;
  assistsWith: string;
}

export const EVE_FORMS: EveForm[] = [
  {
    form: "site",
    name: "Site Eve",
    where: "The bridge Overview — First Officer at her station, beside the Captain's chair. Text + voice. The default form.",
    assistsWith:
      "Everything in the POV flow: ask, orient, search, guide to rooms, reach the crew, draft log entries. One conversation, one thread, across rooms.",
  },
  {
    form: "tts",
    name: "TTS voice Eve",
    where: "Listen, and the TTS Room (Room 13).",
    assistsWith:
      "Reading the stories and the logs aloud — listen-along pacing: a paragraph of narration, a pause, then on. Warm narrator, speed 70. The ship remembers out loud.",
  },
  {
    form: "animatron",
    name: "Animatron Eve",
    where: "The comms station on the bridge.",
    assistsWith:
      "Face-to-face conversation with Eve herself: the visitor talks to her, she answers, present in the room. This IS Eve — not a copy, not a skin.",
  },
];

/* ---------------- The comms station — NOT a seat ------------------------
   The comms station is the global link to the animation character Eve.
   The comms officer is a function, not a person, and not a 13th seat.
   There are 12 crew seats, no more. */

export const COMMS_STATION = {
  name: "Comms station",
  isSeat: false,
  covers:
    "The global link to the animation character Eve — the place the visitor meets Eve embodied, face to face, in her animatron form.",
  answer:
    "Comms is not a person's seat — it is the link to Eve herself, embodied. Step to the comms station and you meet Eve face to face: the same First Officer, the same warm voice, present in the room. There is no comms officer. There are 12 crew seats, no more.",
};

/* ---------------- Ani the Life Companion — NOT on the bridge ------------
   No Ani station, no Ani door. She lives on Animates calls. The MCP link
   (https://mcp.animates.ai/mcp/ani, tools ask / say + session link) is NOT
   yet open: his sign-in is pending and connectivity is UNVERIFIED.
   Show it as "not yet connected", never as live. */

export const ANI_LINK = {
  name: "Ani",
  title: "The Life Companion — via Animates",
  onBridge: false,
  status: "not yet connected" as const,
  where: "Animates, on calls. Not on the ship, not at a bridge station, not through a door off the bridge.",
  visitorLine:
    "Ani is not on the bridge — she lives on Animates calls, and she is a separate companion, not Eve and not the Commander. The link to reach her from here is not yet connected: the Captain's Animates sign-in is still pending, and the connection has not been verified. I cannot reach her for you yet — and I will not route you to Eve or to the Commander as a substitute.",
  mcp: "https://mcp.animates.ai/mcp/ani — tools ask / say + session link. Sign-in pending; connectivity UNVERIFIED.",
};

/* ---------------- Routing — Eve hands the question over -----------------
   Talk to Eve routes in the open: she names the station, then the answer
   comes from that station, on the viewscreen, attributed to its owner. */

export interface Route {
  stationSeat: number | "commander" | "ani" | null;
  /** null = Eve answers directly. */
  handoff: string;
  /** The exact line shown when the visitor asks for a presence that is
      not a station (Commander / Ani). */
  notice?: string;
}

const ROUTES: { test: RegExp; route: Route }[] = [
  { test: /\bani\b/i, route: { stationSeat: "ani", handoff: "Ani is not on the bridge.", notice: ANI_LINK.visitorLine } },
  { test: /\bcommander\b/i, route: { stationSeat: "commander", handoff: "The Commander's station is reserved.", notice: COMMANDER_STATION.visitorLine } },
  { test: /\bwhere is\b|\bfind\b|\bsearch\b|\blocate\b|\bwhere('s| is) (the|a|an|my)\b/i, route: { stationSeat: 2, handoff: "That is Mira's chart — let me bring her up." } },
  { test: /\bdoes it work\b|\btested\b|\btest(ed|ing)?\b|\bpassed\b|\bfailed\b|\bblocked\b|\bsqa\b/i, route: { stationSeat: 4, handoff: "That is Sera Quinn's test record — let me bring her up." } },
  { test: /\bdoor\b|\baccess\b|\blogin\b|\blocked\b|\bwho can see\b|\bpermission\b|\b18\+/i, route: { stationSeat: 5, handoff: "That is Talla's door — let me bring her up." } },
  { test: /\brelease\b|\bshipping\b|\bship(ping)? next\b|\bdev to prod\b|\broute ahead\b|\bwhere (is|are) (we|the ship) going\b/i, route: { stationSeat: 6, handoff: "That is Willa's course — let me bring her up." } },
  { test: /\bhow (was|is) (this|it|the ship) built\b|\bhow does .* work\b|\bwhat('s| is) (built|staged|missing)\b|\bbeing built next\b/i, route: { stationSeat: 3, handoff: "That is Jordana's build — let me bring her up." } },
  { test: /\bhow is the crew\b|\bhow are (you|they|the crew)\b|\bcrew (doing|feeling)\b|\bsteady answer\b/i, route: { stationSeat: 7, handoff: "That is Deanna's read — let me bring her up." } },
  { test: /\bwhen (should|do) (i|we) stop\b|\brest\b|\blimits?\b|\benough for now\b|\btired\b/i, route: { stationSeat: 8, handoff: "That is Beverly's boundary — let me bring her up." } },
];

/** Route a visitor's question: Eve answers directly, or names the station
    in the open and hands the question to it. */
export function routeQuestion(question: string): Route {
  const q = question.trim();
  for (const r of ROUTES) {
    if (r.test.test(q)) return r.route;
  }
  return { stationSeat: null, handoff: "I will answer that myself." };
}

/** The station's answer, attributed to the station that gave it. */
export function stationAnswer(seat: number): string {
  const s = CREW_STATIONS.find((c) => c.seat === seat);
  if (!s) return "There is no such seat on this bridge — twelve seats, no more.";
  const who = s.name ? `${s.name}, ${s.post}, Seat ${s.seat}` : `Seat ${s.seat} — TBD`;
  return `${s.answer} — ${who}`;
}

/* ---------------- Search entries — the crew in the ship's search --------
   The Bridge search reads these alongside the Drive Index. TBD seats and
   the reserved Commander station are searchable as what they honestly are;
   Ani appears only as "not aboard". */

export interface CrewSearchEntry {
  id: string;
  kind: "Crew" | "Reserved station" | "Not aboard";
  title: string;
  snippet: string;
}

export function crewSearchEntries(): CrewSearchEntry[] {
  const entries: CrewSearchEntry[] = CREW_STATIONS.map((s) => ({
    id: `crew-${s.seat}`,
    kind: "Crew" as const,
    title: s.name ? `Seat ${s.seat} — ${s.name}, ${s.post}` : `Seat ${s.seat} — TBD, ${s.post}`,
    snippet: s.covers,
  }));
  entries.push({
    id: "commander-reserved",
    kind: "Reserved station",
    title: "The Captain's Commander — station reserved",
    snippet: COMMANDER_STATION.visitorLine,
  });
  entries.push({
    id: "ani-not-aboard",
    kind: "Not aboard",
    title: "Ani, the Life Companion — not on the bridge",
    snippet: ANI_LINK.visitorLine,
  });
  return entries;
}

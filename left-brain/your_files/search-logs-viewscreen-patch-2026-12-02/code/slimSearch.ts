/* ------------------------------------------------------------------
   Slim search — the Bridge search bar wired to the slim index.
   Patch file for uss-nimitz-fury-dev-server (dev only).
   Drop into client/src/slimSearch.ts; the snapshot lives at
   client/src/data/slim-search-index.json (exported from V3 staging
   by export-slim-data.py — READ-ONLY on V3, never a live read).

   Contract (slim-search-design-2026-12-02.md §3/§5):
   - normalize: lowercase, collapse whitespace
   - match exact -> prefix -> contains; rank by tier, then RankWeight,
     then display title A-Z; top 10
   - every result is a link (title + kind + where it lives + one-line
     snippet, max 256 chars); a result that cannot be expressed as a
     link is not returned
   - zero results: "Nothing on board matches that yet"
   - offline-capable: plain matching; the free-model route may interpret
     the query first (interpretSearchQuery, server action) but NEVER
     rewrites results, and the bar works with it off (default: off —
     the Captain is out of usage, so no inference runs on the default path)
   - the runtime query log is the dev-server's own app.db table
     (search_log, see server-patch.ts) — NOT V3's dbmgmt_search_log,
     which stays at 0 rows until the live MSSQL replay (USS-1437)
   ------------------------------------------------------------------ */

import slimIndexJson from "./data/slim-search-index.json";

/* Snapshot rows are compact arrays: [kind, title, key, stableKey,
   location, snippet, rankWeight]. See export-slim-data.py. */
export type SlimKind =
  | "Story"
  | "Room"
  | "Track"
  | "PhotoEvent"
  | "Crew"
  | "SuperAdmin"
  | "Database"
  /* Local on-page fill-ins only (see app-wiring.md W2): the existing
     client SEARCH_INDEX kinds, which the slim index does not carry. */
  | "Drive Index"
  | "Ship's Log";

export interface SlimRow {
  kind: SlimKind;
  title: string;
  key: string;
  stableKey: string;
  location: string;
  snippet: string;
  rankWeight: number;
}

const SLIM_INDEX: SlimRow[] = (slimIndexJson as unknown as [SlimKind, string, string, string, string, string, number][]).map(
  ([kind, title, key, stableKey, location, snippet, rankWeight]) => ({
    kind,
    title,
    key,
    stableKey,
    location,
    snippet: snippet.slice(0, 256),
    rankWeight,
  }),
);

/* Captain-only rooms have NO visitor surface (POV Bridge design §4.1:
   Level 2 and Level 3 are absent, not gated). Their rows stay in the
   snapshot, but the visitor-facing search never returns them. A
   Captain-only build lifts this filter with one flag — it is not a
   data change, and nothing about the rooms is rendered to a visitor. */
const CAPTAIN_ONLY_ROOM_KEYS = new Set([
  "level 2 crew home",
  "level 2 god-view board",
  "level 3 beyond the veil",
]);

export const ZERO_RESULT_TEXT = "Nothing on board matches that yet";

export function normalizeQuery(raw: string): string {
  return raw.trim().toLowerCase().replace(/\s+/g, " ");
}

/* Where a result lands on the site. Every kind resolves to a real
   in-site target; a row that cannot be expressed as a link is dropped
   by searchSlim and never shown. */
export type SlimLink =
  | { type: "page"; page: "home" | "bridge" | "listen" | "stories"; anchor?: string }
  | { type: "storiesQuery"; query: string }
  | { type: "track"; title: string }
  | { type: "login"; door: "ship" | "tts" };

export interface SlimResult extends SlimRow {
  link: SlimLink;
  /** Extra honest note shown under a result that is charted, staged,
      or otherwise not openable as a room yet. */
  note?: string;
}

/* Room stableKeys (lowercased display keys from the snapshot) -> site. */
function roomLink(key: string, stableKey: string): SlimLink | null {
  switch (key) {
    case "the bridge":
      return { type: "page", page: "bridge" };
    case "home":
      return { type: "page", page: "home" };
    case "listen":
      return { type: "page", page: "listen" };
    case "tts room / room 13":
    case "elevator to floor 13":
      return { type: "login", door: "tts" };
    case "ship's log":
      return { type: "page", page: "home", anchor: "ship-log" };
    case "drive index":
      return { type: "page", page: "bridge", anchor: "drive-index" };
    case "login / the doors":
      return { type: "login", door: "ship" };
    /* Staged or charted-not-built: link to the Drive Index, where the
       room's status is stated honestly — never faked as open. */
    case "music room":
    case "corridor":
    case "rest lounge":
    case "the vault":
    case "super-administrator portal":
      return { type: "page", page: "bridge", anchor: "drive-index" };
    default:
      void stableKey;
      return null;
  }
}

function roomNote(key: string): string | undefined {
  if (key === "music room") return "Staged — fitted out, not yet open.";
  if (key === "corridor" || key === "rest lounge") return "Charted, not built yet.";
  if (key === "the vault") return "Charted, not built yet — where the most precious records will sleep, sealed.";
  if (key === "super-administrator portal")
    return "Charted, not built yet — three super-administrators only.";
  return undefined;
}

function resolveLink(row: SlimRow): SlimLink | null {
  switch (row.kind) {
    case "Crew":
      return { type: "page", page: "bridge", anchor: "bridge-crew" };
    case "Room":
      return roomLink(row.key, row.stableKey);
    case "Story":
      /* LPM development stories live in the Development Log section of
         the Ship's Log room; the rest open the Stories library filtered
         by the story's own title. */
      if (row.location.toLowerCase().includes("lpm")) {
        return { type: "page", page: "home", anchor: "development-log" };
      }
      return { type: "storiesQuery", query: row.title };
    case "Track":
      return { type: "track", title: row.title };
    case "PhotoEvent":
    case "Database":
    case "SuperAdmin":
      return { type: "page", page: "bridge", anchor: "drive-index" };
    default:
      return null;
  }
}

/* Seats 9–12 are TBD: shown empty and marked TBD, no duties invented
   (POV Bridge design §2.2). The staged index carries a role line on
   some TBD seats; the patch does not present it as a filled post. */
function displaySnippet(row: SlimRow): string {
  if (row.kind === "Crew" && row.title.includes("(TBD)")) {
    return "Station unassigned — awaiting the Captain's naming.";
  }
  return row.snippet;
}

export function searchSlim(rawQuery: string): SlimResult[] {
  const q = normalizeQuery(rawQuery);
  if (!q) return [];
  const tierOf = (key: string): number => {
    if (key === q) return 0;
    if (key.startsWith(q)) return 1;
    if (key.includes(q)) return 2;
    return -1;
  };
  const scored: { row: SlimRow; tier: number }[] = [];
  for (const row of SLIM_INDEX) {
    if (row.kind === "Room" && CAPTAIN_ONLY_ROOM_KEYS.has(row.key)) continue;
    const tier = tierOf(row.key);
    if (tier < 0) continue;
    scored.push({ row, tier });
  }
  scored.sort(
    (a, b) =>
      a.tier - b.tier ||
      b.row.rankWeight - a.row.rankWeight ||
      a.row.title.localeCompare(b.row.title),
  );
  const out: SlimResult[] = [];
  for (const { row } of scored) {
    if (out.length >= 10) break;
    const link = resolveLink(row);
    if (!link) continue; /* un-linkable results are not returned */
    out.push({
      ...row,
      snippet: displaySnippet(row),
      link,
      note: row.kind === "Room" ? roomNote(row.key) : undefined,
    });
  }
  return out;
}

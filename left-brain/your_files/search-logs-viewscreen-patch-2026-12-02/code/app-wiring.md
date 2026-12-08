# App wiring — Search + Ship's Log + Viewscreen into `App.tsx`

Patch for `uss-nimitz-fury-dev-server` (dev only). Apply AFTER the
dev rebuild coordinator finishes (its build is running at patch time —
see `patch-apply.md` §0). Anchors are quoted source text, not line
numbers: the coordinator is re-running dev, so line numbers will move.
Re-check each anchor after the rebuild lands; if an anchor no longer
matches, stop and re-read the rebuilt section instead of guessing.

Files the patch adds (drop in first):
- `client/src/data/slim-search-index.json` — from this folder
- `client/src/data/shiplog-entries.json` — from this folder
- `client/src/slimSearch.ts` — `code/slimSearch.ts`
- `client/src/shipLogConsoles.tsx` — `code/shipLogConsoles.tsx`
- `client/src/viewscreen.tsx` — `code/viewscreen.tsx`
- `server/src/schema.ts` + `server/src/actions.ts` — `code/server-patch.ts`
- `client/src/theme.css` — append the CSS in §6 below

## W1. Imports

Anchor (top of `client/src/App.tsx`):
```tsx
import {
ANIMATRON,
```
Insert after the existing `./data` import block (after `} from "./data";`):
```tsx
import { normalizeQuery, searchSlim, ZERO_RESULT_TEXT, type SlimLink, type SlimResult } from "./slimSearch";
import { ShipLogConsoles } from "./shipLogConsoles";
import { Viewscreen, type ViewscreenFocus } from "./viewscreen";
```

## W2. Viewscreen state (App level, next to the search state)

Anchor:
```tsx
  /* ---------- search ---------- */
  const [query, setQuery] = useState("");
  const results = useMemo(() => searchShip(query), [query]);
  const hasQuery = query.trim().length > 0;
```
Replace with:
```tsx
  /* ---------- viewscreen — the single answer surface ---------- */
  /* One focus, one surface: Eve's answers, Mira's search results,
     and log entries all present here. Setting a new focus replaces
     the old one; the viewscreen never shows two answers at once. */
  const [viewscreen, setViewscreen] = useState<ViewscreenFocus>({ kind: "idle" });
  const clearViewscreen = () => setViewscreen({ kind: "idle" });

  /* ---------- search (Mira / Drive Index, slim index) ---------- */
  const SEARCH_INTERPRETATION_ENABLED = false; /* free-model query
    interpretation is OFF by default — the Captain is out of usage.
    Plain matching is the whole bar until he turns this on. */
  const [query, setQuery] = useState("");
  const slimResults = useMemo(() => searchSlim(query), [query]);
  /* The slim index is the bar's source. Local on-page entries (Drive
     Index rows, crew roster, Listen tracks, the Ship's Log heading)
     fill any slots left under 10, ranked after slim results, so the
     bar keeps answering for things that live only on the page.
     NOTE: the rebuild coordinator is re-running the roster — re-check
     this merge against the rebuilt CREW/SEARCH_INDEX before shipping. */
  const results: SlimResult[] = useMemo(() => {
    const seen = new Set(slimResults.map((r) => r.title.toLowerCase()));
    const fill: SlimResult[] = searchShip(query)
      .filter((e) => !seen.has(e.title.toLowerCase()))
      .slice(0, Math.max(0, 10 - slimResults.length))
      .map((e) => ({
        kind: e.kind,
        title: e.title,
        key: e.title.toLowerCase(),
        stableKey: e.id,
        location:
          e.kind === "Drive Index" ? "Drive Index / Bridge" : e.kind === "Crew" ? "Bridge / Crew" : e.kind === "Track" ? "Listen / Tracks" : "Ship's Log / Home",
        snippet: e.snippet.slice(0, 256),
        rankWeight: 0,
        link:
          e.trackIndex !== undefined
            ? { type: "track", title: e.title }
            : { type: "page", page: e.page, anchor: e.anchor },
      }));
    return [...slimResults, ...fill];
  }, [query, slimResults]);
  const hasQuery = query.trim().length > 0;

  /* Present the search on the viewscreen and log the query in the
     dev-server's own query log (app.db search_log — NOT V3).
     Fire-and-forget: a logging failure must never fail a search. */
  const presentSearch = (raw: string) => {
    const q = normalizeQuery(raw);
    if (!q) return;
    const found = searchSlim(raw);
    setViewscreen({ kind: "search", query: raw.trim(), results: found });
    api
      .logSearchQuery({
        queryText: raw.trim().slice(0, 512),
        queryNormalized: q,
        resultCount: found.length,
        topResult: found[0]?.title ?? null,
        modelUsed: "plain-match",
      })
      .catch(() => undefined);
  };
```

## W3. Eve's replies go to the viewscreen

Anchor (inside `askEveMut`, in `onSuccess`):
```tsx
      speakReply(res.reply);
    },
```
Insert before `speakReply(res.reply);`:
```tsx
      setViewscreen({ kind: "eve", text: res.reply });
```

## W4. Slim-result navigation

Anchor:
```tsx
  const goToResult = (entry: SearchEntry) => {
```
Add directly above it:
```tsx
  const goToSlimResult = (r: SlimResult) => {
    clearViewscreen();
    const link: SlimLink = r.link;
    if (link.type === "login") {
      openLogin();
      return;
    }
    if (link.type === "storiesQuery") {
      setStoryFilter(() => {
        setStoryQuery(link.query);
      });
      goTo("stories");
      return;
    }
    if (link.type === "track") {
      const idx = PLAYLIST.findIndex(
        (t) => t.title.toLowerCase() === link.title.toLowerCase(),
      );
      if (idx >= 0) selectTrack(idx, false);
      goTo("listen");
      return;
    }
    goTo(link.page, link.anchor);
  };
```
(`SearchEntry`/`goToResult` stay for the Listen/track search paths that
already use them; the Home search bar and the viewscreen use
`goToSlimResult`.)

## W5. Mount the viewscreen + quiet the rest

Find the page-content wrapper in the `return` (the element that wraps
the `{page === "home" && (...)}` blocks). Directly inside it, above
the first page block, insert:
```tsx
<Viewscreen
  focus={viewscreen}
  onClear={clearViewscreen}
  onSelectResult={goToSlimResult}
/>
```
And add the quiet class to that same wrapper:
```tsx
<div className={viewscreen.kind === "idle" ? undefined : "viewscreen-quiet"}>
  {/* ...existing page blocks... */}
</div>
```
If the return has no single wrapper (it renders page sections
directly), wrap the page sections in that div. While the viewscreen
speaks, the rest of the bridge stays quiet: dimmed, no competing
calls to action — see the CSS in §6. The viewscreen itself is
outside/above the quiet wrapper so it stays full voice.

## W6. Home search section — submit + spec wording

Anchor (the `{/* Search */}` section on Home):
```tsx
              <label htmlFor="ship-search" className={labelCls}>
                Search the ship
              </label>
              <input
                id="ship-search"
                type="search"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Try “Scotty”, “warp”, “letters”, or “log”…"
                className={inputCls}
              />
```
Replace with a submit form (live preview stays — it is existing
behavior — but Enter/submit is what presents on the viewscreen and
logs the query, per the slim contract §5: one text field, one submit):
```tsx
              <form
                onSubmit={(e) => {
                  e.preventDefault();
                  presentSearch(query);
                }}
              >
                <label htmlFor="ship-search" className={labelCls}>
                  Search the ship
                </label>
                <input
                  id="ship-search"
                  type="search"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="Try “Mira”, “SQA”, “the bridge”, or “log”…"
                  className={inputCls}
                />
                <button type="submit" className={btnGold} style={{ marginTop: "0.75rem" }}>
                  Search
                </button>
              </form>
```
In the same section, the results list buttons change from
`onClick={() => goToResult(r)}` to `onClick={() => goToSlimResult(r)}`,
and the zero-result block changes to the spec wording:
```tsx
              {hasQuery && results.length === 0 && (
                <div role="status" className="screen-3d mt-4 px-4 py-4">
                  <p className="m-0 text-[1.02rem] text-[var(--accent-soft)]">
                    {ZERO_RESULT_TEXT}
                  </p>
                  <p className="m-0 mt-1 text-[0.92rem] text-[var(--dim)]">
                    Nothing on board matches “{query.trim()}” — not in the Drive Index, the
                    Ship&rsquo;s Log, the crew roster, or the track list. Try a name, a station,
                    or a word from a story title.
                  </p>
                </div>
              )}
```
Note the wording change from the current "No results for …" /
"Nothing aboard matches" to the spec's "Nothing on board matches that
yet" — the viewscreen and the inline block must say the same thing.

## W7. Ship's Log consoles — inside the Ship's Log section

Anchor (end of the Development Log block, after):
```tsx
                <p className="m-0 text-[0.95rem] text-[var(--dim)]">{DEV_LOG.storyTexts}</p>
              </div>
            </section>
```
Insert the consoles component immediately after the
`{DEV_LOG.storyTexts}` paragraph, still inside the `#development-log`
div's parent section (same room, separate section — the consoles sit
above the Development Log's own content in reading order; the
Development Log itself is untouched):
```tsx
              <ShipLogConsoles
                onShowOnViewscreen={setViewscreen}
                submitDraft={async ({ note, visitorName }) =>
                  api.submitLogDraft({ token: token ?? undefined, visitorName, note })
                }
              />
```
The Counselor's Log notice and the Development Log link live inside
`ShipLogConsoles`; nothing else in the Ship's Log section changes.

## §6. CSS — append to `client/src/theme.css`

```css
/* Viewscreen: while it speaks, everything else on the bridge stays quiet. */
.viewscreen-panel {
  border: 1px solid var(--accent);
  background:
    radial-gradient(ellipse at 50% 0%, rgba(212, 175, 55, 0.12), transparent 60%),
    var(--surface);
}
.viewscreen-quiet {
  opacity: 0.55;
  transition: opacity 0.3s ease;
}
@media (prefers-reduced-motion: reduce) {
  .viewscreen-quiet { transition: none; }
}
```

## W8. Typecheck + probe (after the rebuild lands)

1. `bun run typecheck` in the space — must pass.
2. Build through the web-artifact tools only (never `bun run build`
   directly, never hand-edit `.space-build/` — per the space AGENTS.md).
3. Probe on dev (desktop + phone width): search "mira" → Seat 2 — Mira
   result present, top 10, each a link; "sqa" → 10 results; nonsense
   query → "Nothing on board matches that yet"; log consoles filter
   Eve/Ani/M5/Circle 3; a draft note submits and shows the held
   message; viewscreen shows Eve's reply, a search, and a log entry,
   one at a time, with the rest of the page quieted; zero console
   errors; no broken images; no overflow.
4. Confirm `search_log` in the dev-server's app.db gained exactly the
   probe queries (read via the artifact's own data tooling — never
   sqlite against app.db by hand), and V3's `dbmgmt_search_log` is
   still 0 rows.

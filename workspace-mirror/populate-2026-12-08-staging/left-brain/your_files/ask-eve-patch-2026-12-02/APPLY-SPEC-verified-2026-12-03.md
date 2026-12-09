# Ask Eve patch — verified apply spec (for the agent holding artifact.edit)

Date: Dec 3, 2026, ~04:50 EST. Builder subagent could NOT apply: `artifact.edit`
(and `artifact.status` / create / delete) are NOT exposed in a depth-2 subagent
session — loading the `artifact` namespace returned only
`artifact.restore`, `artifact.share`, `artifact.unshare`. Hand-editing
`~/workspace/ts-spaces/` and `bun run build` are both forbidden, so the patch
is NOT applied. Everything below was verified read-only so the applying agent
can go straight to `artifact.edit` on slug `uss-nimitz-fury-dev-server`
(edit_complexity high). Do NOT touch prod (`uss-nimitz-fury-site`).

## Apply gate — VERIFIED

- `uss-nimitz-fury-dev-server/.harness/build_progress.json`: build_running:false,
  phase testing, 85%, build `00303ff0-6a6e-43ac-a1a6-9de1dfefbe27`.
- `uss-nimitz-fury-dev/.harness/build_progress.json`: build_running:false,
  phase testing, 85%, build `b62c2920-031d-4d86-b857-aaba3f40ccbd`.
- Prod `uss-nimitz-fury-site` build_progress: build_running:false, phase
  polishing, 95% — NOT touched, fly-in v15 publish still pending Robert's card.

## Greeting MP3 — VERIFIED (320k file, do NOT copy the 128k orig)

`~/workspace/ask-eve-patch-2026-12-02/client/assets/eve-greeting.mp3`:
ffprobe: 9.89 s, 320 kb/s, 44.1 kHz stereo. Copy to
`client/src/assets/audio/eve-greeting.mp3` (dir exists; 28 tracks already there).
Original 128k render preserved as `eve-greeting-128k-orig.mp3` in same folder.

## Target tree

All patch targets live in `~/workspace/ts-spaces/uss-nimitz-fury-dev-server/`:
`server/src/actions.ts` (405 lines), `server/src/privileged.ts` (45 lines),
`server/src/stories-data.ts` (StoryRecord has id/title/type/status/priority/
epic/parent/labels/description/source/created — all fields `eve-gateway.ts`
uses exist), `client/src/App.tsx` (2958 lines). `client/src/api.ts` is a
typeless proxy (`createActionClient<typeof Actions>()`) — no codegen, so the
new `speakEve` action and the new `askEve` request/response shapes reach the
client automatically at build. `client/src/globals.d.ts` already declares
`*.mp3`. `useRef` already imported in App.tsx line 1.

## Client anchors — ALL FIVE VERIFIED EXACT against the rebuilt App.tsx

No anchor mismatches. The Dec 2 rebuild polish pass (keyed `<main>`,
CSS-only) did NOT move any patched anchor.

- Edit 1: `const TOKEN_KEY = "nf-dev-session-token";` — line 75, exact.
  Eve state `const [eveThread, setEveThread] = useState<{ role: "captain" | "eve"; text: string }[]>([]);`
  — line 593, exact. Scroll effect `useEffect(() => { document.querySelectorAll<HTMLElement>("[data-eve-thread]")... }, [eveThread]);`
  — lines 777–781, exact.
- Edit 2: `stopSpeaking` + `speakReply` (speechSynthesis version) — lines
  604–640, exact, including the comment "Eve speaks her replies aloud in the
  browser's own voice". Asset import goes beside lines 7–11 image imports
  (same pattern as `data.ts` lines 5+ `./assets/audio/*.mp3` imports).
  `stopSpeaking` is also called from the sign-out effect (line ~787) and the
  voice toggle — the Audio-based replacement covers those.
- Edit 3: `askEveMut` — lines 641–650, exact (`mutationFn: async (prompt: string) => await api.askEve({ token: token ?? "", prompt })`
  and the onSuccess thread append).
- Edit 4: greeting placeholder — lines 887–896, exact ("Welcome to the bridge,
  Captain. I'm right here."). Chips block — lines 920–942, exact, from
  `{eveThread.length === 0 && (` + `<div className="mb-4 flex flex-wrap gap-2" aria-label="Ideas to ask Eve">`
  through the closing `)}` immediately before
  `<div className="mb-2 flex flex-wrap items-center gap-4">`. Delete the WHOLE
  conditional (patch README notes the dangling-opener bug caught in typecheck).
- Edit 5: message label span — line 900, exact
  (`{m.role === "captain" ? "Captain" : "Eve · First Officer"}`); message `<p>`
  closes with `{m.text}` then `</p>` (lines ~904–914).

## Server anchors — VERIFIED

- `privileged.ts`: `node:crypto` import present; `passcodeMatches` contract
  + handler present; `sha256Hex` helper sits between contracts and handlers.
  Fragment 1 goes after the crypto import; fragment 2 inside
  `definePrivilegedContracts` after `passcodeMatches`; fragment 3 constants +
  `gatewayText` above `definePrivilegedHandlers`, handlers inside it after
  `passcodeMatches`.
- `actions.ts`: `askEveResponse` (reply/wantsExternalSend/externalSummary)
  near top; `askEve` action uses `ctx.inference.complete` with the OLD prompt
  (long dark wavy hair + freckles, Uhura/Data/Scotty crew) — replace whole
  block per `actions-askEve.patch.md` Edit 2, add `speakEve`, add the
  `import { askEveViaGateways } from "./eve-gateway";` import.
- Drop-ins: copy `server/eve-prompt.ts` + `server/eve-gateway.ts` into
  `server/src/` unchanged. The build regenerates
  `server/.generated/privileged.contract.ts` from merged `privileged.ts`.

## Apply order (per patch README)

1. Drop-ins → `server/src/`. 2. Privileged fragments. 3. `actions.ts`
   (response schema → replace askEve + add speakEve → import).
   4. MP3 copy + all 5 App.tsx edits. 5. Rebuild via artifact.edit only.

## Verify after build (still owed — NOT done, patch not applied)

- `bun run typecheck` clean.
- Ask Eve once on dev: both gateways down tonight (OpenRouter free HTTP 429,
  PopRouter HTTP 402, zero free models — known, do NOT retry in a loop, do NOT
  name a paid model). Expected: plain-match record tier, labelled
  "from the ship's record". Do NOT fake a live answer.
- "Hear Eve" on the greeting plays the bundled MP3; thread persists across
  rooms (Bridge → TTS Room) and across reload. Zero console errors on pages
  touched. Also verify the privileged spawn seam explicitly (python3 gateway
  helpers + `tts` CLI in the host Bun process): on spawn failure
  `callEveGateway` returns ok:false and the engine degrades to plain-match —
  do NOT work around with a key in env/file/argument.

## Constraints restated

Dev only; no publish/share; no deletions; no Jira/Confluence writes; no
emails; no paid models; no keys in browser, env vars, files, or arguments.

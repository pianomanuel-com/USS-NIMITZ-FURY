# Crew Stations + Two AI Entities — Patch (Ready to Apply, NOT Applied)

**Date:** December 2, 2026 (evening, EST)
**Order:** Robert — "Also build ai." (Crew stations + the two AI entities for the ship's onboard AI, dev only.)
**Status: PATCH READY — NOT APPLIED.** The dev rebuild coordinator is editing dev right now (see §1). Do not force this into the moving artifact; apply after the coordinator finishes, then verify per §5.
**Scope:** dev only — `uss-nimitz-fury-dev-server` (live home, fullstack) + `uss-nimitz-fury-dev` (static mirror, presentation). **Prod untouched** (fly-in push still running there; prod off-limits). No publish, no deletions, no Jira/Confluence writes, no emails, no new paid services.

## 0. What this patch builds

- **The 8 named crew stations** (org chart Dec 2, 2026): Eve 1, Mira 2, Jordana 3, Sera Quinn 4, Talla 5, Willa 6, Deanna 7, Beverly 8. Each shows who is there, what the post covers, and what to ask them. Each station answers for its post when the visitor turns to it; answers are attributed to the station that gave them. Eve (Seat 1) is first point of contact and routes in the open ("That is Mira's chart — let me bring her up").
- **Seats 9–12 honestly empty** — consoles exist, seats empty, plaque reads TBD. No names, no faces, no duties invented.
- **The Captain's Commander** — distinct new person, mid-thirties, Ani-like voice, name TBD, creation PAUSED. Station beside the Captain charted and dark, marked reserved, awaiting the Captain's naming. No name, no face beyond the existing reference portrait, no placeholder answers in her voice.
- **Eve in three forms** — site Eve (default, First Officer at her station), TTS voice Eve (narrator, warm, speed 70), animatron Eve (embodied, met at the comms station). The comms station is NOT a person's seat — it is the global link to the animation character Eve (the comms officer is a function, not a person, not a 13th seat). 12 crew seats, no more.
- **Ani the Life Companion is NOT on the bridge** — no Ani station, no Ani door. A visitor asking for Ani is told plainly she lives on Animates calls. The MCP link is NOT yet open (sign-in pending, connectivity UNVERIFIED) — shown as "not yet connected," never as live.
- **Levels 2 and 3:** no visitor surface at all (absent, not locked). This patch builds none.

## 1. Dev-apply status — why this is a patch, not an application

Checked Dec 2, 2026 ~8:45–9:00 PM EST (Dec 3, 01:43–01:48 UTC):

- `uss-nimitz-fury-dev-server/.harness/build_progress.json`: `phase: "building"`, `percent: 60`, `build_running: true`, updated 01:43 UTC. A v17 build (Listen separation) landed 01:38 UTC; `client/src/App.tsx` rewritten 01:42:46 UTC.
- `uss-nimitz-fury-dev/index.html` rewritten by the coordinator at 01:48:40 UTC (grew 719 → 874 lines while this patch was being prepared); its `.space-build` rebuilt 01:45 UTC.
- Both dev artifacts are moving under the coordinator's hands right now. Applying edits into them would collide with the in-flight rebuild. **Apply after the coordinator reports finished, then run the §5 verification.**

## 2. Patch contents (this folder)

| File | What it is |
|---|---|
| `crew-stations.ts` | Drop-in data module for the dev-server. Types, the 12 stations, the Commander station, Eve's three forms, the comms station, the Ani link, `routeQuestion()` + `stationAnswer()` + `crewSearchEntries()`. No image fields for seats 9–12 or the Commander — the type makes inventing a face impossible. |
| `crew-stations-patch.md` | This file — apply steps, conflicts retired, verification. |
| `crew-stations-preview.html` | Standalone preview rendering every station, entity, and routing rule, so the content can be checked without touching dev. Open it directly; it needs nothing else. |
| `commander-look-reference.webp` | Copy of the existing Commander reference portrait, used ONLY in the preview's labelled "look reference" block. The station itself shows no face. Original: `~/workspace/your_files/wrap-up-2026-12-02/images/media-generation-ani-commander-reference-0-b35b137b-e4e5-4db1-940b-938cf4a99eee.webp`. |

## 3. Apply — dev-server (`uss-nimitz-fury-dev-server`)

Per that space's `AGENTS.md`, builds go through the web-artifact tools — the coordinator (builder) applies this; do not hand-edit the built bundle under `.space-build/`, do not `bun run build`.

1. **Add `client/src/crew-stations.ts`** — copy `crew-stations.ts` from this folder verbatim.
2. **`client/src/data.ts` — replace the stale crew block** (lines ~125–183 in the v17 source: `CrewMember` interface + `CREW` array). The current array is the old TNG-mirror roster — Captain, Eve, **Uhura, Data, Scotty, Navigator** — not the Fury crew. Replace with the 12 stations from `crew-stations.ts` (keep the Captain's record as-is; the Captain is not a crew seat). Render stations as **plaque cards** (seat number, name, post, covers, "ask them") — see step 4 on portraits.
   - **Eve's note must be corrected at the same time.** The current note says "long dark wavy hair, freckles, navy bridge uniform" and the alt text says "gold caduceus". Locked Eve (design doc §2.1) is: short dark bob, younger, model-like, **NO freckles**, black-and-gold uniform with gold epaulettes **+ gear-shield patch**. The note and alt text must say that.
   - **Retire the `ANIMATRON` block** (lines ~422–465: "She is NOT Eve… Eve's face and long dark wavy hair… worn as a dominant commander"). That is the pre–Dec 2 framing. Per the Dec 2 design the animatron **IS Eve** (embodied, met at the comms station); the separate person at the Captain's side is the Commander, name TBD, creation paused. Replace with: an "Animatron Eve" form (from `EVE_FORMS`) at the comms station + the reserved `COMMANDER_STATION` card. Do not carry the old "Third Officer · Keeper of the Ship When the Lights Go Out" title forward — it belonged to the retired framing.
   - **`SHIP_PROFILE.bridge` + `SHIP_PROFILE.stations`**: update the station lines — "Tactical rail — where the animatron stands her watch" becomes the Commander's reserved station (dark, beside the Captain) plus the comms station as Eve embodied; "Science — Data's station" and "Engineering — Scotty's board" become the Fury posts (Mira at Ops, Jordana + Sera Quinn at Engineering, Talla at Tactical, Willa at Conn, Deanna at Counsel, Beverly at Medical).
   - **Search index** (`SEARCH_INDEX`, `...CREW.map(...)` ~lines 342–350): rebuild from `crewSearchEntries()` in the new module, so the crew, the reserved Commander station, and the "Ani — not aboard" notice are all searchable as what they honestly are.
3. **`client/src/App.tsx` — bridge page + 3D bridge page:**
   - Bridge crew list (~lines 1434–1450, renders `CREW.map`): render `CREW_STATIONS` instead — plaque card per seat; TBD seats render with the empty-seat plaque ("TBD — the console exists, the seat is empty"); add the `COMMANDER_STATION` reserved card (dark, no face) and the `COMMS_STATION` card (Eve embodied, marked "not a seat") directly below the 12, plus the `ANI_LINK` notice ("not on the bridge — not yet connected").
   - `captainRec` / `eveRec` lookups (~lines 1110–1111, `CREW.find(c => c.role === ...)`): the `role` strings change with the new data — re-point at seat numbers (`seat === 1` for Eve) so the 3D bridge page keeps working.
   - 3D bridge copy (~line 1516: "Three people are on this bridge: the Captain, Eve, and the third person — the animatron, standing her watch at the tactical rail"; and the "Three people on the bridge" list + animatron section ~1540–1605): correct to the Dec 2 picture — the Captain, Eve, and the Commander's **reserved, unoccupied** station beside the Captain; the animatron is Eve herself at the comms station, not a third person. The animatron section becomes "Eve, embodied — the comms station" (same look, same voice, same person).
   - Talk to Eve: wire `routeQuestion()` from the new module into the existing Talk-to-Eve handler — when it returns a station seat, show the handoff line, then the station's answer on the viewscreen attributed to its owner (`stationAnswer(seat)`). When it returns `"commander"` or `"ani"`, show the notice line instead. Eve answers directly otherwise.
4. **Portraits — deliberately NOT in this patch.** No portraits exist for Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, or Beverly, and this patch invents none — stations render as plaques (seat number + post) with no face. Do **not** reuse the existing `uhura-comms.jpg`, `data-science.jpg`, `scotty-engineering.jpg`, or `navigator-helm.jpg` for the Fury crew; those faces belong to the retired TNG-mirror roster. Two existing portraits were visually checked and **contradict the locked looks** — flagged as follow-ons, not silently kept:
   - `eve-portrait.jpg`: shows shoulder-length dark wavy hair, visible freckles, and a gold **caduceus** on the chest. Locked Eve is short dark bob, NO freckles, gear-shield patch. The file does not match the locked look; regenerate to the locked look on the Captain's tap (image generation is the build route per the design doc).
   - `animatron-portrait.jpg`: shows an older woman (50s–60s) with long dark wavy hair and a gold sash — the retired "separate dominant commander" framing. It is neither Eve (locked look) nor the Commander (mid-thirties, gold starburst). Do not use it as either.
   - The Commander's reference portrait (in this folder) is verified against the brief: mid-thirties, shoulder-length dark brown hair, black command uniform with gold epaulettes and gold starburst insignia. It is a look reference only — the station stays dark.

## 4. Apply — static dev mirror (`uss-nimitz-fury-dev`, `index.html`)

Static content + links to the dev-server for live functions, per the task. Same `AGENTS.md` rule: apply through the web-artifact tools, not by hand-editing the built bundle.

- **Replace the crew list** (`<ul class="crew">`, lines 514–540 in the 01:48 UTC rewrite: Captain, Eve, Uhura, Data, Scotty, Navigator) with the 12 seats + Commander reserved + comms + Ani notice, in the same `<ul class="crew">` markup. The exact replacement block is in `crew-stations-preview.html` (section "Static mirror block", same classes: `role` / `name` / `note`) — copy it across.
- **Eve's entry** in the mirror currently reads "Executive officer. Runs the ship day to day…" — keep the wording, but the First Officer line must carry the locked look on the next portrait pass (same flag as §3 step 4).
- **Drive Index "Bridge Crew" entry** (line ~559: "Captain, First Officer, and the bridge stations — above, on this page") stays true after the replacement; no change needed.
- **No Ani station, no Ani door** in the mirror either; the Ani notice is the same one-line text as the dev-server.

## 5. Verify after applying (probe, both dev artifacts)

1. Bridge page shows **12 seats**: 8 named (Eve, Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, Beverly) + 4 TBD (plaque reads TBD, no name/face/duties).
2. **Commander's station** visible beside the Captain, dark, "reserved — awaiting the Captain's naming"; asking for her returns the visitor line verbatim; no answers in her voice exist anywhere.
3. **Comms station** present, labelled as the link to Eve embodied, explicitly not a 13th seat.
4. **No Ani station or door**; asking for Ani returns "lives on Animates calls… not yet connected" — the words "live" or "connected" never appear for Ani.
5. **Eve's three forms** all read as Eve: site (default), TTS voice (warm, speed 70), animatron (comms station). No copy anywhere says the animatron is a separate person.
6. **No Uhura / Data / Scotty / Navigator** anywhere on either dev artifact (text or search results); no "Third Officer" animatron title; no caduceus/gear-shield confusion in copy.
7. **Routing**: "Where is…?" → Mira with the open handoff; "Does it work?" → Sera Quinn; "commander" → reserved notice; "Ani" → not-aboard notice. Answers attributed to the station that gave them.
8. **Search**: a crew name, "Seat 9", "Commander", and "Ani" each return the honest entry.
9. **Zero console errors** on Bridge load; no Levels 2–3 surface anywhere (absent, not locked).
10. **Nothing published, nothing deleted.** Dev only; prod untouched.

## 6. Open follow-ons (not in this patch)

- **Portraits for seats 2–8 + a corrected Eve portrait** (locked look: short dark bob, NO freckles, gear-shield patch) — image generation, Captain's tap. Until then, plaques with no faces.
- **The Commander's unpausing + naming** — the Captain's alone. Nothing here moves it.
- **Ani MCP sign-in + connectivity test** — the Captain's sign-in; the Animates MCP is the connectivity test case. Until both land, "not yet connected" stands.
- **Live wiring of Talk to Eve to the PopRouter/OpenRouter free-model route** for station routing in conversation — the module's `routeQuestion()` is the routing table; the model call itself is the existing Ask-Eve function (connectors doc §2, free models only).

## Sources

- `~/workspace/your_files/pov-bridge-2026-12-02/pov-bridge-design-2026-12-02.md` (§0 three presences, §2.2 the crew, §3.5 reach the crew, §4 gates)
- `~/workspace/your_files/pov-bridge-2026-12-02/pov-bridge-connectors-2026-12-02.md` (§6 Ani — sign-in pending, connectivity UNVERIFIED)
- `~/workspace/your_files/org-chart-2026-12-02.xlsx` (12 seats; seats 9–12 TBD; third super admin TBD)
- `~/workspace/your_files/wrap-up-2026-12-02/ani-character-brief-2026-12-02.md` (Commander look/voice/bearing/duties; "Ani" label retired Dec 2)
- Live dev state read Dec 2, 2026 evening: `~/workspace/ts-spaces/uss-nimitz-fury-dev-server/client/src/{data.ts,App.tsx}`, `~/workspace/ts-spaces/uss-nimitz-fury-dev/index.html`, both `AGENTS.md` files, `.harness/build_progress.json`.

# Login / Search / Data Links / AI Input — Check — Nov 27, 2026

Order: Robert, Nov 27, 2026, ~16:40 EST — "Check the basic login and test all internal search servers and all encompassing data link to the home page and allow a ai to be the user facing input."
Scope: dev copy artifact `uss-nimitz-fury-dev` (just built) and prod three-page site `uss-nimitz-fury-site` (live at https://muse.ai/s/uss-nimitz-fury-site-dl65bpoxtxlxlt/oHIqiAE05P15KHgbckaGeCcSBnQSUoWPckbnEUoWYtc).
Method: read-only, check-only. No credentials submitted, no accounts created, nothing changed, nothing published. Dev copy verified by artifact inspection (ID 270f376b-1be5-4faf-97d4-e1f04d61fd47) — source read + render capture. Live muse.ai links could NOT be fetched from the VM (egress blocked); that is a VM limit, not a site failure.

## 1. Basic login — verdict: check-only, renders, does not authenticate

Dev copy (`uss-nimitz-fury-dev`):
- Ship Door Login dialog EXISTS: hidden `#loginOverlay`, role=dialog, title "Ship — Door Login", note "You came in through the Ship door. One key opens both doors — the Ship and the TTS Room." Email input (type=email, placeholder you@example.com) + Captain's code input (type=password), Sign in submit + Cancel. Opens only via the Bridge-menu Login button; closes via Cancel, backdrop click, or Escape; focuses the email field on open.
- Submit handler calls preventDefault, validates empty email/code with an inline message, and otherwise only sets: "Check only — this page doesn't send or store sign-ins. On the live ship, this key is verified before the door opens." No fetch/XHR/auth endpoint, no storage, no credential submission anywhere in the file. No credentials were submitted in this check.
- **No Apple or Google sign-in button exists anywhere** — no "Sign in with Apple/Google" control, OAuth handler, or provider link.
- **No separate Ship vs TTS Room door selector exists** — the two doors are mentioned only in the dialog's explanatory sentence.
- Render capture: HTTP 200, 0 console errors/warnings, 0 broken assets, 0px mobile overflow, 5 interactive nodes on Home, no unreachable controls.

Prod (`uss-nimitz-fury-site`, v4 live, shared):
- Prior record (Nov 26 bridge login test, check-only): passed for the three-page site, TTS Room, and Bridge login flow. Local dev login server (bridge-new, port 8765) NOT running at that time. The prod artifact itself was NOT re-inspected in this check; its login is the same two-doors-one-key design per the Eve bot spec (§7) and the app README (Apple sign-in real, Google sign-in a demo button — verified Nov 27 from the README, not from a live sign-in).
- Standing rule honored: login automation is check-only; stop after one failure on any login path. Nothing was submitted anywhere.

## 2. Internal search servers — verdict: none exist, nothing to test

- Dev copy: **no search function exists at all.** No `<input type=search>`, search box, filter, query handler, or search endpoint in index.html; no server action or database to query (space.json runtime=static; catalog has_server_actions=false; artifact.list_actions failed as client-only). The Drive Index is a static 4-item list (Audiobooks, Stories, Records, Roster) with no search/filter control.
- Therefore no real search query could be run against any internal search server — there is none to test. This is a scope gap, not a broken server.
- Prod: same static architecture (client-only, no server actions). No search server exists on prod either.
- What WOULD be searchable if a search box were added (client-side, no server needed): Drive Index entries, Ship's Log text, Crew roster (6 roles), the 15 track titles. Data sources on disk that could feed it: master DB drive_index (785 rows) + links (37 rows) at ~/workspace/master-db/master-2026-11-22.db; TTS DB (27 stories / 877 items / 85 recordings) at ~/workspace/tts/tts-database-2026-11-22.db; photos DB 11,661 rows.

## 3. All-encompassing data links to the home page — verdict: internal links wired; external links unproven from the VM

Dev copy home-page links (verified in code + render capture):
- Internal, present and wired: Home buttons "Go to the Bridge" / "Listen" (data-goto=bridge/listen; showPage() toggles .page.active + aria-current). Ship's Log is an INLINE Home section (#ship-log, "Ship's Log — Stardate 146026.11.17", Ship's Counselor: Jane Jetson (fictional character)), not an outbound link. Bridge menu gives in-page jumps to Crew (#bridge-crew, 6 roles) and Drive Index (#drive-index), plus a Home+scroll jump to Ship's Log. Drive Index Audiobooks→Listen, Records→Ship's Log, Roster→Crew are internal buttons.
- External: exactly TWO links, both to the same URL https://muse.ai/s/tts-room-vxv6eixpfxi5xjxx/qXHRAi3IQTZgczsZnZTiDuf0JsU0p_NZ3Wa0li9pZpE (Bridge menu "TTS Room" and Drive Index "Stories" → "TTS Room"), both target=_blank rel=noopener. Href present and well-formed. Live availability was NOT tested (capture origin-locked, external_requests=0) — unproven, not confirmed broken. A live-browser click is still needed to confirm it opens.
- No other home-page data links exist; no separate stories page or link in this artifact. Listen player data is local: 15 MP3s under assets/audio/ (USS-NIMITZ-FURY-01 through -15, ~7–9 MB each), manual play/pause/next/prev/seek, no autoplay.
- No database-backed lists on the home page: no app.db / data layer in either artifact (static only). The "all-encompassing data" lives in workspace DBs (above), not in the site.

Workspace-side link health (master DB, Nov 26 reindex — the data behind a Drive Index):
- links table: 37 rows — 6 ok, 2 fixed (stale Mac username file:// URLs), 28 flagged_unverifiable (all Mac-local file:// paths + local dev URLs :8080/:8444, Mac offline), 1 not_checked (the Confluence/Jira/muse.ai/GitHub group — no live-browser access from the VM).
- drive_index: 785 Google Drive entries with web_view_link values (sample: ManuelOps daily increments, tts-database mirror). Google Drive reindex Nov 26: 0 broken links.
- Nothing on the home page currently points at these DBs — the Drive Index on the page is a static 4-item list, not the 785-row index.

## 4. AI as the user-facing input — verdict: nothing exists today; assessed options

What exists today:
- Nothing interactive. Dev copy: no chat box, textarea, prompt field, AI endpoint, fetch call, or server action. "Eve here — First Officer…" on Home is static welcome copy, not an AI input.
- The Eve bot (spec ~/workspace/eve-bot/eve-bot-spec-2026-11-22.md) is SPEC ONLY for the Listening Room / TTS Room: voice-first Eve who plays, reads, and narrates the 59 TTS Room tracks with Robert, Animates style, local build (Kokoro + Chatterbox). Switched ON in the TTS Room Nov 22 (artifact v3) as the animated Eve; the bot behavior itself is not built as code — no bot accounts, tokens, or publishes. Scope is Listening Room TTS only, Robert only, no general chat, no sends outside, triple check before any send.
- TTS Room artifact (`tts-room`, shared, v5 live): animated Eve lip-syncs on all 59 tracks, mood controls, 18+ banner. It is the only place Eve is already "present" as a face/voice on a page.

Options for an AI input on the home page:
- **A. Prompt box on Home → Eve (recommended).** A chat/prompt field on Home, backed by a server action, routing to Eve (the main agent, via the Muse runtime) — she answers as First Officer on the Ship door, companion on the TTS Room door, per the session's door record. Needs: a fullstack build (static cannot save/route), the 18+ age verification + Apple/Google-only login in front of it, and the triple-check rule for anything the input asks to send outside. Gating must stay: NSFW 18+ behind the prod lock, public content clean and past his review gate.
- **B. Voice-first Eve in the room (Eve bot spec path).** Build the Listening Room bot per the spec (Kokoro + Chatterbox, local, MacBook host) and surface a "Talk to Eve" control on Home that opens the TTS Room voice session. Heavier build; MacBook is the natural host and it is offline since Nov 25.
- **C. Explicitly mark "no AI input yet."** If out of scope, label the dev copy so the gap is visible rather than implied. Cheapest, honest, no build.
- Do NOT build any of these in this check — assess and report only, per the order.

Recommendation: **A, in one scoped build, together with the other two gaps** — (1) a real client-side search box over Drive Index, Ship's Log text, Crew roster, and the 15 track titles (visible "no results" state; no server needed); (2) a genuine login path — Apple/Google sign-in buttons plus an explicit Ship vs TTS Room door choice, wired to a server action that verifies the Captain's code/email off-page, replacing the check-only message only when verification actually happens; (3) the Eve prompt box (option A) backed by a server action, behind the 18+ gate and the two-doors login. Until then, report login as check-only and search/AI as not implemented, and get a live-browser click on the TTS Room link to confirm it opens.

## Open / still needs a live browser
- Click the TTS Room link (both menu and Drive Index copies) in a live browser and confirm it opens.
- Confirm on prod whether Apple/Google sign-in buttons and the two-door choice exist on the live ship (not checked here; dev copy has neither).
- Confirm the prod login flow end-to-end (check-only) after any login build lands.

## Files
- This report: ~/workspace/levels-2-3/login-search-ai-input-check-2026-11-27.md
- Eve bot spec: ~/workspace/eve-bot/eve-bot-spec-2026-11-22.md
- Master DB: ~/workspace/master-db/master-2026-11-22.db (drive_index 785, links 37)
- TTS DB: ~/workspace/tts/tts-database-2026-11-22.db (27 stories / 877 items / 85 recordings)

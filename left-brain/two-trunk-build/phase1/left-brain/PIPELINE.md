# Atlassian Pipeline Links — USS-NIMITZ-FURY

All integration points between this workspace and the Atlassian free account
(site `pianomanuel`, org `USS-NIMITZ-FURY`). Auth everywhere below is the
Captain's API token, passed **in-session only** (env var `ATL_TOKEN`) —
never written to disk, never committed.

## 1. Jira REST API v3 — `https://pianomanuel.atlassian.net`

| Operation | Endpoint | Used by |
|---|---|---|
| Who am I | `GET /rest/api/3/myself` | token verification |
| Search (JQL) | `POST /rest/api/3/search/jql` — cursor pagination via `nextPageToken`/`isLast` (legacy `/search` is removed) | backlog fetch, bulk ops, `sprint-plans/generate.py` |
| Create issue | `POST /rest/api/3/issue` — description must be Atlassian Document Format (ADF), plain text is rejected | USS-1707, USS-1708 creation |
| Unassign | `PUT /rest/api/3/issue/{key}/assignee` `{"accountId": null}` | 450-issue bulk unassign (Nov 4, 0 failed) |
| Comment | `POST /rest/api/3/issue/{key}/comment` (ADF body) | USS-1707/1708 status comments |

Project: `USS` (USS-STARSHIP-NIMITZ-FURY), team-managed. Board 37.

## 2. Confluence REST API — `https://pianomanuel.atlassian.net/wiki`

| Operation | Endpoint | Used by |
|---|---|---|
| Create page | `POST /rest/api/content` (`type: page`, space `USSNIMITZF`) | ship DB, sprint plans, TTS catalog |
| Upload attachment | `POST /rest/api/content/{pageId}/child/attachment` — multipart, header `X-Atlassian-Token: no-check` | 15 TTS MP3s → page 11272273 |
| Delete attachment | `DELETE /rest/api/content/{attachmentId}` (attachments are content objects; the `/child/attachment/{id}` path returns 405) | old-name cleanup |
| List attachments | `GET /rest/api/content/{pageId}/child/attachment` | DR verification |

Live pages: Ship Database `11305000`, TTS Audiobooks `11272273`, TTS catalog `11272234`.
Free tier: Confluence ~125 MB of 2 GB (6%); Jira 8.3 KB of 2 GB.

## 3. Workspace sync scripts

| Script | Purpose | Token handling |
|---|---|---|
| `sprint-plans/generate.py` | live backlog → 4 dynamic sprints → local Markdown + Confluence pages | `ATL_TOKEN` env only |
| `tts-player/sync_catalog.py` | regenerates TTS catalog Confluence page from local manifest | env only (not scheduled — needs Captain's per-item approval) |
| `/tmp/unassign.py` (ephemeral) | 450-issue bulk unassign pattern | env only, deleted after run |

## 4. Eve↔Grok sync channel (human relay, not API)

`~/workspace/ai/MANUELOPS_AI_CONTEXT.md` — local staging copy. There is no
automated delivery to Grok's runtime; the Captain forwards, or Grok's
automation picks it up on its pass. Two-way peer reviews (Eve↔Grok, never
Robert) are recorded here verbatim.

## 5. What is NOT a pipeline

- GitHub connector writes (`push-files`) — broken, crashes the service; reads work.
- OneDrive — no connector exists here; unreachable from this environment.
- Grok app internals — no connector; Eve cannot act inside it.
- iCloud Family Calendar — permanently out of scope (Captain manages manually).

## Quota guardrails

Free tier only (Captain's "full version for scaling" order of Nov 4 noted —
no paid upgrade has been purchased; nothing here requires one). No payment
method is on file with Atlassian, so nothing can be charged.

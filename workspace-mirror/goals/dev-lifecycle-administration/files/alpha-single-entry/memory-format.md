# Memory-entry format — "one memory at a time"

Version v1 · 2026-09-16
Purpose: every memory in Robert's life archive is recorded the same way, so the archive stays trustworthy as it grows. One entry = one memory. Never bulk-create, never invent.

## Schema

| Field | Required | Description |
|---|---|---|
| `id` | yes | Stable unique id, e.g. `mem-2026-09-16-001`. Never reused. |
| `date` | yes | The date the memory is *about*, ISO `YYYY-MM-DD`. |
| `date_precision` | yes | One of: `exact` · `month` · `year` · `approximate`. Be honest when unsure. |
| `title` | yes | Short human title, ≤ 80 chars. |
| `summary` | yes | 2–5 sentences, plain words. What happened / what it is, and why it matters. |
| `source` | yes | Where this came from: `robert` (his own words/materials), `public-web` (URL), `project-record` (our own verified work), etc. |
| `source_url` | if any | The URL, or `n/a`. |
| `confidence` | yes | One of: `verified` (checked against a source) · `robert-stated` (his word, not independently checked) · `uncertain` (flagged, needs review). |
| `visibility` | yes | One of: `public` (ok on the site) · `private` (archive only, never publish). Default `private` until Robert says otherwise. |
| `tags` | no | Lowercase keywords, e.g. `music`, `gloria-2201`, `site`, `family` (family-tagged entries stay private). |
| `added_by` | yes | Who recorded it (`eve`, `robert`, …). |
| `added_at` | yes | ISO timestamp of when the entry was written. |

### Rules
- `visibility` defaults to `private`. Nothing goes public without Robert's explicit say-so.
- `confidence: uncertain` entries are allowed in the archive but must say what would resolve them.
- Family, health, financial, and location details are `private` by policy, even if found publicly.
- If two sources conflict, record both in `summary` and set `confidence: uncertain`.

## Example entries (built ONLY from verified research / project facts — nothing invented)

### Example 1
- `id`: mem-2026-09-16-001
- `date`: 2026-09-16 · `date_precision`: exact
- `title`: Public-footprint check — "Piano Manuel" has no public web presence yet
- `summary`: A public web and social search on 2026-09-16 found no artist page, bio, press, or official site for a pianist operating as "Piano Manuel". The brand's public footprint is effectively zero, which means the alpha site will be its first public presence.
- `source`: project-record · `source_url`: n/a
- `confidence`: verified · `visibility`: private · `tags`: site, research
- `added_by`: eve · `added_at`: 2026-09-16T02:00:00-04:00

### Example 2
- `id`: mem-2026-09-16-002
- `date`: 2026-09-16 · `date_precision`: exact
- `title`: "Gloria 2201" has no public project footprint
- `summary`: A quoted public search for "Gloria 2201" on 2026-09-16 returned only unrelated generic "Gloria" choral works (Rutter, Vivaldi, Schubert). Nothing public ties the title to Robert Manuel, so every public claim about the work must come from Robert himself.
- `source`: project-record · `source_url`: n/a
- `confidence`: verified · `visibility`: private · `tags`: music, gloria-2201, research
- `added_by`: eve · `added_at`: 2026-09-16T02:00:00-04:00

### Example 3
- `id`: mem-2026-09-16-003
- `date`: 2026-09-16 · `date_precision`: exact
- `title`: pianomanuel.com not publicly reachable
- `summary`: A direct fetch of pianomanuel.com on 2026-09-16 failed (page could not be retrieved). This matches the known retired public deployment, but the domain's registration status was not verified — that part stays uncertain.
- `source`: project-record · `source_url`: n/a
- `confidence`: verified (fetch failure) / uncertain (domain status) · `visibility`: private · `tags`: site, research
- `added_by`: eve · `added_at`: 2026-09-16T02:00:00-04:00

### Example 4
- `id`: mem-2026-09-16-004
- `date`: 2026-09-16 · `date_precision`: exact
- `title`: Alpha blueprint for the single-entry site completed
- `summary`: The overnight blueprint for pianomanuel.com as a single point of entry was completed: one welcoming page with music, about + memory stream, high-level workshop note, and contact. Build order and content rules defined; no code written yet.
- `source`: project-record · `source_url`: n/a
- `confidence`: verified · `visibility`: private · `tags`: site, alpha
- `added_by`: eve · `added_at`: 2026-09-16T02:00:00-04:00

### Example 5 (a must-stay-private pattern)
- `id`: mem-2026-09-16-005
- `date`: 2018-06-15 · `date_precision`: exact
- `title`: Public obituary found for a same-named relative — family details excluded
- `summary`: A public obituary (legacy.com via The Herald, 2018) exists for J. Robert Manuel, III — a relative sharing the family name, not Robert himself. All names, places, and family details from it are excluded from the archive by privacy policy. Recorded here only as a guard against confusing the two identities.
- `source`: public-web · `source_url`: https://www.legacy.com/us/obituaries/heraldonline/name/joseph-manuel-obituary?id=10867328&fhid=10177
- `confidence`: verified (that the page exists) · `visibility`: private (permanently — never publish) · `tags`: identity-guard
- `added_by`: eve · `added_at`: 2026-09-16T02:00:00-04:00

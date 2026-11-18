# Ship Naming Structure — the Common Pattern (v1)

*Ordered by the Captain, Oct 20, 2026: "upload and organize my files to a
common naming structure within the ship." This document defines the pattern.
The first full application is the copy tree built from
`~/workspace/your_files/` into `01-TTS/` and `02-Main-Hold/Files/` — copies
only; every original stays exactly where it was. The reversible ledger for
that build is [RENAME-MAP.csv](RENAME-MAP.csv).*

## The pattern

```
<area>-<subject>-v<version>-<YYYY-MM-DD>.<ext>
```

All lowercase, words joined by single hyphens (kebab). No spaces, no
underscores, no capitals, no parentheses — a name that survives any
filesystem, any cloud, and any sync tool unchanged.

### The slots

| Slot | Rule |
|---|---|
| `area` | One of the fixed area tokens below. It says which hold the file lives in, so the name alone routes the file. |
| `subject` | What the file *is*, slugified from its original name: lowercase, every run of non-`a-z0-9` characters collapsed to one hyphen, leading/trailing hyphens stripped. Embedded dates and version markers are removed from the subject — they have their own slots. Generic names (`index`, `readme`, `list`) take their parent folder as a subject prefix so they stay meaningful. |
| `version` | `v1`, `v2`, … Starts at `v1`. A revision of the same deliverable takes the **next** number and sits beside the old one — never on top of it. |
| `date` | The file's date, `YYYY-MM-DD`. A date embedded in the original name wins; otherwise the file's own modification date. |
| `ext` | The original extension, lowercased (`.docx`, `.pdf`, `.mp3` …). |

### Area tokens

| Token | Home | Holds |
|---|---|---|
| `tts` | `01-TTS/` (subfolders `Audio/`, `Scripts/`, `Docs/`, `Packages/`) | All TTS work: renders, scripts, tag docs, TTS packages. All TTS output carries the NSFW 18+ label; private only. |
| `letters` | `02-Main-Hold/Files/Letters/` | Letters, letter drafts, dictations for letters, email drafts |
| `resume` | `02-Main-Hold/Files/Resume/` | Résumés in every form, the job portfolio / job pitch |
| `release-book` | `02-Main-Hold/Files/Release-Book/` | Release-book chapters, release reports and release-event pages |
| `media` | `02-Main-Hold/Files/Media/` | Audio, video, and images that are not TTS |
| `packages` | `02-Main-Hold/Files/Packages/` | Archives and packages (`.zip`, packaged documents) |
| `misc` | `02-Main-Hold/Files/Misc/` | Everything else: ship app pages, reports, plans, spreadsheets, notes |

## The versioning rule (binding — Captain's rule, Oct 20, 2026; PMC-834)

- **Dated, numbered versions — no silent overwrites.** If a target name
  already exists in the tree, the new copy takes the next version number.
  An existing file in the tree is never replaced.
- **Attributable.** Every renamed copy is recorded in `RENAME-MAP.csv`
  with its original path and the copy's SHA-256, so any name can be traced
  to the hands and the moment that produced it.
- **Reversible.** The map runs both ways: original path → new path →
  checksum. Deleting the copy tree restores the ship to exactly its prior
  state, because originals are never moved, renamed, or deleted by an
  organizing pass.
- Archives keep the house pattern `name-YYYY-MM-DDTHHMMZ.tar[.gz].enc`.

## Mapping rules (applied in order)

1. **TTS first.** Anything under the old `tts/` tree, plus the loose
   Surrender Hours / Floor 13 TTS pieces, goes to `01-TTS/` — never to the
   Main Hold.
2. **Folder rules.** A file keeps the area of the deliverable family it
   belongs to: résumé folders → `resume`; the doctor sponsor letter and
   letter folders → `letters`; the praise-video production → `media`.
3. **Name rules.** Names containing *letter* / *dictation* / *email-draft*
   → `letters`; *release-book* / *release-report* / *release-event* →
   `release-book`; audio/video/image files → `media`; `.zip` archives and
   packaged documents → `packages`.
4. **Default.** Anything unmatched → `misc`.
5. **Build internals are not cargo.** Artifact-builder machinery — `.src/`
   trees (build scripts, outlines, page-render validation images,
   render reports), `.thumbnails/`, `__pycache__/`, and empty sidecar
   files — is inventoried but **not copied**; it stays with its original
   and is listed as skipped in the build report.

## Worked examples (from the real Oct 20, 2026 inventory)

| Original | New name | Why |
|---|---|---|
| `your_files/letter-to-josh-roach-refined-2026-10-20.md` | `Letters/letters-letter-to-josh-roach-refined-v1-2026-10-20.md` | Name rule: letter. Embedded date 2026-10-20 moves to the date slot; "refined" stays in the subject — it is state, not version. |
| `your_files/resume/Joseph Robert Manuel IV - Combined Resume - PROTECTED.docx` | `Resume/resume-joseph-robert-manuel-iv-combined-resume-protected-v1-2026-10-20.docx` | Folder rule: résumé family. Spaces and capitals slugify away; "protected" is content and stays. No embedded date, so the file's own date (Oct 20) fills the slot. |
| `your_files/release-book-chapter-2026-10-20.txt` | `Release-Book/release-book-release-book-chapter-v1-2026-10-20.txt` | Name rule: release-book. The area token repeats the subject's first words — the pattern is mechanical on purpose, so any file routes by its name alone. |
| `your_files/tts/audio/the-green-room-eve-robert.mp3` | `01-TTS/Audio/tts-the-green-room-eve-robert-v1-2026-10-16.mp3` | TTS rule beats the media rule: TTS audio never lands in the Main Hold. No embedded date → file date 2026-10-16. |
| `your_files/artifacts-backup-2026-10-11.zip` | `Packages/packages-artifacts-backup-v1-2026-10-11.zip` | Name rule: archive → packages. Embedded date kept. |
| `your_files/robert-praise-video/robert-praise-video.mp4` | `Media/media-robert-praise-video-v1-2026-09-19.mp4` | Folder rule: the video production and all its assets travel together under `media`. |
| `your_files/floor-13-surrender-room.zip` | `01-TTS/Packages/tts-floor-13-surrender-room-v1-2026-10-11.zip` | An archive — but it is a TTS package (the Surrender Room), so Rule 1 wins over Rule 3. |

## Status

- [x] Pattern defined (this document, v1, Oct 20, 2026).
- [x] First build applied to the full `your_files/` inventory — see
  `RENAME-MAP.csv` for the per-file ledger.
- [ ] Captain's review of the area assignments and any name he wants
  re-slugged; corrections ship as a `RENAME-MAP` v2, never as silent edits.

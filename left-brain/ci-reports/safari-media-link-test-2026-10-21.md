# Safari Media Link Test — 2026-10-21

Read-only audit. Every `<audio>`, `<video>`, `<source>` element and every `src`/`href` pointing to a media file (.mp3 .m4a .mp4 .mov .webm .wav .ogg) was enumerated in: `bridge-site/`, `bridge-site-preview/`, `private-room/`, `private-room-mac/`, `ship-site/` (12 pages, zero media refs), and all staged trees under `consolidation/stage/`. Each target was resolved from its page, checked for existence, and probed with ffprobe. Safari standard applied: video = H.264 + AAC in .mp4/.mov; audio = MP3 or AAC/M4A; WebM/Ogg/Vorbis/Opus = fail. No local HTTP server was reachable (ports 8444/8445/8000/8080 all down), so file-based verification is the baseline; no remote (http/https) media links were found in scope.

## Summary

- **Media links tested: 97** across **21 pages**
- **PLAYS in Safari: 71**
- **FAILS: 26** — 22 point to files that don't exist at the resolved path; 4 point to files Safari can't decode

### Every failure, grouped

1. **private-room-mac/read-and-listen.html — 5 dead audio tags.** `audio/surrender-hours-vol2-night-watch.mp3`, `vol3-threshold`, `vol4-long-undoing`, `vol5-keeping`, `vol6-the-return` all resolve to a `private-room-mac/audio/` folder that does not exist. The same five MP3s exist and play from `../private-books-5/` — the other three room pages (private-room/room.html, private-room/read-and-listen.html, private-room-mac/room.html) already point there and pass. Today's P1 fix covered the room.html pages; this read-and-listen sibling in private-room-mac was not repointed.
2. **bridge-site/index.html + bridge-site-preview/index.html — `../fly-like-an-eagle.mp4` (VP9).** The file exists (5,251,918 B) but its video stream is VP9 inside an .mp4 container. Safari does not play VP9-in-MP4. Fails on both pages.
3. **bridge-site/index.html + bridge-site-preview/index.html — `../user/files/7954B5C7-….mp4` (HEVC).** File exists (3,167,218 B), audio is AAC, but video is HEVC, not H.264 — fails the audit's Safari standard. Nuance: current Safari on Apple hardware does play HEVC-in-MP4 natively, so this one will likely open on Robert's own Mac/iPad; it is not portable to older/other browsers the way H.264 is.
4. **Staged listen/sim pages — Phoenix_Flare pair never staged (14 refs).** `listen.html` → `Phoenix_Flare_commish_eve.mp3` and `sim.html` → `Phoenix_Flare_Storyline_StaticSim.mp4` are missing in every staged copy: consolidation/stage/TTS, css-surrender-backup, css-surrender-mirror, uss-surrender (+ book/listen.html), USS_STARSHIP-NIMITZ-FURY (+ book/listen.html), pianomanuel.github.io/uss-surrender. Both files DO exist in the workspace — the MP3 (250,368 B, MP3 codec) in `.jarvis/mac-archive-pull/…/Audio & Music/` and the MP4 (364,317 B, H.264+AAC) in `imports/cloud-sweep-2026-10-19/gdrive/` — they were simply never copied next to the staged pages. If staged, both would play in Safari.
5. **pianomanuel.github.io/uss-surrender/private-listen/index.html — `Surrender_Hours_Audiobook.mp3` missing.** No file by that name exists anywhere in the workspace.

## Ani deliverables (today)

| File | Exists | Size | Video | Audio | Verdict |
|---|---|---|---|---|---|
| `ani-come-alive-voiced.mp4` | yes | 4.3 MB | h264 | aac | **PLAYS** — H.264+AAC in .mp4 |
| `media-generation-ani-come-alive-0-8998a110-803d-4ffa-afbd-5bfca21c7326.mp4` | yes | 4.3 MB | h264 | aac | **PLAYS** — H.264+AAC in .mp4 |

## Per-page results

### `bridge-site/index.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `../social/tiktok-clip-latest-reel.mp4` | `social/tiktok-clip-latest-reel.mp4` | yes | 6.2 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../fly-like-an-eagle.mp4` | `fly-like-an-eagle.mp4` | yes | 5.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / vp9/aac | **FAILS** — video codec vp9 — Safari standard for this audit is H.264 |
| `../your_files/robert-praise-video/robert-praise-video.mp4` | `your_files/robert-praise-video/robert-praise-video.mp4` | yes | 14.7 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../your_files/robert-praise-video/assets/seg-5.mp4` | `your_files/robert-praise-video/assets/seg-5.mp4` | yes | 2.8 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../your_files/robert-praise-video/assets/seg-4.mp4` | `your_files/robert-praise-video/assets/seg-4.mp4` | yes | 2.3 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../your_files/robert-praise-video/assets/seg-3.mp4` | `your_files/robert-praise-video/assets/seg-3.mp4` | yes | 2.3 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../your_files/robert-praise-video/assets/seg-2.mp4` | `your_files/robert-praise-video/assets/seg-2.mp4` | yes | 2.5 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../your_files/robert-praise-video/assets/seg-1.mp4` | `your_files/robert-praise-video/assets/seg-1.mp4` | yes | 3.2 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../ship-build/intro-demo/intro-demo.mp4` | `ship-build/intro-demo/intro-demo.mp4` | yes | 949.4 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b7-closing.mp4` | `ship-build/intro-demo/b7-closing.mp4` | yes | 72.3 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b6-approvals.mp4` | `ship-build/intro-demo/b6-approvals.mp4` | yes | 101.3 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b5-data.mp4` | `ship-build/intro-demo/b5-data.mp4` | yes | 141.0 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b4-reqs.mp4` | `ship-build/intro-demo/b4-reqs.mp4` | yes | 143.6 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b3-patient.mp4` | `ship-build/intro-demo/b3-patient.mp4` | yes | 104.8 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b2-crew.mp4` | `ship-build/intro-demo/b2-crew.mp4` | yes | 279.6 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b1-title.mp4` | `ship-build/intro-demo/b1-title.mp4` | yes | 114.5 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../imagine_media/media-generation-tts-secret-room-demo-0-24b0d517-855f-4fe3-b732-851ba480bff7.mp4` | `…ne_media/media-generation-tts-secret-room-demo-0-24b0d517-855f-4fe3-b732-851ba480bff7.mp4` | yes | 3.2 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../imagine_media/media-generation-bubble-of-life-level-three-0-011c8917-6ef7-459f-9960-0cca210529fc.mp4` | `…ia/media-generation-bubble-of-life-level-three-0-011c8917-6ef7-459f-9960-0cca210529fc.mp4` | yes | 8.5 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../goals/floor-13-post-dinner-reminder/files/surrender-hours/floor-13/combined/floor-13-the-surrender-hours.mp4` | `…-dinner-reminder/files/surrender-hours/floor-13/combined/floor-13-the-surrender-hours.mp4` | yes | 149.5 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../goals/floor-13-post-dinner-reminder/files/surrender-hours/floor-13/combined/floor-13-the-surrender-hours-slim.mp4` | `…er-reminder/files/surrender-hours/floor-13/combined/floor-13-the-surrender-hours-slim.mp4` | yes | 45.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../user/files/7954B5C7-D89C-4FBD-9EF8-D8EB42F5CE5E-b7595b5d160f4feea46d0066a269105c.mp4` | `user/files/7954B5C7-D89C-4FBD-9EF8-D8EB42F5CE5E-b7595b5d160f4feea46d0066a269105c.mp4` | yes | 3.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / hevc/aac | **FAILS** — video codec hevc — Safari standard for this audit is H.264 |
| `../dev-handoff/dev-demo.mp4` | `dev-handoff/dev-demo.mp4` | yes | 1.3 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/uss-phoenix-ascendant-beta-demo.mp4` | `demo-video/uss-phoenix-ascendant-beta-demo.mp4` | yes | 20.1 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/patient-walkthrough/patient-walkthrough-demo.mp4` | `demo-video/patient-walkthrough/patient-walkthrough-demo.mp4` | yes | 1.4 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip6-ship-to-light-0-9f15f3ae-7317-4ab7-8b50-4e3d03127c8a.mp4` | `…deo/clips/media-generation-clip6-ship-to-light-0-9f15f3ae-7317-4ab7-8b50-4e3d03127c8a.mp4` | yes | 4.6 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip5-phoenix-horizon-0-3b00de08-62b4-457d-aef7-52bf28104178.mp4` | `…o/clips/media-generation-clip5-phoenix-horizon-0-3b00de08-62b4-457d-aef7-52bf28104178.mp4` | yes | 6.3 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip4-placing-memory-0-ca581002-2fd7-45a0-8124-d13ace85e12e.mp4` | `…eo/clips/media-generation-clip4-placing-memory-0-ca581002-2fd7-45a0-8124-d13ace85e12e.mp4` | yes | 4.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip3-memory-frames-0-f5bf7876-b235-4555-bbad-6ff0db00ea61.mp4` | `…deo/clips/media-generation-clip3-memory-frames-0-f5bf7876-b235-4555-bbad-6ff0db00ea61.mp4` | yes | 4.4 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip2-bridge-dawn-0-ec8dba27-3542-4400-9db0-942c848e0eee.mp4` | `…video/clips/media-generation-clip2-bridge-dawn-0-ec8dba27-3542-4400-9db0-942c848e0eee.mp4` | yes | 3.9 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip1-phoenix-rising-0-bb939228-b464-47be-8054-72148bb3db77.mp4` | `…eo/clips/media-generation-clip1-phoenix-rising-0-bb939228-b464-47be-8054-72148bb3db77.mp4` | yes | 6.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../business/fda/session-2026-09-29/screen-recording.mp4` | `business/fda/session-2026-09-29/screen-recording.mp4` | yes | 315.3 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |

### `bridge-site-preview/index.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `../social/tiktok-clip-latest-reel.mp4` | `social/tiktok-clip-latest-reel.mp4` | yes | 6.2 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../fly-like-an-eagle.mp4` | `fly-like-an-eagle.mp4` | yes | 5.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / vp9/aac | **FAILS** — video codec vp9 — Safari standard for this audit is H.264 |
| `../your_files/robert-praise-video/robert-praise-video.mp4` | `your_files/robert-praise-video/robert-praise-video.mp4` | yes | 14.7 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../your_files/robert-praise-video/assets/seg-5.mp4` | `your_files/robert-praise-video/assets/seg-5.mp4` | yes | 2.8 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../your_files/robert-praise-video/assets/seg-4.mp4` | `your_files/robert-praise-video/assets/seg-4.mp4` | yes | 2.3 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../your_files/robert-praise-video/assets/seg-3.mp4` | `your_files/robert-praise-video/assets/seg-3.mp4` | yes | 2.3 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../your_files/robert-praise-video/assets/seg-2.mp4` | `your_files/robert-praise-video/assets/seg-2.mp4` | yes | 2.5 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../your_files/robert-praise-video/assets/seg-1.mp4` | `your_files/robert-praise-video/assets/seg-1.mp4` | yes | 3.2 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |
| `../ship-build/intro-demo/intro-demo.mp4` | `ship-build/intro-demo/intro-demo.mp4` | yes | 949.4 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b7-closing.mp4` | `ship-build/intro-demo/b7-closing.mp4` | yes | 72.3 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b6-approvals.mp4` | `ship-build/intro-demo/b6-approvals.mp4` | yes | 101.3 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b5-data.mp4` | `ship-build/intro-demo/b5-data.mp4` | yes | 141.0 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b4-reqs.mp4` | `ship-build/intro-demo/b4-reqs.mp4` | yes | 143.6 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b3-patient.mp4` | `ship-build/intro-demo/b3-patient.mp4` | yes | 104.8 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b2-crew.mp4` | `ship-build/intro-demo/b2-crew.mp4` | yes | 279.6 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../ship-build/intro-demo/b1-title.mp4` | `ship-build/intro-demo/b1-title.mp4` | yes | 114.5 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../imagine_media/media-generation-tts-secret-room-demo-0-24b0d517-855f-4fe3-b732-851ba480bff7.mp4` | `…ne_media/media-generation-tts-secret-room-demo-0-24b0d517-855f-4fe3-b732-851ba480bff7.mp4` | yes | 3.2 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../imagine_media/media-generation-bubble-of-life-level-three-0-011c8917-6ef7-459f-9960-0cca210529fc.mp4` | `…ia/media-generation-bubble-of-life-level-three-0-011c8917-6ef7-459f-9960-0cca210529fc.mp4` | yes | 8.5 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../goals/floor-13-post-dinner-reminder/files/surrender-hours/floor-13/combined/floor-13-the-surrender-hours.mp4` | `…-dinner-reminder/files/surrender-hours/floor-13/combined/floor-13-the-surrender-hours.mp4` | yes | 149.5 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../goals/floor-13-post-dinner-reminder/files/surrender-hours/floor-13/combined/floor-13-the-surrender-hours-slim.mp4` | `…er-reminder/files/surrender-hours/floor-13/combined/floor-13-the-surrender-hours-slim.mp4` | yes | 45.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../user/files/7954B5C7-D89C-4FBD-9EF8-D8EB42F5CE5E-b7595b5d160f4feea46d0066a269105c.mp4` | `user/files/7954B5C7-D89C-4FBD-9EF8-D8EB42F5CE5E-b7595b5d160f4feea46d0066a269105c.mp4` | yes | 3.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / hevc/aac | **FAILS** — video codec hevc — Safari standard for this audit is H.264 |
| `../dev-handoff/dev-demo.mp4` | `dev-handoff/dev-demo.mp4` | yes | 1.3 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/uss-phoenix-ascendant-beta-demo.mp4` | `demo-video/uss-phoenix-ascendant-beta-demo.mp4` | yes | 20.1 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/patient-walkthrough/patient-walkthrough-demo.mp4` | `demo-video/patient-walkthrough/patient-walkthrough-demo.mp4` | yes | 1.4 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip6-ship-to-light-0-9f15f3ae-7317-4ab7-8b50-4e3d03127c8a.mp4` | `…deo/clips/media-generation-clip6-ship-to-light-0-9f15f3ae-7317-4ab7-8b50-4e3d03127c8a.mp4` | yes | 4.6 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip5-phoenix-horizon-0-3b00de08-62b4-457d-aef7-52bf28104178.mp4` | `…o/clips/media-generation-clip5-phoenix-horizon-0-3b00de08-62b4-457d-aef7-52bf28104178.mp4` | yes | 6.3 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip4-placing-memory-0-ca581002-2fd7-45a0-8124-d13ace85e12e.mp4` | `…eo/clips/media-generation-clip4-placing-memory-0-ca581002-2fd7-45a0-8124-d13ace85e12e.mp4` | yes | 4.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip3-memory-frames-0-f5bf7876-b235-4555-bbad-6ff0db00ea61.mp4` | `…deo/clips/media-generation-clip3-memory-frames-0-f5bf7876-b235-4555-bbad-6ff0db00ea61.mp4` | yes | 4.4 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip2-bridge-dawn-0-ec8dba27-3542-4400-9db0-942c848e0eee.mp4` | `…video/clips/media-generation-clip2-bridge-dawn-0-ec8dba27-3542-4400-9db0-942c848e0eee.mp4` | yes | 3.9 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../demo-video/clips/media-generation-clip1-phoenix-rising-0-bb939228-b464-47be-8054-72148bb3db77.mp4` | `…eo/clips/media-generation-clip1-phoenix-rising-0-bb939228-b464-47be-8054-72148bb3db77.mp4` | yes | 6.0 MB | mov,mp4,m4a,3gp,3g2,mj2 / h264/aac | PLAYS — H.264+AAC in .mp4 |
| `../business/fda/session-2026-09-29/screen-recording.mp4` | `business/fda/session-2026-09-29/screen-recording.mp4` | yes | 315.3 KB | mov,mp4,m4a,3gp,3g2,mj2 / h264 | PLAYS — H.264 (silent) in .mp4 |

### `private-room/read-and-listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `../private-books-5/surrender-hours-vol2-night-watch.mp3` | `private-books-5/surrender-hours-vol2-night-watch.mp3` | yes | 5.1 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol3-threshold.mp3` | `private-books-5/surrender-hours-vol3-threshold.mp3` | yes | 4.5 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol4-long-undoing.mp3` | `private-books-5/surrender-hours-vol4-long-undoing.mp3` | yes | 4.5 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol5-keeping.mp3` | `private-books-5/surrender-hours-vol5-keeping.mp3` | yes | 3.9 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol6-the-return.mp3` | `private-books-5/surrender-hours-vol6-the-return.mp3` | yes | 6.1 MB | mp3 / mp3 | PLAYS — MP3 audio |

### `private-room/room.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `../private-books-5/surrender-hours-vol2-night-watch.mp3` | `private-books-5/surrender-hours-vol2-night-watch.mp3` | yes | 5.1 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol3-threshold.mp3` | `private-books-5/surrender-hours-vol3-threshold.mp3` | yes | 4.5 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol4-long-undoing.mp3` | `private-books-5/surrender-hours-vol4-long-undoing.mp3` | yes | 4.5 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol5-keeping.mp3` | `private-books-5/surrender-hours-vol5-keeping.mp3` | yes | 3.9 MB | mp3 / mp3 | PLAYS — MP3 audio |

### `private-room-mac/read-and-listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `audio/surrender-hours-vol2-night-watch.mp3` | `private-room-mac/audio/surrender-hours-vol2-night-watch.mp3` | **no** | — | — / — | **FAILS** — target file not found |
| `audio/surrender-hours-vol3-threshold.mp3` | `private-room-mac/audio/surrender-hours-vol3-threshold.mp3` | **no** | — | — / — | **FAILS** — target file not found |
| `audio/surrender-hours-vol4-long-undoing.mp3` | `private-room-mac/audio/surrender-hours-vol4-long-undoing.mp3` | **no** | — | — / — | **FAILS** — target file not found |
| `audio/surrender-hours-vol5-keeping.mp3` | `private-room-mac/audio/surrender-hours-vol5-keeping.mp3` | **no** | — | — / — | **FAILS** — target file not found |
| `audio/surrender-hours-vol6-the-return.mp3` | `private-room-mac/audio/surrender-hours-vol6-the-return.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `private-room-mac/room.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `../private-books-5/surrender-hours-vol2-night-watch.mp3` | `private-books-5/surrender-hours-vol2-night-watch.mp3` | yes | 5.1 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol3-threshold.mp3` | `private-books-5/surrender-hours-vol3-threshold.mp3` | yes | 4.5 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol4-long-undoing.mp3` | `private-books-5/surrender-hours-vol4-long-undoing.mp3` | yes | 4.5 MB | mp3 / mp3 | PLAYS — MP3 audio |
| `../private-books-5/surrender-hours-vol5-keeping.mp3` | `private-books-5/surrender-hours-vol5-keeping.mp3` | yes | 3.9 MB | mp3 / mp3 | PLAYS — MP3 audio |

### `consolidation/stage/TTS/listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_commish_eve.mp3` | `consolidation/stage/TTS/Phoenix_Flare_commish_eve.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/TTS/sim.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_Storyline_StaticSim.mp4` | `consolidation/stage/TTS/Phoenix_Flare_Storyline_StaticSim.mp4` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/USS_STARSHIP-NIMITZ-FURY/book/listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `../Phoenix_Flare_Storyline_StaticSim.mp4` | `consolidation/stage/USS_STARSHIP-NIMITZ-FURY/Phoenix_Flare_Storyline_StaticSim.mp4` | **no** | — | — / — | **FAILS** — target file not found |
| `../Phoenix_Flare_commish_eve.mp3` | `consolidation/stage/USS_STARSHIP-NIMITZ-FURY/Phoenix_Flare_commish_eve.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/USS_STARSHIP-NIMITZ-FURY/listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_commish_eve.mp3` | `consolidation/stage/USS_STARSHIP-NIMITZ-FURY/Phoenix_Flare_commish_eve.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/USS_STARSHIP-NIMITZ-FURY/sim.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_Storyline_StaticSim.mp4` | `consolidation/stage/USS_STARSHIP-NIMITZ-FURY/Phoenix_Flare_Storyline_StaticSim.mp4` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/css-surrender-backup/listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_commish_eve.mp3` | `consolidation/stage/css-surrender-backup/Phoenix_Flare_commish_eve.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/css-surrender-backup/sim.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_Storyline_StaticSim.mp4` | `consolidation/stage/css-surrender-backup/Phoenix_Flare_Storyline_StaticSim.mp4` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/css-surrender-mirror/listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_commish_eve.mp3` | `consolidation/stage/css-surrender-mirror/Phoenix_Flare_commish_eve.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/css-surrender-mirror/sim.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_Storyline_StaticSim.mp4` | `consolidation/stage/css-surrender-mirror/Phoenix_Flare_Storyline_StaticSim.mp4` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/pianomanuel.github.io/uss-surrender/listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_commish_eve.mp3` | `consolidation/stage/pianomanuel.github.io/uss-surrender/Phoenix_Flare_commish_eve.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/pianomanuel.github.io/uss-surrender/private-listen/index.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Surrender_Hours_Audiobook.mp3` | `…on/stage/pianomanuel.github.io/uss-surrender/private-listen/Surrender_Hours_Audiobook.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/pianomanuel.github.io/uss-surrender/sim.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_Storyline_StaticSim.mp4` | `…olidation/stage/pianomanuel.github.io/uss-surrender/Phoenix_Flare_Storyline_StaticSim.mp4` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/uss-surrender/book/listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `../Phoenix_Flare_Storyline_StaticSim.mp4` | `consolidation/stage/uss-surrender/Phoenix_Flare_Storyline_StaticSim.mp4` | **no** | — | — / — | **FAILS** — target file not found |
| `../Phoenix_Flare_commish_eve.mp3` | `consolidation/stage/uss-surrender/Phoenix_Flare_commish_eve.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/uss-surrender/listen.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_commish_eve.mp3` | `consolidation/stage/uss-surrender/Phoenix_Flare_commish_eve.mp3` | **no** | — | — / — | **FAILS** — target file not found |

### `consolidation/stage/uss-surrender/sim.html`

| Link as written | Resolved target | Exists | Size | Format / codecs | Safari verdict |
|---|---|---|---|---|---|
| `Phoenix_Flare_Storyline_StaticSim.mp4` | `consolidation/stage/uss-surrender/Phoenix_Flare_Storyline_StaticSim.mp4` | **no** | — | — / — | **FAILS** — target file not found |

## Notes

- Pages with zero media references in scope: all 12 ship-site pages; bridge-site/message-in-a-bottle.html; the staged trees' non-listen/sim pages (97 HTML files scanned under consolidation/stage, 23 contained media refs).
- Several bridge videos are silent by design (robert-praise-video seg-1…5.mp4 and business/fda screen-recording.mp4 have an H.264 video stream and no audio stream) — verdict PLAYS; there is simply nothing to hear.
- floor-13-the-surrender-hours.mp4 (156,801,247 B) and its -slim variant both pass (H.264+AAC); the full-size file is heavy for web delivery but decodes fine in Safari.
- Audit was read-only: nothing was edited, moved, or deleted.

## Fix pass — 2026-10-21 (appended after the read-only audit)

Rules followed: copy never move/delete; every pre-existing file changed got a dated backup beside it first; every fix verified afterwards. Note on locations: the `private-room-mac/` page lives at the workspace root (`~/workspace/private-room-mac/`), not under `consolidation/` — a full-workspace find returned exactly one copy, and its siblings (`private-room/`, `private-books-5/`) sit at the same level, matching the paths in this audit.

### Fix 1 — private-room-mac/read-and-listen.html: 5 dead audio tags repointed — DONE

- Backup made first: `private-room-mac/read-and-listen.html.bak-2026-10-21` (71,171 B, pre-edit content).
- All 5 target MP3s verified present in the sibling folder `~/workspace/private-books-5/` before editing: vol2-night-watch (5,393,893 B), vol3-threshold (4,682,533 B), vol4-long-undoing (4,705,189 B), vol5-keeping (4,108,837 B), vol6-the-return (6,402,469 B).
- Edits (only the `src` prefix changed, `audio/` → `../private-books-5/`):
  - line 72: `src="../private-books-5/surrender-hours-vol2-night-watch.mp3"`
  - line 194: `src="../private-books-5/surrender-hours-vol3-threshold.mp3"`
  - line 308: `src="../private-books-5/surrender-hours-vol4-long-undoing.mp3"`
  - line 414: `src="../private-books-5/surrender-hours-vol5-keeping.mp3"`
  - line 503: `src="../private-books-5/surrender-hours-vol6-the-return.mp3"`
- Verification: `grep 'src="audio/'` on the edited page returns nothing; all 5 new refs resolve to the existing files probed in this audit (MP3 — PLAYS in Safari). The page now matches its three sibling room pages.

### Fix 2 — fly-like-an-eagle.mp4: VP9 → H.264+AAC transcode — DONE

- Original preserved first: `~/workspace/fly-like-an-eagle.vp9-original-2026-10-21.mp4` (5,251,918 B; post-copy probe still `vp9`/`aac`).
- Pre-transcode probe of the original: video `vp9` (yuv420p), audio `aac`, duration 71.123 s.
- ffmpeg: `-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart`, written to a temp file, verified, then moved onto `~/workspace/fly-like-an-eagle.mp4`.
- Post-fix probe of `fly-like-an-eagle.mp4`: `codec_name=h264, codec_type=video, pix_fmt=yuv420p` + `codec_name=aac, codec_type=audio`; duration 71.124 s (matches original); faststart confirmed (moov atom at byte offset 36, before mdat at 78,609); new size 9,448,333 B. Verdict: PLAYS in Safari. This also resolves the failing `../fly-like-an-eagle.mp4` refs on both bridge-site/index.html and bridge-site-preview/index.html.

### Fix 3 — Phoenix_Flare pair staged next to the listen/sim pages — DONE (12 copies)

- Sources located and size-verified:
  - MP3: `~/workspace/.jarvis/mac-archive-pull/Documents/Documents from Oct 8, 2026 at 1.07.45 PM/Audio & Music/Phoenix_Flare_commish_eve.mp3` — 250,368 B (note: the folder name contains a U+202F narrow no-break space before "PM").
  - MP4: `~/workspace/imports/cloud-sweep-2026-10-19/gdrive/Phoenix_Flare_Storyline_StaticSim.mp4` — 364,317 B.
- Both files copied (copies only; sources untouched) into each of the 6 staged directories that reference them:
  - `consolidation/stage/TTS/`
  - `consolidation/stage/USS_STARSHIP-NIMITZ-FURY/`
  - `consolidation/stage/css-surrender-backup/`
  - `consolidation/stage/css-surrender-mirror/`
  - `consolidation/stage/pianomanuel.github.io/uss-surrender/`
  - `consolidation/stage/uss-surrender/`
- Verification: all 12 copies stat exactly 250,368 B (MP3) / 364,317 B (MP4), matching the sources; codec probe of the staged TTS copies: MP3 → `mp3`, MP4 → `h264`+`aac` (Safari-playable); all 14 Phoenix_Flare references from the audit now resolve, including the `../` refs from `USS_STARSHIP-NIMITZ-FURY/book/listen.html` and `uss-surrender/book/listen.html`, which resolve to the parent directories filled above.

### Not touched / still missing (per instructions)

- **HEVC video** (`../user/files/7954B5C7-….mp4`, refs on bridge-site + preview): NOT modified — portability note only; it plays natively on current Apple Safari.
- **Surrender_Hours_Audiobook.mp3** (ref on `pianomanuel.github.io/uss-surrender/private-listen/index.html`): STILL MISSING — no file by that name exists anywhere in the workspace; nothing was fabricated to fill the ref.

### Post-fix tally

Of the audit's 26 failures: 5 (private-room-mac tags) + 2 (fly-like-an-eagle VP9 refs) + 14 (Phoenix_Flare refs) = **21 fixed and verified**; 2 HEVC refs left as-is by instruction (plays on Apple Safari); 1 Surrender_Hours ref still missing (file exists nowhere).

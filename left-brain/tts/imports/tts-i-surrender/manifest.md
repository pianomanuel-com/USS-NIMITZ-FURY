# TTS-i-SURRENDER — reference import manifest

Source repo: `pianomanuel/TTS-i-SURRENDER` (private)
Source commit: `4a5b1f120fb6dd3e2b8e73bbb37df6e617065f5f` ("Export from Grok", 2026-11-19)
Imported into the keeper: 2026-11-29, branch `import/tts-i-surrender-2026-11-29`
Plan: repo-structure audit 2026-11-22, §7.3 Option A (reference import, recommended)

"i-surrender" is Robert's internal label for the TTS trunk. This repo holds
14 iPhone photos and one bridge video — no TTS text or audio at all.

**Binaries held in the source repo; not copied into the keeper** (keeper
staging rule: no audio, video, or photo binaries). Only the two AGENTS text
files were copied, as provenance. Blob SHAs are the content identifiers
GitHub records for each file.

## Files (19 total, 13708889 bytes)

| Source path | Bytes | Blob SHA | Disposition |
|---|---:|---|---|
| `.gitignore` | 51 | `d218143954d25ff689dc8149c3111f970d497c04` | held out — repo-specific, never imported |
| `AGENTS.md` | 141 | `9030ff3b3b63811708184634636acebd1d5062f0` | copied into the keeper |
| `AGENTS.project.md` | 262 | `4932472dd21bfd6c55043c37371b42d654c54065` | copied into the keeper |
| `.grok/status` | 90 | `6a5ea1f2df0dc82899bfb6d05717ee67bf5c1bdf` | held out — Grok tooling state, never imported |
| `attachments/25FABB09-FB39-4F3B-A9FA-430DDA382FEE` | 259502 | `46e0233fbf3ddee418529065edb85dc6b7b2bf46` | held in source repo — photo, binaries rule |
| `attachments/IMG_3585.jpg` | 431906 | `04fedd482541134b6973afaa87d62523bba93ce9` | held in source repo — photo, binaries rule |
| `attachments/IMG_3587.jpg` | 539153 | `eb0c6e98239cbfe43a7eb0e0c2d82bcbef145305` | held in source repo — photo, binaries rule |
| `attachments/IMG_3606.jpg` | 314217 | `033f21c7efe3490251499f7b9314e9e2d97f4a3b` | held in source repo — photo, binaries rule |
| `attachments/IMG_3695.jpg` | 285615 | `69e2a7fe8c42c36aeb9f9751b4ad1c4b08a5707b` | held in source repo — photo, binaries rule |
| `attachments/IMG_3703.jpg` | 238094 | `eddf7b8051930acb98ea9ad27d1f6966fe5f486f` | held in source repo — photo, binaries rule |
| `attachments/IMG_3704.jpg` | 161594 | `684b55151adcaf4d8934e6d857fb39930cffa41e` | held in source repo — photo, binaries rule |
| `attachments/IMG_3705.jpg` | 781445 | `8aee36c2ff5333cda25f36c6a13ed20991c9748e` | held in source repo — photo, binaries rule |
| `attachments/IMG_3706.jpg` | 857937 | `ca881d5a5d8542cd1ee02e9443dd7140378aeb0e` | held in source repo — photo, binaries rule |
| `attachments/IMG_3707.jpg` | 863568 | `a3da9101aa299385caab4149386834421ed75007` | held in source repo — photo, binaries rule |
| `attachments/IMG_3708.jpg` | 911306 | `19955a1644d9bd4ee5ac088d9885dfcc90fd18ae` | held in source repo — photo, binaries rule |
| `attachments/IMG_3728.jpg` | 194517 | `57d360aac41c0118bd6684392191f103f0827273` | held in source repo — photo, binaries rule |
| `attachments/IMG_3732.jpg` | 331745 | `9dad43d295854178a737e0ba8ef19e35653e9b51` | held in source repo — photo, binaries rule |
| `attachments/IMG_3733.jpg` | 396904 | `71aedbc168aa40f8595c0ad0a6f33b3e1454c04b` | held in source repo — photo, binaries rule |
| `attachments/bridge-intro-video.mp4` | 7140842 | `fab0a7c87a97dc25bbb75f31a2101ed904297b58` | held in source repo — video, binaries rule |

## Notes

- Photo subjects are unverified — review before any public use, and never
  move this media to a public repo.
- `.gitignore` (repo-specific) and `.grok/status` (Grok tooling state) were
  never imported, per the audit §7.2.
- Hold-out recorded in the keeper's `EXCLUSIONS.md` (§I, Nov 29, 2026).

# Ship Sync Plan — STAR-FLEET-COMMAND
**Date:** 2026-10-16 (Friday)
**Order:** "update all data from Eve to our ship and mirror on Earth at the Home Base for STAR-FLEET-COMMAND"
**Status:** PLAN ONLY — nothing moved, copied, pushed, or deleted. Every push gated on the Captain's tap.

## Definitions (his lore)
| Name | What it is | Target |
|---|---|---|
| **The Ship** | Keeper repo `pianomanuel/uss-nimitz-fury` | GitHub, private |
| **Home Base** | His Mac (`/Users/pianomanuel`) + ext drives (1TB Fast, SANDBOX, TRANSFER) | Mac, encrypted at rest |
| **STAR-FLEET-COMMAND** | Public bridge site `pianomanuel.github.io/uss-nimitz-fury-site` | GitHub Pages, public-safe only |

## Disk reality (checked 2026-10-16)
- **VM:** 100G total, 99G used, **1.2G free (99%)** — `df -h` this run. No room to stage anything.
- **Mac:** ~99% per 2026-10-16 daily storage check records (PMC-391/PMC-402); 478 GB iPad-backup move to '1TB Fast' still pending his hands. (Not re-verified this turn — device tool not available to this agent.)
- **Biggest VM hog:** `~/workspace/backups/` = **74G**, holding five 20G-class full-mirror archives (Oct 10/11/12/15/16) plus smaller ones. Script policy keeps 3 newest; two extra are mismatch-kept from failed verifications.

## Routing table — "all data from Eve"

### SHIP → keeper repo `pianomanuel/uss-nimitz-fury` (~70M new payload, selective)
| Store | Size | Notes |
|---|---|---|
| `bridge-site/` (source) | 16M | Canonical site source; public-safe subset also feeds SITEMIRROR |
| `nimitz-fury-naming/` | 16M | cross-comms.db, manifests, naming records |
| `ship-build/` + `crew-console/` | ~5M | Ship ops code |
| `release-docs/` | 6.5M | Book builder + staging (not the NSFW content) |
| `database-aggregate/` schemas | 26M | Schemas/manifests only, no PII rows |
| `sprint-ci/` | <1M | Triple-dev gate workflow |

### HOMEBASE → Mac (encrypted only, ~21G)
| Store | Size | Notes |
|---|---|---|
| Latest VERIFIED full mirror `full-mirror-2026-10-16T003630Z.tar.gz.enc` | 20G | Decrypt-and-list passed, 116,871 entries. The 061404Z archive FAILED verification — do not ship it |
| Release book editions (`editions/*.docx`) | ~50M | Dated snapshots |
| TTS scripts (`tts/scripts/*.md`) | <1M | Scripts only — NEVER audio |
| `your_files/` deliverables (resumes, inventories, briefs) | ~60M | Excluding NSFW audio and floor-13 zips |
| DB inventory + dedupe inventory | <5M | Planning docs |
| **Routing:** stage to Mac HD, spill to `1TB Fast` — Mac holds overnight per his order |

### SITEMIRROR → public bridge site (~16M, delta only)
| Store | Size | Notes |
|---|---|---|
| `bridge-site/` public-safe content | 16M | Already live at pianomanuel.github.io/uss-nimitz-fury-site. Level 13 stays OUT. Only changed files ship |

### PROTECTED → never leaves the VM vault (no move, ever)
| Store | Size | Reason |
|---|---|---|
| `contacts-*` DBs (encrypted) | ~50M+ | Contacts are PROTECTED, trunk-push boundary |
| `your_files/tts/audio/` (8 NSFW MP3s) | 41M | NSFW 18+, his keys, never publish |
| `private-books-5/` | 47M | Private books |
| `floor-13-surrender-room.zip`, `artifacts-backup-2026-10-11.zip` | 613M | Floor 13 / NSFW archives |
| `dark-meridian/` | — | 18+ mirror, always dark |
| Photos (`icloud-photos/`, `photos-mirror-*.tar.enc`, `mac-home-mirror/Downloads` 509M) | ~520M+ | Personal media, private |
| Keys, credentials, `.enc` key material | — | He holds the keys |
| Old full-mirror archives (4 of 5) | ~54G | Prune candidates, NOT sync candidates |

## Ordered steps (each needs his tap)
1. **Free VM disk first** — prune `backups/` to 3 newest verified generations (~40G reclaim). Nothing else can stage until this is done.
2. **Verify the 003630Z archive once more** (decrypt-and-list) — it is the Home Base payload.
3. **SHIP:** commit + push the selective SHIP payload to keeper repo (branch, PR, his merge tap).
4. **SITEMIRROR:** push only changed public-safe bridge-site files to the public site repo.
5. **HOMEBASE:** copy the verified 20G archive + deliverables to Mac staging (HD, spill to 1TB Fast) overnight; he confirms receipt.
6. **Log** all hashes in the ship's record; update STAR-FLEET-COMMAND status.

## Out of scope
- OneDrive folder on Mac is walled off from the device file API — Home Base via OneDrive needs his tap in Mac file-access settings or a browser-route upload.
- No browser work was done in this plan (this agent has no live browser); GitHub pushes and any web uploads need parent delegation.
- The two-way AI loop is still broken (no ack since Grok Oct 14) — noted, not blocking this plan.

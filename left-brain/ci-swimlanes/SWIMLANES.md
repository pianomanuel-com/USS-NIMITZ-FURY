# Swim-Lane CI — Lane Registry
# USS-NIMITZ-FURY · COMMS-COMMS_SWIMLANE_CI
# Status: proposed design — lanes activate only on Captain's tap.
# Routing: work is assigned to a lane by keyword; each lane runs its own CI checks
# with clear ownership and an auditable record.

lanes:
  - id: qa
    name: Ingrid QA
    keywords: [jira, test, zephyr, mtm]
    ci: normal
    owner: Eve (SQA)
  - id: eng
    name: Greta Eng
    keywords: [git, build, merge, repo]
    ci: normal
    owner: Eve (SQA)
  - id: ops
    name: Teddy Ops
    keywords: [hosting, vm, azure, server, deploy]
    ci: normal
    owner: Eve (SQA)
  - id: comms
    name: Sofia Comms
    keywords: [tts, music, resume, comms]
    ci: normal
    owner: Eve (SQA)
  - id: security
    name: Security Office
    keywords: [security, token, auth, key]
    ci: normal
    owner: Eve (Security)
  - id: ui
    name: UI Design & Testing
    keywords: [ui, design, interface, layout, style, css, html, artifact, page]
    ci: normal
    owner: Eve — Admin (assigned by the Captain 2026-10-19, "admin like me")
    script: lanes/ui-design-testing.sh
    added: 2026-10-19
  - id: tts-access
    name: Secret Room Access (TTS)
    keywords: [secret room, room 13, tts password, access code]
    ci: normal
    scope: THIS ALONE — keep the Secret Room access code consistent across the
      web Bridge and the iOS app; update and fix drift. Detect-only: web fixes
      go through an artifact edit (Captain's tap).
    owner: Eve — Admin
    script: lanes/tts-access.sh
    added: 2026-10-19

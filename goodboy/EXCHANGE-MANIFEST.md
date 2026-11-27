# Goodboy normal exchange package

- Project: USS-NIMITZ-FURY / Goodboy
- Package version: 0.1.0
- Source branch: feature/goodboy-ui-microsoft-sqa-2026-11-22
- Base branch: main
- Base commit: 07c18cc95350375be00f98678d20a25b86df301c
- Package contents: Goodboy private UI prototype, local lockout simulator, Microsoft-native architecture baseline, lockout policy, SQA swim lanes, and source-level tests.
- Excluded: credentials, PHI, database dumps, backups, production configuration, private TTS / Deck 13 material, and all unverified server identifiers.
- Deployment: blocked pending Vercel team authorization and verification that the target deployment is private.
- Security posture: fail closed; no production authentication or SQL integration enabled.
- Validation: run `npm test` from `goodboy/`; report the actual CI result before calling the build passed.

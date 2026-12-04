# Security Officer build log

Officer: Cmdr. Ruth Calloway, Head of SQA / Security Chief.
Ship: USS-NIMITZ-FURY.
This log records integration builds. It stores no secrets, no key values, and no credentials.

## 2026-12-03 — META_MUSE

- Module: `left-brain/custom-connectors/META_MUSE`
- API: `https://api.meta.ai/v1`
- Models route: `GET /v1/models`
- Chat route: `POST /v1/chat/completions`
- Default model: `muse-spark-1.3`
- Muse contact: `myeve@muse.ai`
- Catalog date: 2026-12-03
- Catalog: `muse-wonder-1.0`, `muse-spark-1.3`, `muse-spark-1.3-contributor`, `muse-spark-1.2`, `muse-spark-1.2-contributor`, `muse-spark-1.1`, `muse-ember-1.0`, `muse-image-1.0`, `muse-voice-transcribe-1.0`, `sam-3.1`
- Key: environment variable `META_AI_API_KEY` only. The value is not recorded.
- `/v1/models`: verified HTTP 200
- `/v1/chat/completions`: pending billing (HTTP 402 `billing_not_configured`)
- Database: additive row `INT-META-MUSE` on the top-down CaptainsLog rebuild. No table dropped.
- Status: verified `/v1/models` HTTP 200; chat completions pending billing
- Public DNS: off
- Officer: Cmdr. Ruth Calloway

## 2026-12-04 — pixel-frost-delta-prism

- Ticket: KAN-152
- Import: `repos/pixel-frost-delta-prism/` from `pianomanuel/pixel-frost-delta-prism` `main` (`06932d53`)
- Method: git subtree, same `repos/<name>/` layout as the copies already on the ship. No nested `.git/` directory.
- Files: 178 paths. No `.env`, token, or credential files were in the source tree.
- Secret: the baked preview client secret in `src/lib/auth/preview.ts` was left out. The constant is empty. Deployments still read `GROK_AUTH_CLIENT_SECRET` from the environment.
- Upstream: not modified, deleted, or pushed. ManuelOps and TTS-i-SURRENDER were not touched.
- Public DNS: off
- Officer: Cmdr. Ruth Calloway

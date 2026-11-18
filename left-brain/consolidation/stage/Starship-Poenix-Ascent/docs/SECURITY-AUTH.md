# USS-NIMITZ-FURY — Sign-in & session security architecture

Status: client UI complete (`site/login.html`, `site/nimitz-auth.js`); server core in
`hub/server/nimitz_auth.py` with real primitives (TOTP, AES-256-GCM, lockout, rate limit,
hash-chained audit, session/CSRF) and **stubbed** provider network calls (OIDC token
exchange, SMS/email delivery, WebAuthn assertion verification) that raise `NotConfigured`
until wired. Preview mode on the static site simulates both steps for UI review only.

> **Certification note.** This design is built to the controls below. "Bank-grade" (FFIEC)
> or "hospital-network" (HIPAA) compliance, and NIST AAL2 conformance, can only be claimed
> after an independent external audit / risk assessment, a signed BAA with any vendor that
> touches PHI, and penetration testing. None of that has been done yet.

## Flow
1. **First factor** (choose one): Sign in with Apple (OIDC), Sign in with Google (OIDC,
   PKCE S256, `state` + `nonce`), SMS one-time code (6 digits, 5 min, single use),
   email magic link (256-bit token, 5 min, single use).
2. **Second factor — mandatory**: WebAuthn passkey (`userVerification: required`,
   phishing-resistant) or TOTP (RFC 6238, ±1 step). No session is issued without it.
3. Session token is **rotated** on promotion to AAL2 (no fixation), then the user lands on
   the Captain's Chair (`captains-chair.html`) or another allow-listed page.

Endpoints (hub): `GET /api/auth/csrf`, `GET /api/auth/oidc/{apple|google}/start`,
`GET /api/auth/oidc/{provider}/callback`, `POST /api/auth/otp/send`,
`POST /api/auth/otp/verify`, `GET /api/auth/link?t=…`, `POST /api/auth/webauthn/options`,
`POST /api/auth/webauthn/verify`, `POST /api/auth/totp/verify`, `POST /api/auth/logout`.

## Controls
| Control | Implementation |
|---|---|
| Secrets | Env only: `NIMITZ_DATA_KEY`, `NIMITZ_SESSION_PEPPER`, `NIMITZ_{APPLE,GOOGLE}_CLIENT_ID`, `NIMITZ_GOOGLE_CLIENT_SECRET`, `NIMITZ_SMS_PROVIDER_URL`, `NIMITZ_MAIL_FROM`, `NIMITZ_RP_ID`. Nothing in repo; tests assert no secret literals. |
| Encryption at rest | AES-256-GCM, 96-bit random nonce, AAD, versioned blob (`v1`). TOTP secrets and PII encrypted before storage. Key 32 bytes from env / KMS. |
| Encryption in transit | `ssl.TLSVersion.TLSv1_3` minimum (`tls_context`), HSTS 2 years + preload. |
| Secrets stored hashed | OTPs, link tokens, session tokens stored only as HMAC-SHA256(pepper). Constant-time compares. |
| Session | `__Host-` cookie, `HttpOnly; Secure; SameSite=Strict; Path=/`, 15 min idle, 12 h absolute, rotation on login, server-side revoke on logout. |
| CSRF | Per-session 256-bit token, `X-CSRF-Token` header required on POST, SameSite=Strict as defence in depth. |
| Rate limiting | 10 requests / minute per IP+account on send/verify. |
| Lockout | 5 failed verifications → 15 min lockout; reset on success. |
| Audit log | Append-only JSONL, SHA-256 hash chain (tamper-evident), user hashed, never logs codes/tokens. |
| Headers | CSP (`script-src 'self'`, `frame-ancestors 'none'`), nosniff, no-referrer, `Cache-Control: no-store`. |
| Open redirect | Post-login destination allow-list (`captains-chair.html`, `app.html`, `index.html`). |

## Mapping
### NIST SP 800-63B AAL2
| Requirement | Met by |
|---|---|
| Two distinct factors | Mandatory second factor (passkey / TOTP) after first factor |
| Approved authenticators | WebAuthn (multi-factor crypto), TOTP (single-factor OTP device). SMS is a *restricted* authenticator (§5.1.3.3) – used only as first factor, never alone |
| Replay resistance | Single-use OTP/links, WebAuthn challenge, TOTP window |
| Verifier-impersonation resistance | WebAuthn (origin-bound) — recommended default |
| Reauthentication | 12 h absolute; 30 min idle max (we use 15) |
| Throttling (§5.2.2) | Lockout + rate limit |
| Secure channel | TLS 1.3 |

### HIPAA Security Rule — technical safeguards (45 CFR §164.312)
| Standard | Met by |
|---|---|
| (a)(1) Access control: unique user ID, emergency access, automatic logoff, encryption | Per-user identity, 15 min auto-logoff, AES-256-GCM. Emergency-access procedure: **TODO (policy)** |
| (b) Audit controls | Hash-chained audit log |
| (c) Integrity | GCM authentication tags; audit chain verification |
| (d) Person/entity authentication | AAL2 MFA |
| (e) Transmission security | TLS 1.3 + HSTS |
Administrative and physical safeguards, risk analysis and BAAs are out of scope of code.

### FFIEC "Authentication and Access to Financial Institution Services and Systems" (2021)
| Expectation | Met by |
|---|---|
| Risk-based, layered security | MFA + rate limit + lockout + audit |
| MFA for high-risk / privileged access | Mandatory for everyone |
| Phishing-resistant options | WebAuthn passkeys |
| Monitoring & logging | Audit log (feed to SIEM: **TODO**) |
| Session controls | Short TTL, rotation, CSRF |

## Wiring checklist (before real use)
- [ ] Apple Developer Team ID + Services ID + domain verification (needs public DNS)
- [ ] Google OAuth client; verify `id_token` signature (JWKS), `aud`, `iss`, `nonce`
- [ ] SMS provider (e.g. Twilio Verify) and mail sender; store creds in env/Keychain
- [ ] WebAuthn verification library (e.g. `webauthn` PyPI): attestation, signCount, origin
- [ ] Persist sessions/audit to encrypted store; ship audit to SIEM
- [ ] External penetration test + HIPAA risk assessment + FFIEC-aligned review

## Enabling on the hub (feature flag, default OFF)
`hub/server/nimitz_gate.py` is wired into `hub_server.py` behind `NIMITZ_AUTH_ENABLED`.
Unset or `0` keeps the legacy password `/login` behaving exactly as before, and the gate code is never called (tests enforce this).

To turn it on, restart the hub with these environment variables (from Keychain or launchd, never committed):
```
NIMITZ_AUTH_ENABLED=1
NIMITZ_TOTP_SECRET=<base32 secret, added to your authenticator app>
NIMITZ_ALLOWED_PHONE=+1…          # phone allowed to receive SMS codes
NIMITZ_ALLOWED_EMAIL=you@…        # email allowed to receive links
NIMITZ_SESSION_PEPPER=<random 32+ bytes>
NIMITZ_DATA_KEY=<base64 32 bytes>
NIMITZ_DEV_OUTBOX=~/ManuelOps/hub/secure/nimitz-outbox.txt   # DEV ONLY until SMS/mail is wired
```
With the flag on, `/login` redirects to `/site/login.html?auth=hub`, and success lands on `/site/captains-chair.html`. HTTPS is TLS 1.3 only, and legacy `/api/login` returns 410.
Rollback: unset `NIMITZ_AUTH_ENABLED` and restart.

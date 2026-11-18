# Security Audit (SQA) — 2026-09-18

**Auditor:** SQA sweep (static analysis, automated + manual review)
**Date:** 2026-09-18
**Disposition:** Audit only — no fixes applied.

## Scope

1. `~/workspace/webapp/mental-canvas-app.html` — all-in-one shareable static web app (38,604 bytes, single self-contained file, zero external dependencies)
2. `~/workspace/your_files/website/` — website files: `index.html`, `styles.css` (published); `.src/` build sources excluded from published surface
3. `~/workspace/ios-app/mental-canvas/` — iOS app scaffold: 5 Swift sources, `project.pbxproj`, `Info.plist`, asset catalog stub, `BUILD_NOTES.md` (not compiled; no Xcode on audit machine)

## Methodology

- Keyword sweep for secrets/credentials (`password`, `api_key`, `secret`, `bearer`, `auth_token`, `private_key`, `client_secret`) across all files, with manual context review of every hit
- Storage scan: `localStorage`, `sessionStorage`, `document.cookie`, `UserDefaults`, Keychain usage
- XSS scan: `innerHTML`, `outerHTML`, `document.write`, `eval(`, `new Function`, `insertAdjacentHTML`, `javascript:` URLs, inline `on*=` handlers, dynamic data rendered into DOM
- Network scan: `fetch(`, `XMLHttpRequest`, `WebSocket`, and all `http(s)://` literals; verified same-origin vs external
- Auth-logic review: login flows traced end-to-end in each artifact; UI copy checked for misleading security claims
- PII scan: email addresses, phone numbers, street addresses in shareable files
- iOS review: `Info.plist` (Face ID description, ATS exceptions, encryption declaration), `project.pbxproj` secret scan, URL schemes (HTTP vs HTTPS), WKWebView configuration, session/token handling
- CSP verification: recomputed the SHA-256 hash of the website's inline script and compared it to the `script-src` allowlist

## Findings

### Critical — 0 findings

### High — 0 findings

### Medium — 1 finding

**M1. iOS scaffold grants a session on any HTTP 200 without validating a token**
- File: `~/workspace/ios-app/mental-canvas/MentalCanvas/LoginView.swift`, lines 85–106
- `signIn()` (line 85) POSTs credentials, then treats any HTTP 200 as success: line 105 discards the response body (`_ = data`) and line 106 calls `auth.signIn(username:)` with no token parsing or validation. A stub, proxy, or misconfigured endpoint returning 200 would sign the user in with no server-issued session.
- Mitigating context: the endpoint is the `https://example.com` placeholder (line 17) and the code carries `TODO(Robert)` markers to decode/validate the token. This is scaffold-stage, not a live vulnerability.
- Required before connecting any real backend: decode the session token from `data`, validate it (server-side validation per the code's own comment), and only then set `isAuthenticated`.

### Low — 5 findings

**L1. iOS: password held in `@State` is never cleared after sign-in**
- File: `~/workspace/ios-app/mental-canvas/MentalCanvas/LoginView.swift`, lines 10, 85–106
- The `password` state variable persists in memory for the view's lifetime after `signIn()` completes. Memory-only exposure (no disk/storage), view-scoped.
- Fix: zero it (`password = ""`) after the request completes, mirroring the web pages which clear the field immediately.

**L2. iOS: Face ID button is a dead path — successful biometric auth does nothing**
- File: `~/workspace/ios-app/mental-canvas/MentalCanvas/LoginView.swift`, lines 114–128 (`authenticateWithBiometrics`)
- On biometric success the handler hits only a `TODO(Robert)` comment and returns; the user is not signed in. Fail-closed (safe direction), but the "Sign in with Face ID" affordance implies a working flow.
- Fix: complete the TODO (validate stored server-issued token against the backend, then sign in on the main thread) or remove the button until it works.

**L3. iOS: WKWebView uses a default configuration and a placeholder URL**
- File: `~/workspace/ios-app/mental-canvas/MentalCanvas/CanvasView.swift`, lines 9, 24
- `WKWebViewConfiguration()` default is acceptable (JS required by the canvas; no script message handlers, so no native-bridge injection surface). The TODO comment correctly guides Robert to an `https://` URL. Two notes for the real build: the placeholder `https://example.com` will fail at runtime until replaced, and consider explicitly setting `javaScriptCanOpenWindowsAutomatically = false`.

**L4. Shareable web app: the login "gate" is bypassable in devtools — by design and labeled**
- File: `~/workspace/webapp/mental-canvas-app.html`, lines 463–470
- Any visitor can unhide `#app` via devtools and skip the login screen. This is expected for a static demo and is honestly disclosed at line 147 ("Demo sign-in for the shareable preview — not real authentication… nothing is stored and no credentials leave this page").
- No action required as long as the label stays; do not ever present this gate as access control.

**L5. Shareable web app ships without a Content-Security-Policy**
- File: `~/workspace/webapp/mental-canvas-app.html` (no CSP meta tag; contrast with the website's strict CSP at `your_files/website/index.html:7`)
- Residual risk is minimal: the file is fully self-contained (no external resources), uses no `innerHTML`/`eval`, and renders all dynamic text via `textContent` (e.g. line 466). A defense-in-depth CSP would still be worthwhile if the file is ever extended.

### Pass (verified clean)

- **No hardcoded credentials, secrets, API keys, or tokens** in any artifact. Every keyword hit was a form label ("Password"), a code comment, or a `TODO(Robert)` placeholder — manually verified.
- **No credential persistence**: no `localStorage`/`sessionStorage`/`document.cookie` in either web artifact; no `UserDefaults`/Keychain writes in Swift. The web app discards credentials on submit (`mental-canvas-app.html:467`, `autocomplete="off"` on the form at line 136); the website clears the password field immediately after reading it (`index.html:92`) and states "credentials are never stored in this page" (`index.html:87`).
- **No XSS vectors**: zero `innerHTML`/`outerHTML`/`document.write`/`eval`/`new Function`/`insertAdjacentHTML`; zero `javascript:` URLs; zero inline `on*=` attributes. All dynamic DOM writes use `textContent` (web app line 466; website lines 74, 83, 88).
- **No external network calls from the web artifacts**: the website's `fetch` is same-origin only (`credentials:'same-origin'`, `connect-src 'self'`), hitting `/api/auth/*` and `/api/storage/status` which do not exist on static hosting — the UI degrades honestly to "Secure sign-in is unavailable in this preview" (`index.html:87`). iOS URLs are HTTPS-only placeholders (`https://example.com…`) with TODOs; no `http://` anywhere except the benign plist DOCTYPE.
- **Website CSP verified cryptographically**: recomputed SHA-256 of the inline `<script>` block matches the `script-src` hash allowlist (`index.html:7`) — the script runs as intended and no looser directive is needed. `object-src 'none'`, `form-action 'self'`, `referrer: no-referrer` also present.
- **Open-redirect guarded**: website login redirect passes through `sameOriginPath()` (`index.html:84`), falling back to `/archive/` for cross-origin values.
- **No user-enumeration leakage**: website sign-in errors are generic (`index.html:92`); 429 rate-limit messaging present.
- **Login honesty labels present**: web app demo note (line 147), "not live… placeholders" database note (line 397), "UI mock only" permission matrix (lines 426, 444). Website privacy note (line 44) and disabled-until-backend submit button (lines 41, 87).
- **iOS plist**: `NSFaceIDUsageDescription` present (lines 25–26); `ITSAppUsesNonExemptEncryption=false` correct for HTTPS-only; no `NSAppTransportSecurity` exceptions (ATS defaults enforce HTTPS); no secrets in plist or `project.pbxproj`.
- **iOS session state** (`ContentView.swift`): `AuthState` holds only `isAuthenticated`/`username` in memory; sign-out clears both. No token cached anywhere (consistent with M1's missing token handling).
- **No PII in shareable files**: no email addresses, phone numbers, or street addresses found in either web artifact. The pages contain Robert's name and professional work history by design (intended public content).

## Verdicts

1. **`webapp/mental-canvas-app.html` — SAFE TO SHARE.** The login is labeled theater, nothing is stored or transmitted, no XSS or network exfiltration vectors exist. Keep the demo-login label and "UI mock only" notes intact on any future edit.
2. **`your_files/website/` — SAFE TO SHARE.** The sign-in dialog is inert without a backend, degrades with honest messaging, and the verified CSP is strict. Do not deploy the `/api/*` routes it expects without the server-side auth implementation they assume.
3. **`ios-app/mental-canvas/` — SCAFFOLD ONLY, NOT SHIPPABLE.** Structurally sound and secret-free, but M1 (token validation), L1 (password clearing), and L2 (dead biometric path) must be resolved, and every `TODO(Robert)` (backend URLs, token exchange, app icon, signing) completed before it touches a real backend or TestFlight.

## Notes for the private fullstack build

- The private app (in progress) must implement server-side: password hashing (never plaintext), session/token issuance and validation (addresses M1's pattern), CSRF protection, rate limiting on login, and an audit log for the super-administrator role.
- Robert's password must be set by him inside the app — never transmitted through chat, and never logged.

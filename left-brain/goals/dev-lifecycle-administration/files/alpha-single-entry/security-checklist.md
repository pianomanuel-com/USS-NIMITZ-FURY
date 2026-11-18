# Security checklist — Azure-hosted alpha (pianomanuel.com)

Applies when the alpha is deployed to Azure, before it goes live. The alpha is a **static single page** by design — most of web security for it is about keeping it that way. Practical, not paranoid.

## 1. Hosting posture
- [ ] Host as static only (Azure Static Web Apps or Blob static website). No VMs, no app server, no server-side code in the alpha.
- [ ] HTTPS everywhere; HTTP redirects to HTTPS. No mixed content (every asset, font, and embed loads over HTTPS).
- [ ] Custom domain (pianomanuel.com) bound with a valid TLS certificate; verify the cert chain and expiry monitoring.
- [ ] No directory listing; unknown paths return the custom 404 page (which reveals nothing about the stack).

## 2. Secrets — there should be none
- [ ] No API keys, tokens, passwords, connection strings, or private emails in HTML, CSS, JS, or filenames.
- [ ] Run a secret scan over the repo before every deploy (e.g. gitleaks or trufflehog). Zero findings required.
- [ ] `.gitignore` covers local notes, key files, and OS/editor artifacts. Confirm no sensitive file was ever committed (check git history, not just the working tree).
- [ ] The contact path is a `mailto:` link only — no form backend, no third-party form service key in the alpha.

## 3. Input handling & XSS
- [ ] Alpha rule: **no user input, no injection surface.** No forms, no comments, no search box, no URL parameters read by scripts.
- [ ] If any script is added later: treat all dynamic content as untrusted — escape on render, never `innerHTML` with variable data, no `eval()`.
- [ ] If embeds are added (audio/video): only from hosts Robert chooses; prefer self-hosted static files over third-party players.

## 4. Security headers (verify with a header check, e.g. securityheaders.com or curl)
- [ ] `Content-Security-Policy`: restrictive (e.g. `default-src 'self'`; no inline scripts unless hashed; no third-party frames).
- [ ] `Strict-Transport-Security` with a long max-age (after confirming HTTPS works everywhere).
- [ ] `X-Content-Type-Options: nosniff`.
- [ ] `Referrer-Policy: strict-origin-when-cross-origin` (or stricter).
- [ ] `Permissions-Policy`: disable camera, microphone, geolocation, etc.
- [ ] `X-Frame-Options: DENY` (or `frame-ancestors 'none'` in CSP) — no clickjacking.
- [ ] Server version banners off (nothing like `X-Powered-By` leaking).

## 5. Dependency & asset hygiene
- [ ] Prefer zero dependencies: hand-written HTML/CSS, no frameworks, no build step for the alpha.
- [ ] If any third-party asset is used (font, icon set): pin the exact version, serve it locally rather than from a CDN when possible; if CDN is used, add Subresource Integrity (SRI) hashes.
- [ ] No analytics, trackers, or social widgets in the alpha (they're third-party code running on Robert's page). Add only with his explicit approval, later.
- [ ] All images/media optimized and self-hosted; confirm licenses/rights for anything not created by Robert.

## 6. Backup & rollback
- [ ] The site is fully described by the git repo (private). Every deploy comes from a tagged commit.
- [ ] Keep the previous working deployment one click away (Static Web Apps keeps deployment history — know how to roll back before you need it).
- [ ] A local copy of the deployed files is kept in the workspace (`Root/All my Files Robert/` or the goal folder) so the site can be rebuilt without Azure.

## 7. What "tested against intrusion" concretely means for this static site
- [ ] **Secret scan**: automated scan of the repo and the deployed files — zero secrets.
- [ ] **Header check**: all headers from section 4 present on the live URL (check both apex and www).
- [ ] **TLS check**: valid cert, strong protocol/cipher config (test with an SSL checker), HSTS active.
- [ ] **Link & asset audit**: crawl every link and asset — no dead links, no mixed-content warnings, no unexpected third-party requests (verify in browser dev tools' network tab).
- [ ] **Dependency audit**: list every third-party file shipped; each one justified, pinned, and integrity-checked.
- [ ] **Misconfiguration pass**: confirm no directory listing, no exposed `.git`, no staging/preview URLs indexed or reachable, DNS records minimal (no stray subdomains pointing at test infra).
- [ ] **Abuse sanity**: no forms to spam, no open redirects, no reflected content from URL parameters.
- [ ] **Monitoring basics**: enable Azure's access logs / metrics for the static site; know where to look if something looks off.
- [ ] Document the pass: date, what was checked, result (pass/fix), in a short test note stored with the project.

## 8. Go-live gate
- [ ] All boxes above checked and the test note written.
- [ ] Robert reviews the live staging URL himself and explicitly signs off (standing rule: no push until he signs off).
- [ ] Only then point the public domain at it.

## Deliberately out of scope for the alpha
Full penetration testing, WAF tuning, DDoS planning, and bug-bounty programs are disproportionate for a static personal page. Revisit if the site ever gains logins, forms, payments, or server-side features.

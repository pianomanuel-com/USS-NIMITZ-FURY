"""Feature-flagged USS-NIMITZ-FURY auth gate for hub_server.py.

OFF by default. Enable with NIMITZ_AUTH_ENABLED=1. When off, hub_server.py never calls
into this module and the legacy /login behaves exactly as before.

When on:
  * /login (and /site/ entry) -> /site/login.html?auth=hub
  * /auth/* and /api/auth/* endpoints (csrf, oidc start/callback, otp send/verify,
    magic link, totp verify, webauthn options/verify, logout)
  * every non-public route requires an AAL2 session (__Host-nimitz cookie,
    HttpOnly/Secure/SameSite=Strict, 15-min idle, 12-h absolute)
  * every POST requires X-CSRF-Token == __Host-nimitz_csrf cookie (double submit)
  * security headers on every response, rate limit + lockout + hash-chained audit log
  * legacy password login (/api/login) is disabled (410)

Env (secrets never in code):
  NIMITZ_AUTH_ENABLED     1/true/on to enable
  NIMITZ_TOTP_SECRET      base32 TOTP secret for the Captain (enrolled authenticator)
  NIMITZ_ALLOWED_PHONE    phone allowed for SMS codes (digits compared)
  NIMITZ_ALLOWED_EMAIL    email allowed for magic links
  NIMITZ_AUDIT_LOG        path for JSONL audit log (default ~/Library/Logs/nimitz-auth-audit.jsonl)
  NIMITZ_DEV_OUTBOX       DEV ONLY: file (chmod 600) that receives codes/links until an
                          SMS/mail provider is wired. Unset = codes are not delivered.
  plus the NIMITZ_* provider vars documented in docs/SECURITY-AUTH.md
"""
from __future__ import annotations

import json
import os
import re
import secrets
import urllib.parse
from http.cookies import SimpleCookie
from pathlib import Path
from typing import Optional

import nimitz_auth as na

USER = "captain"
SESSION_COOKIE = "nimitz"
PENDING_COOKIE = "nimitz_pending"
CSRF_COOKIE = "nimitz_csrf"
LOGIN_PAGE = "/site/login.html?auth=hub"
AFTER_LOGIN = "/site/captains-chair.html"
PUBLIC_EXACT = {
    "/login", "/logout", "/favicon.ico", "/site/login.html", "/site/nimitz-auth.js",
    "/site/legal.html", "/site/manifest-nimitz.json", "/site/register-sw.js", "/site/sw.js",
}
PUBLIC_PREFIX = ("/site/fonts/", "/auth/", "/api/auth/")


def enabled() -> bool:
    return os.environ.get("NIMITZ_AUTH_ENABLED", "").strip().lower() in ("1", "true", "yes", "on")


_SVC: Optional[na.AuthService] = None


def service() -> na.AuthService:
    global _SVC
    if _SVC is None:
        path = os.environ.get("NIMITZ_AUDIT_LOG", str(Path.home() / "Library/Logs/nimitz-auth-audit.jsonl"))
        try:
            Path(path).parent.mkdir(parents=True, exist_ok=True)
        except OSError:
            path = None
        _SVC = na.AuthService(audit=na.AuditLog(path))
        sec = os.environ.get("NIMITZ_TOTP_SECRET")
        if sec:
            _SVC.totp_secrets[USER] = sec
    return _SVC


def reset(svc: Optional[na.AuthService] = None) -> None:
    """Tests: swap in a fresh service (e.g. with a fake clock)."""
    global _SVC
    _SVC = svc


# ---------- helpers ----------
def _cookies(h) -> dict:
    c = SimpleCookie()
    try:
        c.load(h.headers.get("Cookie") or "")
    except Exception:
        return {}
    return {k: m.value for k, m in c.items()}


def _cookie(h, name: str) -> Optional[str]:
    return _cookies(h).get("__Host-" + name)


def _ip(h) -> str:
    return h.client_address[0] if getattr(h, "client_address", None) else "-"


def _clear(name: str) -> str:
    return f"__Host-{name}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict"


def add_security_headers(h) -> None:
    for k, v in na.SECURITY_HEADERS.items():
        if k == "Cache-Control":
            continue  # hub _send already sets no-store; static assets may cache
        h.send_header(k, v)


def _reply(h, code: int, obj: dict, cookies=(), location: Optional[str] = None):
    body = json.dumps(obj).encode() if location is None else b""
    h.send_response(code)
    h.send_header("Content-Type", "application/json")
    h.send_header("Content-Length", str(len(body)))
    h.send_header("Cache-Control", "no-store")
    if location:
        h.send_header("Location", location)
    for c in cookies:
        h.send_header("Set-Cookie", c)
    h.end_headers()
    if body and h.command != "HEAD":
        h.wfile.write(body)
    return True


def session(h) -> Optional[na.Session]:
    s = service().session(_cookie(h, SESSION_COOKIE))
    return s if s and s.aal >= 2 else None


def authed(h) -> bool:
    return session(h) is not None


def is_public(path: str) -> bool:
    return path in PUBLIC_EXACT or path.startswith(PUBLIC_PREFIX)


def csrf_ok(h) -> bool:
    cookie = _cookie(h, CSRF_COOKIE)
    header = h.headers.get("X-CSRF-Token")
    return bool(cookie and header and secrets.compare_digest(cookie, header))


def _route(path: str) -> Optional[str]:
    for p in ("/api/auth/", "/auth/"):
        if path.startswith(p):
            return path[len(p):]
    return None


def _deliver(kind: str, to: str, value: str) -> bool:
    out = os.environ.get("NIMITZ_DEV_OUTBOX")
    if not out:
        return False
    fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    with os.fdopen(fd, "a", encoding="utf-8") as f:
        f.write(f"{kind}\t{to}\t{value}\n")
    return True


def _digits(v: str) -> str:
    return re.sub(r"\D", "", v or "")


# ---------- GET ----------
def handle_get(h, path: str, query: str) -> bool:
    """Return True if handled. Called by hub_server only when enabled()."""
    svc = service()
    if path == "/login" and not authed(h):
        return _reply(h, 302, {}, location=LOGIN_PAGE)
    if path == "/login" and authed(h):
        return _reply(h, 302, {}, location=AFTER_LOGIN)
    if path == "/logout":
        tok = _cookie(h, SESSION_COOKIE)
        if tok:
            svc.logout(tok)
        return _reply(h, 302, {}, cookies=[_clear(SESSION_COOKIE), _clear(PENDING_COOKIE)], location=LOGIN_PAGE)
    r = _route(path)
    if r is None:
        return False
    qs = urllib.parse.parse_qs(query or "")
    if r == "csrf":
        tok = _cookie(h, CSRF_COOKIE) or secrets.token_urlsafe(32)
        return _reply(h, 200, {"csrf": tok}, cookies=[na.cookie_header(CSRF_COOKIE, tok, 3600)])
    m = re.fullmatch(r"oidc/(apple|google)/(start|callback)", r)
    if m:
        try:
            if m.group(2) == "start":
                state, nonce = secrets.token_urlsafe(24), secrets.token_urlsafe(24)
                return _reply(h, 302, {}, location=svc.oidc_authorize_url(m.group(1), state, nonce))
            svc.oidc_callback(m.group(1), (qs.get("code") or [""])[0], (qs.get("state") or [""])[0])
        except na.NotConfigured:
            svc.audit.record("oidc_unavailable", USER, False, provider=m.group(1), ip=_ip(h))
            return _reply(h, 501, {"ok": False, "error": "not_configured"})
    if r == "link":
        try:
            pending = svc.verify_magic_link((qs.get("t") or [""])[0], ip=_ip(h))
        except na.AuthError:
            return _reply(h, 302, {}, location=LOGIN_PAGE + "&err=link")
        return _reply(h, 302, {}, cookies=[na.cookie_header(PENDING_COOKIE, pending, na.OTP_TTL)],
                      location=LOGIN_PAGE + "&step=2&first=email")
    return _reply(h, 404, {"ok": False, "error": "not_found"})


# ---------- POST ----------
def handle_post(h, path: str, raw: bytes) -> bool:
    """Return True if handled (auth routes, CSRF failures, disabled legacy login)."""
    svc = service()
    if path in ("/api/login", "/login", "/api/create-account"):
        return _reply(h, 410, {"ok": False, "error": "password login disabled; use two-factor sign-in"})
    if not csrf_ok(h):
        svc.audit.record("csrf_reject", USER, False, path=path, ip=_ip(h))
        return _reply(h, 403, {"ok": False, "error": "csrf"})
    r = _route(path)
    if r is None:
        if path in ("/logout", "/api/logout"):
            r = "logout"
        else:
            return False  # protected route: caller continues (and checks authed())
    try:
        data = json.loads(raw.decode() or "{}") if raw else {}
    except (json.JSONDecodeError, UnicodeDecodeError):
        return _reply(h, 400, {"ok": False, "error": "bad_json"})
    ip = _ip(h)
    try:
        if r == "otp/send":
            ch, to = str(data.get("channel", "")), str(data.get("to", ""))
            allowed = (ch == "sms" and _digits(to) and _digits(to) == _digits(os.environ.get("NIMITZ_ALLOWED_PHONE", ""))) or \
                      (ch == "email" and to.strip().lower() and to.strip().lower() == os.environ.get("NIMITZ_ALLOWED_EMAIL", "").strip().lower())
            if allowed:
                svc.send_otp(USER, ch, ip=ip)
                kind, _, val = svc.outbox.pop()
                if kind == "email":
                    val = "/auth/link?t=" + val
                _deliver(kind, to, val)
            else:
                svc.audit.record("otp_send_unknown", USER, False, channel=ch, ip=ip)
            return _reply(h, 200, {"ok": True})  # same reply either way: no enumeration
        if r == "otp/verify":
            pending = svc.verify_sms(USER, str(data.get("code", "")), ip=ip)
            return _reply(h, 200, {"ok": True, "step": 2}, cookies=[na.cookie_header(PENDING_COOKIE, pending, na.OTP_TTL)])
        if r == "totp/verify":
            tok = svc.verify_totp(_cookie(h, PENDING_COOKIE) or "", str(data.get("code", "")), ip=ip)
            return _reply(h, 200, {"ok": True, "next": AFTER_LOGIN},
                          cookies=[na.cookie_header(SESSION_COOKIE, tok), _clear(PENDING_COOKIE)])
        if r == "webauthn/options":
            if not _cookie(h, PENDING_COOKIE):
                return _reply(h, 401, {"ok": False, "error": "no_pending"})
            return _reply(h, 200, svc.webauthn_options(USER))
        if r == "webauthn/verify":
            svc.verify_webauthn(_cookie(h, PENDING_COOKIE) or "", data, ip=ip)
        if r == "logout":
            tok = _cookie(h, SESSION_COOKIE)
            if tok:
                svc.logout(tok)
            return _reply(h, 200, {"ok": True}, cookies=[_clear(SESSION_COOKIE), _clear(PENDING_COOKIE)])
    except na.NotConfigured:
        return _reply(h, 501, {"ok": False, "error": "not_configured"})
    except na.AuthError as e:
        code = {"rate_limited": 429, "locked": 423}.get(str(e), 401)
        return _reply(h, code, {"ok": False, "error": str(e)})
    return _reply(h, 404, {"ok": False, "error": "not_found"})

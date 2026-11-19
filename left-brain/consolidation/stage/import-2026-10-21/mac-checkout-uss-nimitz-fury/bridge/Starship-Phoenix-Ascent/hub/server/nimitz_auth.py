"""USS-NIMITZ-FURY authentication core (server-side stubs + real security primitives).

Flow: first factor (Apple OIDC | Google OIDC | SMS OTP | email magic link)
      -> mandatory second factor (WebAuthn passkey | TOTP) -> AAL2 session.

Secrets come from the environment ONLY (never committed):
  NIMITZ_DATA_KEY        base64 32-byte key for AES-256-GCM at rest
  NIMITZ_SESSION_PEPPER  HMAC pepper for session/OTP hashes
  NIMITZ_APPLE_CLIENT_ID / NIMITZ_GOOGLE_CLIENT_ID / NIMITZ_GOOGLE_CLIENT_SECRET
  NIMITZ_SMS_PROVIDER_URL / NIMITZ_MAIL_FROM
Provider network calls (OIDC token exchange, SMS/email delivery, WebAuthn attestation
verification) are deliberately stubbed: they raise NotConfigured until wired.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import secrets
import struct
import time
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional

FIRST_FACTORS = ("apple", "google", "sms", "email")
SECOND_FACTORS = ("webauthn", "totp")
SESSION_TTL = 15 * 60          # idle 15 min (NIST 800-63B AAL2 allows <=30 min idle)
SESSION_ABSOLUTE = 12 * 3600   # absolute 12 h re-auth
OTP_TTL = 5 * 60
OTP_DIGITS = 6
MAX_ATTEMPTS = 5               # lockout after 5 failures
LOCKOUT_SECONDS = 15 * 60
RATE_WINDOW = 60
RATE_MAX = 10                  # 10 requests / minute / key
MIN_TLS = "TLSv1.3"


class NotConfigured(RuntimeError):
    """Provider integration not wired (no env secrets / network stub)."""


class AuthError(Exception):
    pass


def env_secret(name: str) -> bytes:
    v = os.environ.get(name)
    if not v:
        raise NotConfigured(f"{name} not set in environment")
    return v.encode()


def _pepper() -> bytes:
    try:
        return env_secret("NIMITZ_SESSION_PEPPER")
    except NotConfigured:
        # Per-process random pepper: safe default, sessions just don't survive restart.
        global _EPHEMERAL
        try:
            return _EPHEMERAL
        except NameError:
            _EPHEMERAL = secrets.token_bytes(32)
            return _EPHEMERAL


def h(value: str) -> str:
    return hmac.new(_pepper(), value.encode(), hashlib.sha256).hexdigest()


# ---------- AES-256-GCM at rest ----------
def _data_key(key: Optional[bytes] = None) -> bytes:
    k = key if key is not None else base64.b64decode(env_secret("NIMITZ_DATA_KEY"))
    if len(k) != 32:
        raise AuthError("AES-256 requires a 32-byte key")
    return k


def encrypt(plaintext: bytes, aad: bytes = b"nimitz", key: Optional[bytes] = None) -> bytes:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    nonce = secrets.token_bytes(12)
    return b"v1" + nonce + AESGCM(_data_key(key)).encrypt(nonce, plaintext, aad)


def decrypt(blob: bytes, aad: bytes = b"nimitz", key: Optional[bytes] = None) -> bytes:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    if blob[:2] != b"v1":
        raise AuthError("unknown ciphertext version")
    return AESGCM(_data_key(key)).decrypt(blob[2:14], blob[14:], aad)


# ---------- TOTP (RFC 6238, SHA-1, 30 s, 6 digits) ----------
def totp_new_secret() -> str:
    return base64.b32encode(secrets.token_bytes(20)).decode().rstrip("=")


def totp_code(secret_b32: str, at: Optional[float] = None, step: int = 30) -> str:
    pad = "=" * (-len(secret_b32) % 8)
    key = base64.b32decode(secret_b32 + pad)
    counter = int((at if at is not None else time.time()) // step)
    mac = hmac.new(key, struct.pack(">Q", counter), hashlib.sha1).digest()
    off = mac[-1] & 0x0F
    num = (struct.unpack(">I", mac[off:off + 4])[0] & 0x7FFFFFFF) % 10 ** OTP_DIGITS
    return str(num).zfill(OTP_DIGITS)


def totp_verify(secret_b32: str, code: str, at: Optional[float] = None, window: int = 1) -> bool:
    t = at if at is not None else time.time()
    return any(hmac.compare_digest(totp_code(secret_b32, t + i * 30), code) for i in range(-window, window + 1))


# ---------- rate limit + lockout + audit ----------
class RateLimiter:
    def __init__(self, max_hits: int = RATE_MAX, window: int = RATE_WINDOW, clock: Callable[[], float] = time.time):
        self.max, self.window, self.clock, self.hits = max_hits, window, clock, {}

    def allow(self, key: str) -> bool:
        now = self.clock()
        q = [t for t in self.hits.get(key, []) if now - t < self.window]
        ok = len(q) < self.max
        if ok:
            q.append(now)
        self.hits[key] = q
        return ok


class Lockout:
    def __init__(self, clock: Callable[[], float] = time.time):
        self.clock, self.fails, self.until = clock, {}, {}

    def locked(self, user: str) -> bool:
        return self.until.get(user, 0) > self.clock()

    def fail(self, user: str) -> None:
        n = self.fails.get(user, 0) + 1
        self.fails[user] = n
        if n >= MAX_ATTEMPTS:
            self.until[user] = self.clock() + LOCKOUT_SECONDS
            self.fails[user] = 0

    def success(self, user: str) -> None:
        self.fails.pop(user, None)


class AuditLog:
    """Append-only, hash-chained JSON lines (tamper-evident). No secrets/OTPs logged."""

    def __init__(self, path: Optional[str] = None):
        self.path, self.events, self.prev = path, [], "0" * 64

    def record(self, event: str, user: str, ok: bool, **meta) -> dict:
        meta = {k: v for k, v in meta.items() if k not in ("code", "token", "secret", "password")}
        e = {"ts": int(time.time()), "event": event, "user_h": h(user)[:16], "ok": ok, **meta, "prev": self.prev}
        e["hash"] = hashlib.sha256(json.dumps(e, sort_keys=True).encode()).hexdigest()
        self.prev = e["hash"]
        self.events.append(e)
        if self.path:
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(json.dumps(e) + "\n")
        return e

    def verify_chain(self) -> bool:
        prev = "0" * 64
        for e in self.events:
            body = {k: v for k, v in e.items() if k != "hash"}
            if body["prev"] != prev or hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != e["hash"]:
                return False
            prev = e["hash"]
        return True


# ---------- sessions ----------
@dataclass
class Session:
    user: str
    created: float
    seen: float
    aal: int = 1
    first: str = ""
    second: str = ""
    csrf: str = field(default_factory=lambda: secrets.token_urlsafe(32))


def cookie_header(name: str, tok: str, max_age: int = SESSION_TTL) -> str:
    # __Host- prefix: Secure, Path=/, no Domain -> cannot be set by subdomains.
    return f"__Host-{name}={tok}; Path=/; Max-Age={max_age}; HttpOnly; Secure; SameSite=Strict"


SECURITY_HEADERS = {
    "Strict-Transport-Security": "max-age=63072000; includeSubDomains; preload",
    "Content-Security-Policy": "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=(), publickey-credentials-get=(self)",
}


def tls_context(cert: str, key: str):
    import ssl
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    ctx.load_cert_chain(cert, key)
    return ctx


class AuthService:
    def __init__(self, clock: Callable[[], float] = time.time, audit: Optional[AuditLog] = None):
        self.clock = clock
        self.rate = RateLimiter(clock=clock)
        self.lock = Lockout(clock=clock)
        self.audit = audit or AuditLog()
        self.otps: Dict[str, tuple] = {}       # h(user) -> (h(code), expires, channel)
        self.links: Dict[str, tuple] = {}      # h(token) -> (user, expires)
        self.pending: Dict[str, Session] = {}  # h(tok) -> AAL1 session awaiting 2nd factor
        self.sessions: Dict[str, Session] = {}
        self.totp_secrets: Dict[str, str] = {}
        self.outbox: List[tuple] = []           # stub delivery (tests / dev); real: SMS/mail provider

    def _guard(self, user: str, ip: str):
        if not self.rate.allow(f"{ip}|{user}"):
            self.audit.record("rate_limited", user, False, ip=ip)
            raise AuthError("rate_limited")
        if self.lock.locked(user):
            self.audit.record("locked", user, False, ip=ip)
            raise AuthError("locked")

    # --- first factors ---
    def oidc_authorize_url(self, provider: str, state: str, nonce: str) -> str:
        if provider not in ("apple", "google"):
            raise AuthError("bad_provider")
        cid = env_secret(f"NIMITZ_{provider.upper()}_CLIENT_ID").decode()
        base = {"apple": "https://appleid.apple.com/auth/authorize",
                "google": "https://accounts.google.com/o/oauth2/v2/auth"}[provider]
        from urllib.parse import urlencode
        return base + "?" + urlencode({"client_id": cid, "response_type": "code", "scope": "openid email",
                                        "state": state, "nonce": nonce, "code_challenge_method": "S256"})

    def oidc_callback(self, provider: str, code: str, state: str):
        raise NotConfigured("OIDC token exchange + id_token signature check not wired (stub)")

    def send_otp(self, user: str, channel: str, ip: str = "-") -> None:
        if channel not in ("sms", "email"):
            raise AuthError("bad_channel")
        self._guard(user, ip)
        if channel == "email":
            tok = secrets.token_urlsafe(32)
            self.links[h(tok)] = (user, self.clock() + OTP_TTL)
            self.outbox.append(("email", user, tok))
        else:
            code = str(secrets.randbelow(10 ** OTP_DIGITS)).zfill(OTP_DIGITS)
            self.otps[h(user)] = (h(code), self.clock() + OTP_TTL, channel)
            self.outbox.append(("sms", user, code))
        self.audit.record("otp_sent", user, True, channel=channel, ip=ip)

    def _start_pending(self, user: str, first: str) -> str:
        tok = secrets.token_urlsafe(32)
        now = self.clock()
        self.pending[h(tok)] = Session(user, now, now, aal=1, first=first)
        return tok

    def verify_sms(self, user: str, code: str, ip: str = "-") -> str:
        self._guard(user, ip)
        rec = self.otps.get(h(user))
        if not rec or rec[1] < self.clock() or not hmac.compare_digest(rec[0], h(code)):
            self.lock.fail(user)
            self.audit.record("sms_verify", user, False, ip=ip)
            raise AuthError("invalid_code")
        del self.otps[h(user)]  # single use
        self.audit.record("sms_verify", user, True, ip=ip)
        return self._start_pending(user, "sms")

    def verify_magic_link(self, token: str, ip: str = "-") -> str:
        rec = self.links.pop(h(token), None)  # single use
        if not rec or rec[1] < self.clock():
            self.audit.record("link_verify", "?", False, ip=ip)
            raise AuthError("invalid_link")
        self.audit.record("link_verify", rec[0], True, ip=ip)
        return self._start_pending(rec[0], "email")

    # --- second factors (mandatory) ---
    def enroll_totp(self, user: str) -> str:
        s = totp_new_secret()
        self.totp_secrets[user] = s  # production: store encrypt(s) via AES-256-GCM
        return s

    def verify_totp(self, pending_tok: str, code: str, ip: str = "-") -> str:
        p = self.pending.get(h(pending_tok))
        if not p:
            raise AuthError("no_pending")
        self._guard(p.user, ip)
        sec = self.totp_secrets.get(p.user)
        if not sec or not totp_verify(sec, code, self.clock()):
            self.lock.fail(p.user)
            self.audit.record("totp_verify", p.user, False, ip=ip)
            raise AuthError("invalid_code")
        return self._promote(pending_tok, "totp", ip)

    def webauthn_options(self, user: str) -> dict:
        return {"challenge": base64.urlsafe_b64encode(secrets.token_bytes(32)).decode().rstrip("="),
                "rpId": os.environ.get("NIMITZ_RP_ID", "localhost"), "userVerification": "required",
                "timeout": 60000}

    def verify_webauthn(self, pending_tok: str, assertion: dict, ip: str = "-") -> str:
        raise NotConfigured("WebAuthn assertion verification (COSE sig, signCount, origin) not wired (stub)")

    def _promote(self, pending_tok: str, second: str, ip: str) -> str:
        p = self.pending.pop(h(pending_tok))
        self.lock.success(p.user)
        tok = secrets.token_urlsafe(32)   # rotate token on privilege change (no fixation)
        now = self.clock()
        self.sessions[h(tok)] = Session(p.user, now, now, aal=2, first=p.first, second=second)
        self.audit.record("login", p.user, True, first=p.first, second=second, ip=ip)
        return tok

    # --- session checks ---
    def session(self, tok: Optional[str]) -> Optional[Session]:
        if not tok:
            return None
        s = self.sessions.get(h(tok))
        now = self.clock()
        if not s or now - s.seen > SESSION_TTL or now - s.created > SESSION_ABSOLUTE:
            self.sessions.pop(h(tok or ""), None)
            return None
        s.seen = now
        return s

    def check_csrf(self, tok: str, header_value: Optional[str]) -> bool:
        s = self.session(tok)
        return bool(s and header_value and hmac.compare_digest(s.csrf, header_value))

    def logout(self, tok: str) -> None:
        s = self.sessions.pop(h(tok), None)
        if s:
            self.audit.record("logout", s.user, True)

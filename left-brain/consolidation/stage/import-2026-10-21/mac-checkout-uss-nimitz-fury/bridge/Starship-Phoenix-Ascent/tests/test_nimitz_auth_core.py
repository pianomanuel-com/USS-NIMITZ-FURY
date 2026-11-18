"""Unit tests for hub/server/nimitz_auth.py security primitives."""
import base64
import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hub" / "server"))
import nimitz_auth as na  # noqa: E402


class Clock:
    def __init__(self): self.t = 1_760_000_000.0
    def __call__(self): return self.t


class AuthCoreTests(unittest.TestCase):
    def setUp(self):
        self.clock = Clock()
        self.svc = na.AuthService(clock=self.clock)

    def test_totp_rfc6238_vector(self):
        secret = base64.b32encode(b"12345678901234567890").decode()
        self.assertEqual(na.totp_code(secret, 59), "287082")
        self.assertTrue(na.totp_verify(secret, "287082", 59))
        self.assertFalse(na.totp_verify(secret, "000000", 59))

    def test_sms_then_totp_gives_aal2_session(self):
        self.svc.send_otp("cap", "sms")
        code = self.svc.outbox[-1][2]
        pending = self.svc.verify_sms("cap", code)
        self.assertIsNone(self.svc.session(pending), "AAL1 token must not be a session")
        sec = self.svc.enroll_totp("cap")
        tok = self.svc.verify_totp(pending, na.totp_code(sec, self.clock()))
        s = self.svc.session(tok)
        self.assertEqual((s.aal, s.first, s.second), (2, "sms", "totp"))
        self.assertNotEqual(tok, pending)

    def test_otp_single_use_and_expiry(self):
        self.svc.send_otp("cap", "sms")
        code = self.svc.outbox[-1][2]
        self.svc.verify_sms("cap", code)
        with self.assertRaises(na.AuthError):
            self.svc.verify_sms("cap", code)
        self.svc.send_otp("cap", "sms")
        code = self.svc.outbox[-1][2]
        self.clock.t += na.OTP_TTL + 1
        with self.assertRaises(na.AuthError):
            self.svc.verify_sms("cap", code)

    def test_magic_link_single_use(self):
        self.svc.send_otp("cap@example.com", "email")
        tok = self.svc.outbox[-1][2]
        self.assertTrue(self.svc.verify_magic_link(tok))
        with self.assertRaises(na.AuthError):
            self.svc.verify_magic_link(tok)

    def test_lockout_after_max_attempts(self):
        self.svc.send_otp("eve", "sms")
        for _ in range(na.MAX_ATTEMPTS):
            with self.assertRaises(na.AuthError):
                self.svc.verify_sms("eve", "xxxxxx", ip=f"10.0.0.{_}")
        self.assertTrue(self.svc.lock.locked("eve"))
        self.clock.t += na.LOCKOUT_SECONDS + 1
        self.assertFalse(self.svc.lock.locked("eve"))

    def test_rate_limit(self):
        rl = na.RateLimiter(max_hits=3, window=60, clock=self.clock)
        self.assertEqual([rl.allow("k") for _ in range(4)], [True, True, True, False])
        self.clock.t += 61
        self.assertTrue(rl.allow("k"))

    def test_session_idle_ttl_and_csrf(self):
        self.svc.send_otp("cap", "sms")
        p = self.svc.verify_sms("cap", self.svc.outbox[-1][2])
        sec = self.svc.enroll_totp("cap")
        tok = self.svc.verify_totp(p, na.totp_code(sec, self.clock()))
        csrf = self.svc.session(tok).csrf
        self.assertTrue(self.svc.check_csrf(tok, csrf))
        self.assertFalse(self.svc.check_csrf(tok, "nope"))
        self.clock.t += na.SESSION_TTL + 1
        self.assertIsNone(self.svc.session(tok))

    def test_cookie_flags(self):
        c = na.cookie_header("nimitz", "abc")
        for flag in ("__Host-", "HttpOnly", "Secure", "SameSite=Strict", "Path=/"):
            self.assertIn(flag, c)
        self.assertNotIn("Domain=", c)

    def test_audit_chain_no_secrets(self):
        self.svc.send_otp("cap", "sms")
        self.svc.audit.record("x", "cap", True, code="123456", token="t")
        self.assertTrue(self.svc.audit.verify_chain())
        for e in self.svc.audit.events:
            self.assertNotIn("code", e); self.assertNotIn("token", e)
        self.svc.audit.events[0]["ok"] = False
        self.assertFalse(self.svc.audit.verify_chain())

    def test_aes_256_gcm_roundtrip(self):
        try:
            import cryptography  # noqa: F401
        except ImportError:
            self.skipTest("cryptography not installed")
        key = os.urandom(32)
        blob = na.encrypt(b"secret", key=key)
        self.assertEqual(na.decrypt(blob, key=key), b"secret")
        with self.assertRaises(Exception):
            na.decrypt(blob[:-1] + bytes([blob[-1] ^ 1]), key=key)
        with self.assertRaises(na.AuthError):
            na.encrypt(b"x", key=os.urandom(16))

    def test_tls13_min_and_providers_stubbed(self):
        self.assertEqual(na.MIN_TLS, "TLSv1.3")
        with self.assertRaises(na.NotConfigured):
            self.svc.oidc_callback("google", "c", "s")
        with self.assertRaises(na.NotConfigured):
            self.svc.verify_webauthn("p", {})


if __name__ == "__main__":
    unittest.main()

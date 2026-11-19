"""hub_server.py with the NIMITZ_AUTH_ENABLED flag off (legacy unchanged) and on (AAL2 gate)."""
import http.client
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

SRV = Path(__file__).resolve().parent.parent / "hub" / "server"
sys.path.insert(0, str(SRV))
_TMP = tempfile.mkdtemp(prefix="nimitz-hub-")
os.environ.setdefault("HUB_ROOT", _TMP)
os.environ.setdefault("HUB_SEC_DB", os.path.join(_TMP, "security.db"))
os.environ.setdefault("HUB_SESSIONS_DB", os.path.join(_TMP, "sessions.db"))
with mock.patch.dict(os.environ, {"HOME": _TMP}):
    import hub_server  # noqa: E402
import nimitz_auth as na  # noqa: E402
import nimitz_gate  # noqa: E402

TOTP = "JBSWY3DPEHPK3PXP"


class Clock:
    def __init__(self): self.t = 1_760_000_000.0
    def __call__(self): return self.t


class HubCase(unittest.TestCase):
    env = {}

    def setUp(self):
        self.envp = mock.patch.dict(os.environ, {"HOME": _TMP, **self.env}, clear=False)
        self.envp.start()
        if "NIMITZ_AUTH_ENABLED" not in self.env:
            os.environ.pop("NIMITZ_AUTH_ENABLED", None)
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), hub_server.HubHandler)
        self.httpd.is_ssl = True  # handler logic only; transport is plain in tests
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        self.jar = {}

    def tearDown(self):
        self.httpd.shutdown(); self.httpd.server_close(); self.envp.stop()

    def req(self, method, path, body=None, headers=None, csrf=False):
        c = http.client.HTTPConnection("127.0.0.1", self.httpd.server_address[1], timeout=5)
        h = dict(headers or {})
        if self.jar:
            h["Cookie"] = "; ".join(f"{k}={v}" for k, v in self.jar.items())
        if csrf:
            h["X-CSRF-Token"] = self.jar.get("__Host-nimitz_csrf", "")
        data = json.dumps(body).encode() if isinstance(body, dict) else body
        if data is not None:
            h["Content-Type"] = "application/json"
        c.request(method, path, body=data, headers=h)
        r = c.getresponse(); raw = r.read()
        for k, v in r.getheaders():
            if k.lower() == "set-cookie":
                name, val = v.split(";")[0].split("=", 1)
                if "Max-Age=0" in v: self.jar.pop(name, None)
                else: self.jar[name] = val
        r.body = raw
        return r


class FlagOffLegacyTests(HubCase):
    def test_flag_default_off(self):
        self.assertFalse(nimitz_gate.enabled())

    def test_gate_never_consulted_when_off(self):
        boom = mock.Mock(side_effect=AssertionError("gate called while off"))
        with mock.patch.multiple(nimitz_gate, handle_get=boom, handle_post=boom, authed=boom,
                                 is_public=boom, add_security_headers=boom):
            r = self.req("GET", "/login")
            self.assertEqual(r.status, 200)
            r = self.req("POST", "/api/login", {"password": "wrong"})
            self.assertIn(r.status, (401, 429))
            r = self.req("GET", "/auth/csrf")
            self.assertNotEqual(r.status, 200)  # /auth/* does not exist in legacy mode
        boom.assert_not_called()

    def test_legacy_login_response_unchanged(self):
        r = self.req("GET", "/login")
        self.assertEqual(r.status, 200)
        self.assertIsNone(r.getheader("Strict-Transport-Security"))
        self.assertIsNone(r.getheader("Content-Security-Policy"))
        self.assertNotIn(b"nimitz", r.body.lower())
        r = self.req("GET", "/site/app.html")
        self.assertEqual(r.status, 302)
        self.assertTrue(r.getheader("Location").startswith("/login?next="))

    def test_hub_server_diff_is_flag_guarded(self):
        src = (SRV / "hub_server.py").read_text(encoding="utf-8")
        for line in src.splitlines():
            if "nimitz_gate." in line and "import" not in line:
                self.assertIn("nimitz_gate.enabled()", line + src[src.find(line) - 200:src.find(line)])


class FlagOnGateTests(HubCase):
    env = {"NIMITZ_AUTH_ENABLED": "1", "NIMITZ_TOTP_SECRET": TOTP,
           "NIMITZ_ALLOWED_PHONE": "+1 555 0100", "NIMITZ_ALLOWED_EMAIL": "cap@example.com",
           "NIMITZ_AUDIT_LOG": os.path.join(_TMP, "audit.jsonl")}

    def setUp(self):
        super().setUp()
        self.clock = Clock()
        self.svc = na.AuthService(clock=self.clock)
        self.svc.totp_secrets[nimitz_gate.USER] = TOTP
        nimitz_gate.reset(self.svc)
        self.outbox = os.path.join(_TMP, "outbox.txt")
        os.environ["NIMITZ_DEV_OUTBOX"] = self.outbox
        if os.path.exists(self.outbox): os.remove(self.outbox)

    def tearDown(self):
        nimitz_gate.reset(None); super().tearDown()

    def last_code(self):
        return Path(self.outbox).read_text().strip().splitlines()[-1].split("\t")[2]

    def sms_first_factor(self):
        self.req("GET", "/auth/csrf")
        self.assertEqual(self.req("POST", "/auth/otp/send", {"channel": "sms", "to": "+15550100"}, csrf=True).status, 200)
        r = self.req("POST", "/auth/otp/verify", {"code": self.last_code()}, csrf=True)
        self.assertEqual(r.status, 200, r.body)
        self.assertIn("__Host-nimitz_pending", self.jar)

    def full_login(self):
        self.sms_first_factor()
        r = self.req("POST", "/auth/totp/verify", {"code": na.totp_code(TOTP, self.clock())}, csrf=True)
        self.assertEqual(r.status, 200, r.body)
        self.assertEqual(json.loads(r.body)["next"], "/site/captains-chair.html")
        return r

    def test_login_redirects_to_new_page_and_legacy_password_disabled(self):
        r = self.req("GET", "/login")
        self.assertEqual((r.status, r.getheader("Location")), (302, "/site/login.html?auth=hub"))
        self.req("GET", "/auth/csrf")
        self.assertEqual(self.req("POST", "/api/login", {"password": "x"}, csrf=True).status, 410)

    def test_security_headers_present(self):
        r = self.req("GET", "/auth/csrf")
        for h in ("Strict-Transport-Security", "Content-Security-Policy", "Referrer-Policy", "X-Content-Type-Options"):
            self.assertIsNotNone(r.getheader(h), h)
        self.assertIn("frame-ancestors 'none'", r.getheader("Content-Security-Policy"))

    def test_mfa_required_first_factor_alone_is_not_a_session(self):
        self.sms_first_factor()
        r = self.req("GET", "/site/captains-chair.html")
        self.assertEqual(r.status, 302)
        self.assertEqual(self.req("GET", "/api/links").status, 401)

    def test_full_login_sets_hardened_cookie_and_grants_access(self):
        self.sms_first_factor()
        c = http.client.HTTPConnection("127.0.0.1", self.httpd.server_address[1], timeout=5)
        c.request("POST", "/auth/totp/verify", body=json.dumps({"code": na.totp_code(TOTP, self.clock())}),
                  headers={"Content-Type": "application/json", "X-CSRF-Token": self.jar["__Host-nimitz_csrf"],
                           "Cookie": "; ".join(f"{k}={v}" for k, v in self.jar.items())})
        r = c.getresponse(); r.read()
        cookie = [v for k, v in r.getheaders() if k.lower() == "set-cookie" and v.startswith("__Host-nimitz=")][0]
        for f in ("HttpOnly", "Secure", "SameSite=Strict", "Path=/", f"Max-Age={na.SESSION_TTL}"):
            self.assertIn(f, cookie)
        self.jar["__Host-nimitz"] = cookie.split(";")[0].split("=", 1)[1]
        self.assertTrue(nimitz_gate.service().session(self.jar["__Host-nimitz"]))

    def test_wrong_totp_rejected(self):
        self.sms_first_factor()
        r = self.req("POST", "/auth/totp/verify", {"code": "000000"}, csrf=True)
        self.assertEqual(r.status, 401)
        self.assertNotIn("__Host-nimitz", self.jar)

    def test_lockout_after_five_failures(self):
        self.req("GET", "/auth/csrf")
        self.req("POST", "/auth/otp/send", {"channel": "sms", "to": "+15550100"}, csrf=True)
        codes = [self.req("POST", "/auth/otp/verify", {"code": "999999"}, csrf=True).status for _ in range(5)]
        self.assertEqual(codes, [401] * 5)
        r = self.req("POST", "/auth/otp/verify", {"code": self.last_code()}, csrf=True)
        self.assertEqual(r.status, 423)
        self.clock.t += na.LOCKOUT_SECONDS + 1
        self.req("POST", "/auth/otp/send", {"channel": "sms", "to": "+15550100"}, csrf=True)
        self.assertEqual(self.req("POST", "/auth/otp/verify", {"code": self.last_code()}, csrf=True).status, 200)

    def test_rate_limit(self):
        self.req("GET", "/auth/csrf")
        st = [self.req("POST", "/auth/otp/send", {"channel": "sms", "to": "+15550100"}, csrf=True) for _ in range(na.RATE_MAX + 1)]
        self.assertEqual([x.status for x in st[:-1]], [200] * na.RATE_MAX)
        self.assertEqual(st[-1].status, 429)
        self.assertTrue(any(e["event"] == "rate_limited" for e in self.svc.audit.events))  

    def test_csrf_rejection(self):
        self.req("GET", "/auth/csrf")
        self.assertEqual(self.req("POST", "/auth/otp/send", {"channel": "sms", "to": "+15550100"}).status, 403)
        r = self.req("POST", "/auth/otp/send", {"channel": "sms", "to": "+15550100"},
                     headers={"X-CSRF-Token": "forged"})
        self.assertEqual(r.status, 403)
        self.full_login()
        self.assertEqual(self.req("POST", "/api/links/add", {"url": "https://x.example"}).status, 403)
        self.assertTrue(any(e["event"] == "csrf_reject" for e in self.svc.audit.events))

    def test_session_idle_expiry(self):
        self.full_login()
        tok = self.jar["__Host-nimitz"]
        self.assertTrue(nimitz_gate.service().session(tok))
        self.clock.t += na.SESSION_TTL + 1
        r = self.req("GET", "/site/captains-chair.html")
        self.assertEqual(r.status, 302)
        self.assertEqual(self.req("GET", "/api/links").status, 401)

    def test_unknown_phone_gets_same_reply_and_no_code(self):
        self.req("GET", "/auth/csrf")
        r = self.req("POST", "/auth/otp/send", {"channel": "sms", "to": "+19998887777"}, csrf=True)
        self.assertEqual(r.status, 200)
        self.assertFalse(os.path.exists(self.outbox))

    def test_magic_link_then_totp(self):
        self.req("GET", "/auth/csrf")
        self.req("POST", "/api/auth/otp/send", {"channel": "email", "to": "cap@example.com"}, csrf=True)
        link = self.last_code()
        r = self.req("GET", link)
        self.assertEqual(r.status, 302)
        self.assertIn("step=2", r.getheader("Location"))
        self.assertEqual(self.req("GET", link).status, 302)  # reuse -> error redirect
        r = self.req("POST", "/api/auth/totp/verify", {"code": na.totp_code(TOTP, self.clock())}, csrf=True)
        self.assertEqual(r.status, 200)

    def test_stubs_report_not_configured(self):
        self.assertEqual(self.req("GET", "/auth/oidc/google/start").status, 501)
        self.req("GET", "/auth/csrf")
        self.sms_first_factor()
        self.assertEqual(self.req("POST", "/auth/webauthn/options", {}, csrf=True).status, 200)
        self.assertEqual(self.req("POST", "/auth/webauthn/verify", {}, csrf=True).status, 501)

    def test_logout_revokes(self):
        self.full_login()
        tok = self.jar["__Host-nimitz"]
        self.assertEqual(self.req("POST", "/auth/logout", {}, csrf=True).status, 200)
        self.assertIsNone(nimitz_gate.service().session(tok))

    def test_audit_has_no_codes(self):
        self.full_login()
        log = json.dumps(self.svc.audit.events)
        self.assertNotIn(TOTP, log)
        self.assertTrue(self.svc.audit.verify_chain())


if __name__ == "__main__":
    unittest.main()

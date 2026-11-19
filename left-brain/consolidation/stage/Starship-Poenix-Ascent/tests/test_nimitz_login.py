"""Static checks for the USS-NIMITZ-FURY two-step sign-in page and Captain's Chair."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"


class NimitzLoginTests(unittest.TestCase):
    def setUp(self):
        self.html = (SITE / "login.html").read_text(encoding="utf-8")
        self.js = (SITE / "nimitz-auth.js").read_text(encoding="utf-8")

    def test_no_password_field_or_inline_script(self):
        self.assertNotRegex(self.html, r'type=["\']password')
        for tag in re.findall(r"<script[^>]*>", self.html):
            self.assertIn("src=", tag)

    def test_four_first_factors_offered(self):
        for m in ("apple", "google", "sms", "email"):
            self.assertIn(f'data-method="{m}"', self.html)
        self.assertIn("Sign in with Apple", self.html)
        self.assertIn("Sign in with Google", self.html)
        self.assertIn('autocomplete="one-time-code"', self.html)

    def test_second_factor_mandatory_step(self):
        self.assertIn('id="step2"', self.html)
        self.assertRegex(self.html, r'id="step2"[^>]*hidden')
        for m in ("webauthn", "totp"):
            self.assertIn(f'data-mfa="{m}"', self.html)
        self.assertIn("Finish step 1 first", self.js)
        self.assertIn('userVerification: "required"', self.js)

    def test_csrf_header_on_posts(self):
        self.assertIn("X-CSRF-Token", self.js)
        self.assertIn('credentials: "same-origin"', self.js)

    def test_accessibility_basics(self):
        for s in ('lang="en"', 'name="viewport"', 'role="status"', 'class="skip"', "<legend>", 'aria-live="polite"'):
            self.assertIn(s, self.html)
        for i in re.findall(r'<input[^>]*id="([a-z]+)"', self.html):
            self.assertIn(f'for="{i}"', self.html, i) if i not in () else None

    def test_routes_only_to_known_pages(self):
        self.assertIn('ALLOWED = ["captains-chair.html", "app.html", "index.html"]', self.js)
        for target in ("captains-chair.html", "app.html", "index.html"):
            self.assertTrue((SITE / target).exists(), target)

    def test_legal_links_on_start_page(self):
        self.assertIn('href="legal.html"', self.html)
        legal = (SITE / "legal.html").read_text(encoding="utf-8")
        for anchor in ('id="privacy"', 'id="terms"', 'id="ip"', "&copy;"):
            self.assertIn(anchor, legal)

    def test_no_secrets_in_client(self):
        for f in ("nimitz-auth.js", "captains-chair.js"):
            self.assertNotRegex((SITE / f).read_text(encoding="utf-8"),
                                r"(?i)(api[_-]?key|secret\s*[:=]|password\s*[:=]|bearer\s)")

    def test_pwa_manifest_and_sw(self):
        m = json.loads((SITE / "manifest-nimitz.json").read_text(encoding="utf-8"))
        self.assertEqual(m["start_url"], "./login.html")
        sw = (SITE / "sw.js").read_text(encoding="utf-8")
        for f in ("./login.html", "./legal.html"):
            self.assertIn(f, sw)
        # The Captain's Chair is an authenticated page: it must NOT be
        # pre-cached. A pre-cache fetch made before sign-in is redirected to
        # the login page by the gate, and caching that response under the
        # Chair's URL would serve the login UI in its place (Codex P1).
        for f in ("./captains-chair.html", "./captains-chair.js"):
            self.assertNotIn(f, sw)

    def test_security_doc_maps_frameworks(self):
        doc = (ROOT / "docs" / "SECURITY-AUTH.md").read_text(encoding="utf-8")
        for s in ("800-63B", "AAL2", "164.312", "FFIEC", "AES-256-GCM", "TLS 1.3", "external audit"):
            self.assertIn(s, doc)


class CaptainsChairTests(unittest.TestCase):
    ROUTES = ["chair", "bridge", "missions", "crew", "data", "links", "calendar", "settings", "memory"]

    def setUp(self):
        self.html = (SITE / "captains-chair.html").read_text(encoding="utf-8")
        self.js = (SITE / "captains-chair.js").read_text(encoding="utf-8")

    def test_every_route_has_panel_and_heading(self):
        for r in self.ROUTES:
            self.assertIn(f'id="panel-{r}"', self.html)
            self.assertIn(f'id: "{r}"', self.js)
            self.assertIn(f'aria-labelledby="h-{r}"', self.html)

    def test_keyboard_shortcuts_unique(self):
        keys = re.findall(r'key: "(\d)"', self.js)
        self.assertEqual(len(keys), len(self.ROUTES))
        self.assertEqual(len(set(keys)), len(keys))
        self.assertIn("aria-keyshortcuts", self.js)
        self.assertIn('"INPUT"', self.js)

    def test_mobile_and_desktop_nav(self):
        self.assertIn('id="rail"', self.html)
        self.assertIn('id="dock"', self.html)
        self.assertIn("@media (max-width:760px)", self.html)
        self.assertIn("safe-area-inset-bottom", self.html)
        self.assertIn('aria-current', self.js)

    def test_outbound_links_exist(self):
        for href in re.findall(r'href="([a-z-]+\.html)', self.html):
            self.assertTrue((SITE / href).exists(), href)

    def test_unknown_hash_falls_back_to_chair(self):
        self.assertIn(': "chair";', self.js)

    def test_daily_tasks_stub_schema(self):
        d = json.loads((SITE / "data" / "daily_tasks.json").read_text(encoding="utf-8"))
        self.assertEqual(d["schema"], "nimitz.daily_tasks.v1")
        for t in d["tasks"]:
            self.assertTrue({"id", "time", "title", "kind", "prep", "done"} <= set(t))
        self.assertIn("data/daily_tasks.json", self.js)

    def test_black_gold_theme_and_safe_dom(self):
        self.assertIn("--hull:#000", self.html)
        self.assertIn("--gold:#c9a227", self.html)
        self.assertIn("textContent", self.js)
        self.assertNotIn("t.title +", self.js)


if __name__ == "__main__":
    unittest.main()

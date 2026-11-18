import unittest

from hub.server.favorites_store import norm_url


class NormUrlTests(unittest.TestCase):
    def test_preserves_https_and_normalizes_url_components(self):
        self.assertEqual(
            norm_url(
                " HTTPS://WWW.Example.COM:443/Docs/?utm_source=mail&b=2&a=1#section "
            ),
            "https://example.com/Docs?a=1&b=2",
        )

    def test_keeps_http_and_https_as_distinct_schemes(self):
        self.assertEqual(norm_url("HTTP://example.com:80/path/"), "http://example.com/path")
        self.assertNotEqual(
            norm_url("https://example.com/path"),
            norm_url("http://example.com/path"),
        )

    def test_normalizes_default_path_and_preserves_nondefault_port(self):
        self.assertEqual(norm_url("https://example.com"), "https://example.com/")
        self.assertEqual(
            norm_url("https://example.com:8443/path"),
            "https://example.com:8443/path",
        )

    def test_returns_none_for_empty_or_unsupported_urls(self):
        for url in (
            "",
            "   ",
            "javascript:alert(1)",
            "data:text/plain,hello",
            "gopher://example.com",
        ):
            with self.subTest(url=url):
                self.assertIsNone(norm_url(url))


if __name__ == "__main__":
    unittest.main()

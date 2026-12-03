#!/usr/bin/env python3
"""Unit tests for META_MUSE. No live HTTP and no real API key."""

import io
import json
import unittest
import urllib.error
from email.message import Message
from pathlib import Path

import META_MUSE

SECRET = "unit-test-key-not-a-secret"
CATALOG = (
    "muse-wonder-1.0",
    "muse-spark-1.3",
    "muse-spark-1.3-contributor",
    "muse-spark-1.2",
    "muse-spark-1.2-contributor",
    "muse-spark-1.1",
    "muse-ember-1.0",
    "muse-image-1.0",
    "muse-voice-transcribe-1.0",
    "sam-3.1",
)


class _Response:
    def __init__(self, status, body):
        self.status = status
        self._body = body

    def read(self):
        return self._body

    def close(self):
        return None


def _http_error(url, status, payload):
    raw = payload if isinstance(payload, bytes) else json.dumps(payload).encode("utf-8")
    return urllib.error.HTTPError(url, status, "error", Message(), io.BytesIO(raw))


class MetaMuseTest(unittest.TestCase):
    def test_catalog_is_the_validated_ten(self):
        self.assertEqual(META_MUSE.CATALOG, CATALOG)
        self.assertEqual(META_MUSE.DEFAULT_MODEL, "muse-spark-1.3")
        self.assertIn(META_MUSE.DEFAULT_MODEL, META_MUSE.CATALOG)
        self.assertEqual(META_MUSE.API_BASE, "https://api.meta.ai/v1")
        self.assertEqual(META_MUSE.MODELS_PATH, "/v1/models")
        self.assertEqual(META_MUSE.CHAT_COMPLETIONS_PATH, "/v1/chat/completions")
        self.assertEqual(META_MUSE.KEY_ENV, "META_AI_API_KEY")
        self.assertEqual(META_MUSE.MUSE_CONTACT, "myeve@muse.ai")
        self.assertEqual(META_MUSE.CATALOG_DATE, "2026-12-03")
        self.assertEqual(META_MUSE.MODELS_STATUS, "verified_http_200")
        self.assertEqual(META_MUSE.CHAT_STATUS, "pending_billing")

    def test_public_record_has_no_key_material(self):
        record = META_MUSE.public_record()
        self.assertEqual(record["key_env"], "META_AI_API_KEY")
        self.assertNotIn(SECRET, json.dumps(record))
        blob = json.dumps(record)
        self.assertNotIn("sk-", blob)
        self.assertIn("billing_not_configured", record["notes"])
        self.assertEqual(record["catalog"].split(","), list(CATALOG))

    def test_missing_and_blank_key_never_call_transport(self):
        called = []

        def transport(request, timeout):
            called.append(request)
            raise AssertionError("transport should not run")

        for env in ({}, {"META_AI_API_KEY": ""}, {"META_AI_API_KEY": "   "}):
            with self.assertRaises(META_MUSE.MissingApiKey) as caught:
                META_MUSE.list_models(transport=transport, env=env)
            self.assertEqual(caught.exception.code, "missing_api_key")
            self.assertNotIn("Bearer", str(caught.exception))
        self.assertEqual(called, [])

    def test_models_uses_env_key_and_does_not_put_it_in_the_url(self):
        seen = {}

        def transport(request, timeout):
            seen["url"] = request.full_url
            seen["method"] = request.get_method()
            seen["auth"] = request.get_header("Authorization")
            seen["timeout"] = timeout
            body = json.dumps({"data": [{"id": name} for name in CATALOG]}).encode("utf-8")
            return _Response(200, body)

        env = {"META_AI_API_KEY": SECRET}
        payload = META_MUSE.list_models(transport=transport, env=env)
        self.assertEqual(seen["url"], "https://api.meta.ai/v1/models")
        self.assertEqual(seen["method"], "GET")
        self.assertEqual(seen["auth"], "Bearer " + SECRET)
        self.assertNotIn(SECRET, seen["url"])
        self.assertEqual([row["id"] for row in payload["data"]], list(CATALOG))
        client = META_MUSE.Client(transport=transport, env=env)
        self.assertNotIn("api_key", vars(client))
        self.assertNotIn(SECRET, repr(client))

    def test_chat_defaults_to_muse_spark_and_posts_json(self):
        seen = {}

        def transport(request, timeout):
            seen["url"] = request.full_url
            seen["method"] = request.get_method()
            seen["body"] = json.loads(request.data.decode("utf-8"))
            seen["type"] = request.get_header("Content-type")
            self.assertNotIn(SECRET, request.data.decode("utf-8"))
            self.assertNotIn(SECRET, request.full_url)
            reply = {"choices": [{"message": {"content": "hello"}}]}
            return _Response(200, json.dumps(reply).encode("utf-8"))

        result = META_MUSE.chat_completions(
            [{"role": "user", "content": "ping"}],
            transport=transport,
            env={"META_AI_API_KEY": SECRET},
        )
        self.assertEqual(seen["url"], "https://api.meta.ai/v1/chat/completions")
        self.assertEqual(seen["method"], "POST")
        self.assertEqual(seen["body"]["model"], "muse-spark-1.3")
        self.assertEqual(seen["body"]["messages"][0]["content"], "ping")
        self.assertEqual(seen["type"], "application/json")
        self.assertEqual(result["choices"][0]["message"]["content"], "hello")

    def test_http_402_billing_not_configured(self):
        def transport(request, timeout):
            raise _http_error(
                request.full_url,
                402,
                {
                    "error": {
                        "code": "billing_not_configured",
                        "message": "billing is not configured " + SECRET,
                    }
                },
            )

        with self.assertRaises(META_MUSE.BillingNotConfigured) as caught:
            META_MUSE.chat_completions(
                [{"role": "user", "content": "ping"}],
                transport=transport,
                env={"META_AI_API_KEY": SECRET},
            )
        exc = caught.exception
        self.assertEqual(exc.status, 402)
        self.assertEqual(exc.code, "billing_not_configured")
        self.assertNotIn(SECRET, str(exc))
        self.assertNotIn(SECRET, exc.message)
        self.assertIn("[redacted]", exc.message)
        self.assertNotIsInstance(exc, META_MUSE.MissingApiKey)

    def test_other_402_and_401_stay_generic(self):
        def make(status, code):
            def transport(request, timeout):
                raise _http_error(
                    request.full_url, status, {"error": {"code": code, "message": "nope"}}
                )

            return transport

        with self.assertRaises(META_MUSE.MetaMuseError) as other:
            META_MUSE.list_models(
                transport=make(402, "insufficient_quota"),
                env={"META_AI_API_KEY": SECRET},
            )
        self.assertNotIsInstance(other.exception, META_MUSE.BillingNotConfigured)
        self.assertEqual(other.exception.status, 402)
        with self.assertRaises(META_MUSE.MetaMuseError) as denied:
            META_MUSE.list_models(
                transport=make(401, "invalid_api_key"),
                env={"META_AI_API_KEY": SECRET},
            )
        self.assertEqual(denied.exception.status, 401)
        self.assertNotIn(SECRET, str(denied.exception))

    def test_redirects_are_refused(self):
        handler = META_MUSE.NoRedirect()
        with self.assertRaises(META_MUSE.MetaMuseError) as caught:
            handler.redirect_request(
                None, None, 302, "Found", None, "https://example.invalid/v1/models"
            )
        self.assertEqual(caught.exception.code, "redirect_refused")

    def test_cli_missing_key_and_billing(self):
        stderr = io.StringIO()
        old = META_MUSE.sys.stderr
        META_MUSE.sys.stderr = stderr
        try:
            code = META_MUSE.main(["models"], env={})
        finally:
            META_MUSE.sys.stderr = old
        self.assertEqual(code, 2)
        self.assertIn("META_AI_API_KEY", stderr.getvalue())
        self.assertNotIn(SECRET, stderr.getvalue())

        def transport(request, timeout):
            raise _http_error(
                request.full_url,
                402,
                {"error": {"code": "billing_not_configured", "message": "pending"}},
            )

        stderr = io.StringIO()
        META_MUSE.sys.stderr = stderr
        try:
            code = META_MUSE.main(
                ["chat", "--message", "ping"],
                env={"META_AI_API_KEY": SECRET},
                transport=transport,
            )
        finally:
            META_MUSE.sys.stderr = old
        self.assertEqual(code, 3)
        self.assertIn("billing_not_configured", stderr.getvalue())
        self.assertNotIn(SECRET, stderr.getvalue())

    def test_source_does_not_assign_a_key(self):
        root = Path(__file__).resolve().parent
        for path in root.rglob("*"):
            if path.name == "test_META_MUSE.py":
                continue
            if path.suffix not in {".py", ".md", ".json", ".yaml"}:
                continue
            text = path.read_text(encoding="utf-8")
            self.assertNotIn(SECRET, text)
            self.assertNotRegex(text, r'META_AI_API_KEY\s*=\s*[\'"][^\'"]+[\'"]')
            self.assertNotIn("os.environ[", text)


class RegisteredOnRebuildTest(unittest.TestCase):
    def test_sql_registers_the_same_catalog(self):
        root = Path(__file__).resolve().parents[3]
        sqlite_sql = (root / "left-brain" / "sql" / "016_ship_captainslog.sql").read_text(
            encoding="utf-8"
        )
        mssql = (root / "left-brain" / "sql" / "016_ship_captainslog.mssql.sql").read_text(
            encoding="utf-8"
        )
        self.assertIn("CREATE TABLE IF NOT EXISTS integration", sqlite_sql)
        self.assertNotIn("DROP TABLE", sqlite_sql.upper())
        self.assertIn("dbo.integration", mssql)
        self.assertIn("FROM dbo.integration AS i", mssql)
        self.assertIn("INT-META-MUSE", mssql)
        self.assertNotIn("DROP TABLE", mssql.upper())
        for model in CATALOG:
            self.assertIn(model, mssql)
        self.assertIn("META_AI_API_KEY", mssql)
        self.assertIn("billing_not_configured", mssql)
        self.assertNotIn(SECRET, mssql)


if __name__ == "__main__":
    unittest.main()

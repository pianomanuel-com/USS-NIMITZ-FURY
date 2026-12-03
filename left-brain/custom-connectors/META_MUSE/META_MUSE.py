#!/usr/bin/env python3
"""META_MUSE client for the Meta AI / Muse API.

The API key is read from the environment variable META_AI_API_KEY at call
time. This module never stores, logs, or prints that value.

  python3 META_MUSE.py models
  python3 META_MUSE.py chat --message TEXT [--model MODEL]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

_CATALOG_PATH = Path(__file__).with_name("catalog-2026-12-03.json")
_CATALOG_DOC = json.loads(_CATALOG_PATH.read_text(encoding="utf-8"))

API_ORIGIN = "https://api.meta.ai"
API_BASE = _CATALOG_DOC["base_url"]
MODELS_PATH = _CATALOG_DOC["models_path"]
CHAT_COMPLETIONS_PATH = _CATALOG_DOC["chat_completions_path"]
KEY_ENV = _CATALOG_DOC["key_env"]
DEFAULT_MODEL = _CATALOG_DOC["default_model"]
MUSE_CONTACT = _CATALOG_DOC["contact"]
CATALOG_DATE = _CATALOG_DOC["catalog_date"]
CATALOG = tuple(_CATALOG_DOC["models"])
MODELS_STATUS = _CATALOG_DOC["models_status"]
CHAT_STATUS = _CATALOG_DOC["chat_status"]
INTEGRATION_ID = "INT-META-MUSE"
MODULE_NAME = "META_MUSE"
ALLOWED_HOST = "api.meta.ai"
BILLING_CODE = "billing_not_configured"

if API_BASE != API_ORIGIN + "/v1":
    raise RuntimeError("META_MUSE base URL must stay https://api.meta.ai/v1")
if MODELS_PATH != "/v1/models" or CHAT_COMPLETIONS_PATH != "/v1/chat/completions":
    raise RuntimeError("META_MUSE paths must stay /v1/models and /v1/chat/completions")
if KEY_ENV != "META_AI_API_KEY":
    raise RuntimeError("META_MUSE reads only META_AI_API_KEY")
if len(CATALOG) != 10 or DEFAULT_MODEL not in CATALOG:
    raise RuntimeError("META_MUSE catalog must stay the validated 10-model list")


class MetaMuseError(Exception):
    """API call failed. The message never includes the API key."""

    def __init__(self, status, code, message):
        self.status = status
        self.code = code
        self.message = message
        super().__init__("HTTP %s %s" % (status, code))


class MissingApiKey(MetaMuseError):
    """META_AI_API_KEY is unset or blank. No key is stored in the repo."""

    def __init__(self):
        super().__init__(
            None,
            "missing_api_key",
            "Set META_AI_API_KEY in the environment. No key is stored in the repo.",
        )


class BillingNotConfigured(MetaMuseError):
    """HTTP 402 billing_not_configured.

    /v1/models can return HTTP 200 while /v1/chat/completions stays pending
    until billing is configured. This is not an authentication failure.
    """

    def __init__(self, message):
        super().__init__(402, BILLING_CODE, message)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise MetaMuseError(
            code, "redirect_refused", "redirect refused, verify the endpoint"
        )


def public_record():
    """Ship-database fields. No secret is included."""
    return {
        "integration_id": INTEGRATION_ID,
        "module_name": MODULE_NAME,
        "base_url": API_BASE,
        "key_env": KEY_ENV,
        "default_model": DEFAULT_MODEL,
        "contact": MUSE_CONTACT,
        "models_status": MODELS_STATUS,
        "chat_status": CHAT_STATUS,
        "catalog_date": CATALOG_DATE,
        "catalog": ",".join(CATALOG),
        "notes": (
            "Module left-brain/custom-connectors/META_MUSE. "
            "/v1/models verified HTTP 200 on 2026-12-03. "
            "/v1/chat/completions pending billing (HTTP 402 billing_not_configured). "
            "Key is the META_AI_API_KEY environment variable and is not stored. "
            "Public DNS off."
        ),
        "path": "left-brain/custom-connectors/META_MUSE",
    }


def _redact(text, secret):
    if text is None:
        return ""
    cleaned = str(text)
    if secret:
        cleaned = cleaned.replace(secret, "[redacted]")
        cleaned = cleaned.replace("Bearer " + secret, "Bearer [redacted]")
    return cleaned


def read_api_key(env=None):
    """Return the key from META_AI_API_KEY. Never log the return value."""
    source = os.environ if env is None else env
    if KEY_ENV not in source:
        raise MissingApiKey()
    value = source.get(KEY_ENV)
    if not isinstance(value, str) or value.strip() == "":
        raise MissingApiKey()
    return value.strip()


def _error_parts(body, secret):
    text = _redact(body.decode("utf-8", errors="replace"), secret)
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        return "", text[:240]
    if isinstance(parsed, dict):
        err = parsed.get("error", parsed)
        if isinstance(err, dict):
            code = str(err.get("code") or err.get("type") or "")
            message = str(err.get("message") or "")
            return _redact(code, secret), _redact(message, secret)[:240]
        if isinstance(err, str):
            return _redact(err, secret), _redact(err, secret)[:240]
    return "", text[:240]


def _raise_for_status(status, body, secret):
    code, message = _error_parts(body, secret)
    if status == 402 and (
        code == BILLING_CODE or BILLING_CODE in message or BILLING_CODE in code
    ):
        raise BillingNotConfigured(message or BILLING_CODE)
    raise MetaMuseError(status, code or "http_error", message or "request failed")


class Client:
    """Call /v1/models and /v1/chat/completions. Pass a transport in tests."""

    def __init__(self, transport=None, env=None):
        self._transport = transport or _urlopen
        self._env = os.environ if env is None else env

    def __repr__(self):
        return "Client(base=%s)" % API_BASE

    def list_models(self):
        return self._request("GET", MODELS_PATH, None, 30)

    def chat_completions(self, messages, model=None):
        if not isinstance(messages, list) or not messages:
            raise MetaMuseError(None, "bad_request", "messages must be a non-empty list")
        chosen = model or DEFAULT_MODEL
        payload = {"model": chosen, "messages": messages}
        return self._request("POST", CHAT_COMPLETIONS_PATH, payload, 120)

    def _request(self, method, path, payload, timeout):
        if path not in (MODELS_PATH, CHAT_COMPLETIONS_PATH):
            raise MetaMuseError(None, "path_refused", "path is not registered")
        key = read_api_key(self._env)
        url = API_ORIGIN + path
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme != "https" or parsed.hostname != ALLOWED_HOST or parsed.query:
            raise MetaMuseError(None, "host_refused", "only https://api.meta.ai is allowed")
        data = None
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
        request = urllib.request.Request(url, data=data, method=method)
        request.add_header("Accept", "application/json")
        request.add_header("Authorization", "Bearer " + key)
        if data is not None:
            request.add_header("Content-Type", "application/json")
        try:
            response = self._transport(request, timeout)
        except BillingNotConfigured:
            raise
        except MetaMuseError:
            raise
        except urllib.error.HTTPError as exc:
            raw = b""
            if exc.fp is not None:
                raw = exc.fp.read(65536)
            _raise_for_status(exc.code, raw, key)
        except urllib.error.URLError as exc:
            raise MetaMuseError(
                None, "transport_error", _redact(getattr(exc, "reason", exc), key)
            ) from None
        status = getattr(response, "status", None)
        raw = response.read()
        closer = getattr(response, "close", None)
        if closer is not None:
            closer()
        if status != 200:
            _raise_for_status(status, raw, key)
        try:
            parsed_body = json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError as exc:
            raise MetaMuseError(status, "bad_json", "response was not JSON") from None
        return parsed_body


def _urlopen(request, timeout):
    opener = urllib.request.build_opener(NoRedirect())
    return opener.open(request, timeout=timeout)


def list_models(transport=None, env=None):
    return Client(transport=transport, env=env).list_models()


def chat_completions(messages, model=None, transport=None, env=None):
    return Client(transport=transport, env=env).chat_completions(messages, model=model)


def main(argv=None, env=None, transport=None):
    parser = argparse.ArgumentParser(description="META_MUSE API helper")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("models")
    chat = sub.add_parser("chat")
    chat.add_argument("--model", default=DEFAULT_MODEL)
    chat.add_argument("--message", required=True)
    chat.add_argument("--system", default="")
    args = parser.parse_args(argv)
    client = Client(transport=transport, env=env)
    try:
        if args.command == "models":
            body = client.list_models()
        else:
            messages = []
            if args.system:
                messages.append({"role": "system", "content": args.system})
            messages.append({"role": "user", "content": args.message})
            body = client.chat_completions(messages, model=args.model)
    except MissingApiKey:
        print("META_AI_API_KEY is not set", file=sys.stderr)
        return 2
    except BillingNotConfigured:
        print(
            "billing_not_configured: chat completions pending billing (HTTP 402)",
            file=sys.stderr,
        )
        return 3
    except MetaMuseError as exc:
        print("HTTP %s %s" % (exc.status, exc.code), file=sys.stderr)
        return 1
    print(json.dumps(body, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

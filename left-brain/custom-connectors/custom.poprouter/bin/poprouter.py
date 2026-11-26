#!/usr/bin/env python3
"""PopRouter API helper (OpenAI-compatible).

Reads the registered custom.poprouter credential through a surrogate exchange
only. Never print or log the key. Usage:

  python3 poprouter.py models [--base-url URL]
  python3 poprouter.py chat --model MODEL --message TEXT [--base-url URL]
"""
import argparse
import json
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

DEFAULT_BASE = "https://www.api.poprouter.ai/v1"
ALLOWED_HOSTS = ["api.poprouter.ai", "www.api.poprouter.ai"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def get(base, path):
    url = base.rstrip("/") + path
    request = urllib.request.Request(url, method="GET")
    add_surrogate_to_request(request, "custom.poprouter", allowed_hosts=ALLOWED_HOSTS)
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
        return read_json_response(response)


def post(base, path, payload):
    url = base.rstrip("/") + path
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(url, data=data, method="POST")
    request.add_header("Content-Type", "application/json")
    add_surrogate_to_request(request, "custom.poprouter", allowed_hosts=ALLOWED_HOSTS)
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=120) as response:
        return read_json_response(response)


def main():
    parser = argparse.ArgumentParser(description="PopRouter API helper")
    parser.add_argument("--base-url", default=DEFAULT_BASE)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("models")
    chat = sub.add_parser("chat")
    chat.add_argument("--model", required=True)
    chat.add_argument("--message", required=True)
    chat.add_argument("--system", default="")
    args = parser.parse_args()

    if args.command == "models":
        print(json.dumps(get(args.base_url, "/models"), indent=2))
    elif args.command == "chat":
        messages = []
        if args.system:
            messages.append({"role": "system", "content": args.system})
        messages.append({"role": "user", "content": args.message})
        print(json.dumps(
            post(args.base_url, "/chat/completions",
                 {"model": args.model, "messages": messages}),
            indent=2))


if __name__ == "__main__":
    main()

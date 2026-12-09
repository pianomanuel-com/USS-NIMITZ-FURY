#!/usr/bin/env python3
"""xAI API helper (Grok, OpenAI-compatible).

Reads the registered custom.xai credential through a surrogate exchange
only. Never print or log the key. Usage:

  python3 xai.py models [--base-url URL]
  python3 xai.py chat --model MODEL --message TEXT [--system TEXT]
                      [--temperature FLOAT] [--max-tokens INT] [--out FILE]
  python3 xai.py image --prompt TEXT [--model MODEL] [--n INT]
                       [--aspect-ratio RATIO] [--resolution 1k|2k]
                       [--response-format url|b64_json] [--deferred]
                       [--out FILE]
  python3 xai.py image-status --request-id ID

Image URLs the API returns are temporary. Download them promptly or use
b64_json and save the bytes with --out.
"""
import argparse
import base64
import json
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

DEFAULT_BASE = "https://api.x.ai/v1"
ALLOWED_HOSTS = ["api.x.ai"]
DEFAULT_CHAT_MODEL = "grok-4"
DEFAULT_IMAGE_MODEL = "grok-imagine-image-2.0"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def request_json(base, path, method="GET", payload=None, timeout=120):
    url = base.rstrip("/") + path
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(url, data=data, method=method)
    if data is not None:
        request.add_header("Content-Type", "application/json")
    add_surrogate_to_request(request, "custom.xai", allowed_hosts=ALLOWED_HOSTS)
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=timeout) as response:
            return read_json_response(response)
    except urllib.error.HTTPError as exc:
        try:
            body = exc.read().decode("utf-8", errors="replace")
        except Exception:
            body = ""
        print(f"xAI API error HTTP {exc.code}: {body}", file=sys.stderr)
        raise SystemExit(1)


def download(url, timeout=120):
    request = urllib.request.Request(url, method="GET")
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=timeout) as response:
        return response.read()


def save_image(result, out_path):
    data = result.get("data") or []
    if not data:
        raise SystemExit("image generation returned no image data")
    first = data[0]
    if "b64_json" in first:
        raw = base64.b64decode(first["b64_json"])
    elif "url" in first:
        raw = download(first["url"])
    else:
        raise SystemExit("image result has neither b64_json nor url")
    with open(out_path, "wb") as fh:
        fh.write(raw)
    return out_path


def main():
    parser = argparse.ArgumentParser(description="xAI API helper")
    parser.add_argument("--base-url", default=DEFAULT_BASE)
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("models")

    chat = sub.add_parser("chat")
    chat.add_argument("--model", default=DEFAULT_CHAT_MODEL)
    chat.add_argument("--message", required=True)
    chat.add_argument("--system", default="")
    chat.add_argument("--temperature", type=float, default=None)
    chat.add_argument("--max-tokens", type=int, default=None)
    chat.add_argument("--out", default="")

    image = sub.add_parser("image")
    image.add_argument("--prompt", required=True)
    image.add_argument("--model", default=DEFAULT_IMAGE_MODEL)
    image.add_argument("--n", type=int, default=1)
    image.add_argument("--aspect-ratio", default="auto")
    image.add_argument("--resolution", default="1k", choices=["1k", "2k"])
    image.add_argument("--response-format", default="url", choices=["url", "b64_json"])
    image.add_argument("--deferred", action="store_true")
    image.add_argument("--out", default="")

    status = sub.add_parser("image-status")
    status.add_argument("--request-id", required=True)

    args = parser.parse_args()

    if args.command == "models":
        print(json.dumps(request_json(args.base_url, "/models"), indent=2))

    elif args.command == "chat":
        messages = []
        if args.system:
            messages.append({"role": "system", "content": args.system})
        messages.append({"role": "user", "content": args.message})
        payload = {"model": args.model, "messages": messages}
        if args.temperature is not None:
            payload["temperature"] = args.temperature
        if args.max_tokens is not None:
            payload["max_tokens"] = args.max_tokens
        result = request_json(args.base_url, "/chat/completions",
                              method="POST", payload=payload, timeout=180)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as fh:
                json.dump(result, fh, indent=2)
        print(json.dumps(result, indent=2))

    elif args.command == "image":
        payload = {
            "model": args.model,
            "prompt": args.prompt,
            "n": args.n,
            "aspect_ratio": args.aspect_ratio,
            "resolution": args.resolution,
            "response_format": args.response_format,
        }
        if args.deferred:
            payload["deferred"] = True
        result = request_json(args.base_url, "/images/generations",
                              method="POST", payload=payload, timeout=300)
        if args.deferred and "request_id" in result:
            print(json.dumps(result, indent=2))
            print("Deferred. Poll with: xai.py image-status --request-id "
                  + result["request_id"], file=sys.stderr)
            return
        if args.out:
            save_image(result, args.out)
            print(f"saved image to {args.out}")
        print(json.dumps(result, indent=2))

    elif args.command == "image-status":
        result = request_json(args.base_url, f"/images/{args.request_id}",
                              timeout=60)
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

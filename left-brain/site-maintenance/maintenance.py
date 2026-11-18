#!/usr/bin/env python3
"""Maintenance mode manager for pianomanuel.com.

Usage:
    python3 maintenance.py on       Enable maintenance mode (renders maintenance.html)
    python3 maintenance.py off      Disable maintenance mode
    python3 maintenance.py status   Show current state
    python3 maintenance.py render   Re-render maintenance.html from maintenance.json

Dependency-free: Python 3 standard library only.
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, "maintenance.json")
PAGE = os.path.join(HERE, "maintenance.html")


def load_config():
    with open(CONFIG, "r", encoding="utf-8") as f:
        return json.load(f)


def save_config(cfg):
    with open(CONFIG, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)
        f.write("\n")


def render_page(cfg):
    """Render maintenance.html from the config. Returns the output path."""
    site = html.escape(cfg.get("site_name", "pianomanuel.com"))
    title = html.escape(cfg.get("page_title", "Under Maintenance"))
    message = html.escape(cfg.get("message", "The site is currently undergoing maintenance."))
    window = html.escape(cfg.get("window", "") or "")
    copyright_line = html.escape(cfg.get("copyright", ""))
    window_html = f'\n  <p class="window">{window}</p>' if window else ""
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex">
<title>{title} | {site}</title>
<style>
  :root {{ color-scheme: light; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #f6f6f4;
    color: #1a1a1a;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    line-height: 1.6;
    padding: 1.5rem;
  }}
  main {{
    background: #ffffff;
    border: 1px solid #e4e4e0;
    border-radius: 10px;
    max-width: 560px;
    width: 100%;
    padding: 3rem 2.5rem;
    text-align: center;
  }}
  .brand {{
    font-size: 0.85rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #6b6b66;
    margin: 0 0 1.5rem;
  }}
  h1 {{
    font-size: 1.75rem;
    font-weight: 600;
    margin: 0 0 1rem;
  }}
  p.message {{
    margin: 0 0 0.5rem;
    color: #33332f;
  }}
  p.window {{
    margin: 0.5rem 0 0;
    color: #6b6b66;
    font-size: 0.95rem;
  }}
  hr {{
    border: none;
    border-top: 1px solid #ececea;
    margin: 2rem 0 1.25rem;
  }}
  footer {{
    font-size: 0.8rem;
    color: #8a8a84;
    margin: 0;
  }}
</style>
</head>
<body>
<main>
  <p class="brand">{site}</p>
  <h1>{title}</h1>
  <p class="message">{message}</p>{window_html}
  <hr>
  <footer>{copyright_line}</footer>
</main>
</body>
</html>
"""
    with open(PAGE, "w", encoding="utf-8") as f:
        f.write(page)
    return PAGE


def cmd_status(cfg):
    state = "ON (maintenance page is live)" if cfg.get("enabled") else "OFF (normal site)"
    print(f"Maintenance mode: {state}")
    print(f"Message: {cfg.get('message', '')}")
    if cfg.get("window"):
        print(f"Window: {cfg.get('window')}")
    print(f"Page file: {PAGE}")


def main(argv):
    if len(argv) != 2 or argv[1] not in ("on", "off", "status", "render"):
        print(__doc__.strip())
        return 2
    cfg = load_config()
    action = argv[1]
    if action == "on":
        cfg["enabled"] = True
        save_config(cfg)
        path = render_page(cfg)
        print(f"Maintenance mode ON. Page rendered: {path}")
        print("Next step: deploy maintenance.html to the site (see README).")
    elif action == "off":
        cfg["enabled"] = False
        save_config(cfg)
        print("Maintenance mode OFF. Restore the normal homepage on the site (see README).")
    elif action == "render":
        path = render_page(cfg)
        print(f"Page rendered from config: {path}")
    else:
        cmd_status(cfg)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

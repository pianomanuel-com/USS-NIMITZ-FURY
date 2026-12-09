#!/usr/bin/env python3
"""Rebuild floor-13/index.html from the actual files on disk.

Usage:  cd ~/workspace/your_files/surrender-hours/floor-13 && python3 build_index.py

Scans audio/, combined/, text/, stories/ and regenerates index.html with
NSFW labels on every audio/video entry. Verifies every relative link and
reports anything broken. Safe to re-run any time (e.g. after adding stories).
"""
import os
import re
import html

ROOT = os.path.dirname(os.path.abspath(__file__))

NSFW_BADGE = '<span class="nsfw">[NSFW]</span>'

# --- explicit catalogue: (section, title, meta, media_kind, relpath, extra_links) ---
# media_kind: 'audio' | 'video' | 'note' (no player) ; extra_links: [(label, relpath)]
AUDIO = [
    ("The Way Down", "Hypnosis Intro — Alleviate",
     "A short induction. Breathe, drop, hold, stay. Relaxation only — not a medical treatment.",
     "audio/hypnosis-intro.mp3", [("Reading script", "text/hypnosis-intro-script.txt")]),
    ("The Trilogy", "Book One — The Drop", "368 words · 2:25",
     "audio/surrender-trilogy-book-one-the-drop.mp3", []),
    ("The Trilogy", "Book Two — The Hold", "515 words · 3:44",
     "audio/surrender-trilogy-book-two-the-hold.mp3", []),
    ("The Trilogy", "Book Three — The Stay", "441 words · 4:48 · includes the closing mantras",
     "audio/surrender-trilogy-book-three-the-stay.mp3", []),
    ("The Novel", "Chapter One — The Climb", "",
     "audio/chapter-one-the-climb.mp3",
     [("Chapter text", "text/chapter-one-the-climb.txt"),
      ("Word novel", "The_Surrender_Hours_Novel.docx")]),
    ("The Five-Book TTS Collection", "Vol. 2 — Night Watch", "",
     "audio/surrender-hours-vol2-night-watch.mp3", []),
    ("The Five-Book TTS Collection", "Vol. 3 — Threshold", "",
     "audio/surrender-hours-vol3-threshold.mp3", []),
    ("The Five-Book TTS Collection", "Vol. 4 — Long Undoing", "",
     "audio/surrender-hours-vol4-long-undoing.mp3", []),
    ("The Five-Book TTS Collection", "Vol. 5 — Keeping", "",
     "audio/surrender-hours-vol5-keeping.mp3", []),
    ("The Complete Collection", "The Surrender Hours — combined audio", "All volumes in one file",
     "combined/surrender-hours-combined.mp3", []),
]

VIDEOS = [
    ("The Complete Collection", "The Surrender Hours — full video",
     "combined/floor-13-the-surrender-hours.mp4"),
    ("The Complete Collection", "The Surrender Hours — slim video (smaller file)",
     "combined/floor-13-the-surrender-hours-slim.mp4"),
]

NOTES = [
    ("The Novel", "Chapter Two — The Thought That Stays",
     "Audio not yet rendered.",
     [("Chapter text", "text/chapter-two-the-thought-that-stays.txt"),
      ("Reading script", "text/ch2-script.txt"),
      ("Word novel", "The_Surrender_Hours_Novel.docx")]),
]

DOCUMENTS = [
    ("The novel (Word)", "The_Surrender_Hours_Novel.docx"),
    ("Chapter One text", "text/chapter-one-the-climb.txt"),
    ("Chapter Two text", "text/chapter-two-the-thought-that-stays.txt"),
    ("Chapter Two reading script", "text/ch2-script.txt"),
    ("Hypnosis intro script", "text/hypnosis-intro-script.txt"),
    ("NSFW notice & manifest", "NSFW-NOTICE.md"),
    ("How to add stories", "stories/HOW-TO-ADD-STORIES.md"),
]

COVER = "assets/media-generation-floor-13-cover-0-7f1f2232-22ba-4959-b275-a03d9540e8f3.webp"


def fsize(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        return "missing"
    n = os.path.getsize(p)
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024


def esc(s):
    return html.escape(s, quote=True)


def audio_card(title, meta, rel, links):
    lhtml = "".join(
        f'<a href="{esc(h)}">{esc(lbl)}</a>' for lbl, h in links)
    mhtml = f'<p class="meta">{esc(meta)} · {fsize(rel)}</p>' if meta else f'<p class="meta">{fsize(rel)}</p>'
    return (f'<div class="card"><h3>{esc(title)} {NSFW_BADGE}</h3>{mhtml}'
            f'<audio controls preload="none" src="{esc(rel)}"></audio>'
            + (f'<div class="links">{lhtml}</div>' if lhtml else '') + '</div>')


def video_card(title, rel):
    return (f'<div class="card"><h3>{esc(title)} {NSFW_BADGE}</h3>'
            f'<p class="meta">{fsize(rel)}</p>'
            f'<video controls preload="none" src="{esc(rel)}"></video></div>')


def note_card(title, meta, links):
    lhtml = "".join(f'<a href="{esc(h)}">{esc(lbl)}</a>' for lbl, h in links)
    return (f'<div class="card"><h3>{esc(title)}</h3>'
            f'<p class="meta">{esc(meta)}</p>'
            f'<div class="links">{lhtml}</div></div>')


def story_title(fname):
    base = os.path.splitext(fname)[0]
    base = re.sub(r"^\d+[-_]", "", base)
    return base.replace("-", " ").replace("_", " ").title()


def stories_section():
    sdir = os.path.join(ROOT, "stories")
    files = sorted(f for f in os.listdir(sdir)
                   if os.path.isfile(os.path.join(sdir, f))
                   and f != "HOW-TO-ADD-STORIES.md")
    if not files:
        return ('<p class="quiet">No stories yet. See '
                '<a href="stories/HOW-TO-ADD-STORIES.md">How to add stories</a>.</p>')
    cards = []
    for f in files:
        rel = f"stories/{f}"
        ext = os.path.splitext(f)[1].lower()
        title = story_title(f)
        if ext == ".mp3":
            cards.append(audio_card(title, "", rel, []))
        elif ext == ".mp4":
            cards.append(video_card(title, rel))
        else:
            cards.append(
                f'<div class="card"><h3>{esc(title)} {NSFW_BADGE}</h3>'
                f'<p class="meta">{fsize(rel)}</p>'
                f'<div class="links"><a href="{esc(rel)}">Open</a></div></div>')
    howto = ('<p class="quiet" style="margin-bottom:16px">Drop a .txt, .mp3 or .mp4 '
             'into <code>stories/</code> and re-run <code>build_index.py</code>. '
             '<a href="stories/HOW-TO-ADD-STORIES.md">How to add stories</a>.</p>')
    return howto + '<div class="cards">' + "".join(cards) + "</div>"


def build():
    sections = {}
    for sec, title, meta, rel, links in AUDIO:
        sections.setdefault(sec, []).append(audio_card(title, meta, rel, links))
    for sec, title, rel in VIDEOS:
        sections.setdefault(sec, []).append(video_card(title, rel))
    for sec, title, meta, links in NOTES:
        sections.setdefault(sec, []).append(note_card(title, meta, links))

    order = ["The Way Down", "The Trilogy", "The Novel",
             "The Five-Book TTS Collection", "The Complete Collection"]
    body = []
    for sec in order:
        cards = sections.get(sec, [])
        if not cards:
            continue
        body.append(f"<h2>{esc(sec)}</h2>\n<div class=\"cards\">\n" +
                    "\n".join(cards) + "\n</div>\n<hr>")

    body.append("<h2>Stories</h2>\n" + stories_section() + "\n<hr>")

    docs = "".join(
        f'<div class="card"><h3>{esc(lbl)}</h3><p class="meta">{fsize(h)}</p>'
        f'<div class="links"><a href="{esc(h)}">Open</a></div></div>'
        for lbl, h in DOCUMENTS)
    body.append("<h2>Documents</h2>\n<div class=\"cards\">\n" + docs + "\n</div>\n<hr>")

    cover = ""
    if os.path.exists(os.path.join(ROOT, COVER)):
        cover = (f"<h2>Cover Art</h2>\n<div class=\"card\">"
                 f"<img src=\"{esc(COVER)}\" alt=\"Floor 13 cover art\" "
                 f"style=\"max-width:100%;border-radius:8px\"></div>\n<hr>")

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Floor 13</title>
<style>
  :root {{ color-scheme: dark; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 0;
    background: #0b0a0e;
    color: #d8d3e0;
    font-family: Georgia, 'Times New Roman', serif;
    line-height: 1.6;
  }}
  .wrap {{ max-width: 860px; margin: 0 auto; padding: 48px 24px 80px; }}
  header {{ text-align: center; margin-bottom: 14px; }}
  h1 {{
    font-size: 2.6em; font-weight: normal; letter-spacing: 0.12em;
    color: #efe9f7; margin: 0 0 6px;
  }}
  .quiet {{ font-style: italic; color: #8f8a9c; font-size: 1.05em; margin: 0 0 4px; }}
  .private {{ color: #6e6a78; font-size: 0.85em; letter-spacing: 0.06em; margin: 0; }}
  .nsfw-banner {{
    display: inline-block; margin: 14px 0 4px; padding: 8px 18px;
    border: 1px solid #7a2e35; border-radius: 8px;
    color: #e8a0a8; letter-spacing: 0.1em; font-size: 0.9em;
    background: #1c1013;
  }}
  hr {{ border: none; border-top: 1px solid #26232e; margin: 34px 0; }}
  h2 {{
    font-weight: normal; letter-spacing: 0.08em; color: #b9a8d6;
    font-size: 1.35em; margin: 0 0 18px;
  }}
  .cards {{ display: grid; gap: 18px; }}
  .card {{
    background: #141218; border: 1px solid #26232e; border-radius: 10px;
    padding: 20px 22px;
  }}
  .card h3 {{ margin: 0 0 10px; font-weight: normal; font-size: 1.15em; color: #efe9f7; }}
  .card .meta {{ color: #8f8a9c; font-size: 0.9em; margin: 0 0 10px; }}
  .nsfw {{
    color: #e8a0a8; font-size: 0.72em; letter-spacing: 0.08em;
    border: 1px solid #7a2e35; border-radius: 5px; padding: 2px 8px;
    vertical-align: middle; white-space: nowrap;
  }}
  audio {{ width: 100%; margin: 6px 0 10px; }}
  video {{ width: 100%; border-radius: 8px; margin: 6px 0 10px; background: #000; }}
  .links a, p.quiet a {{
    color: #9d8bc0; text-decoration: none; margin-right: 18px; font-size: 0.92em;
    border-bottom: 1px dotted #4a4456;
  }}
  .links a:hover, p.quiet a:hover {{ color: #c9b8e8; }}
  code {{ color: #c9b8e8; font-size: 0.9em; }}
  footer {{ text-align: center; color: #55515f; font-size: 0.8em; margin-top: 60px; font-style: italic; }}
</style>
</head>
<body>
<div class="wrap">

  <header>
    <h1>Floor 13</h1>
    <p class="quiet">The elevator stops at thirteen, after midnight.</p>
    <p class="quiet" style="margin-bottom:8px">Floor 13 &mdash; The Surrender Hours</p>
    <p class="private">Private. For Robert only. Never publish, share, or upload.</p>
    <div><span class="nsfw-banner">ADULT CONTENT &mdash; NSFW &mdash; PRIVATE</span></div>
  </header>

  <hr>

{chr(10).join(body)}
{cover}
  <footer>
    The fan turns.
  </footer>

</div>
</body>
</html>
"""
    out = os.path.join(ROOT, "index.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page)
    return out


def verify(out):
    with open(out, encoding="utf-8") as fh:
        page = fh.read()
    refs = re.findall(r'(?:href|src)="([^"#:]+)"', page)
    ok, bad = [], []
    for r in dict.fromkeys(refs):  # de-dupe, keep order
        (ok if os.path.exists(os.path.join(ROOT, r)) else bad).append(r)
    print(f"index.html written ({os.path.getsize(out)} bytes)")
    print(f"links checked: {len(ok)} ok, {len(bad)} broken")
    for r in ok:
        print(f"  ok:      {r}")
    for r in bad:
        print(f"  BROKEN:  {r}")
    return not bad


if __name__ == "__main__":
    os.chdir(ROOT)
    out = build()
    raise SystemExit(0 if verify(out) else 1)

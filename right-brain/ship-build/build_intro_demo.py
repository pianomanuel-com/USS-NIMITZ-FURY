#!/usr/bin/env python3
"""Intro demo: screen-capture-style background video + title cards + TTS narration.
1080p, STAGED DEMO - NOT PUBLISHED burned in. Staged only — never uploaded."""
import os, subprocess, wave
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/ship-build/intro-demo")
FR = os.path.join(BASE, "frames")
AU = os.path.join(BASE, "audio")
os.makedirs(FR, exist_ok=True); os.makedirs(AU, exist_ok=True)

W, H = 1920, 1080
BG = (10, 14, 26)        # bridge dark
GOLD = (212, 175, 55)    # bridge gold
SOFT = (235, 225, 200)
DIM = (140, 135, 115)

def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def window_chrome(d, title):
    d.rectangle([0, 0, W, 64], fill=(24, 30, 48))
    for i, c in enumerate([(200, 80, 80), (220, 180, 80), (120, 200, 120)]):
        d.ellipse([24 + i*36, 20, 48 + i*36, 44], fill=c)
    d.text((120, 16), title, font=font(28), fill=GOLD)
    d.line([0, 64, W, 64], fill=GOLD, width=2)

def panel(d, x0, y0, x1, y1, heading, lines):
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, outline=GOLD, width=3)
    d.text((x0 + 28, y0 + 18), heading, font=font(34), fill=GOLD)
    y = y0 + 78
    for ln in lines:
        d.text((x0 + 28, y), ln, font=font(30), fill=SOFT)
        y += 52

def card(draw_fn, name):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_fn(d)
    # burn-in
    d.text((W - 620, H - 70), "STAGED DEMO \u2013 NOT PUBLISHED",
           font=font(30), fill=(200, 60, 60))
    p = os.path.join(FR, name + ".png")
    img.save(p)
    return p

def title_screen(d):
    d.text((W//2 - 560, 300), "USS PHOENIX ASCENDANT", font=font(84), fill=GOLD)
    d.text((W//2 - 300, 430), "intro demo \u2014 the software",
           font=font(44), fill=SOFT)
    d.line([W//2 - 300, 520, W//2 + 300, 520], fill=GOLD, width=3)
    d.text((W//2 - 420, 580), "Rise again, one memory at a time.",
           font=font(40), fill=DIM)

def crew_screen(d):
    window_chrome(d, "ship-build \u2014 crew stations")
    panel(d, 120, 140, 900, 980, "BRIDGE CREW",
          ["Robert \u2014 Captain / Owner (Right Brain)",
           "Eve \u2014 2nd in Command, CEO (Left Brain)",
           "Marcus Hale \u2014 Engineering Manager",
           "Carol Benson \u2014 Project Manager",
           "Dana Whitfield \u2014 Tech Lead, Squad A",
           "Victor Salazar \u2014 Tech Lead, Squad B",
           "Ruth Calloway \u2014 Senior QA",
           "+ 10 more crew \u2014 all assigned"])
    panel(d, 980, 140, 1800, 980, "MISSION OPS",
          ["19 assignments tracked", "P1 blockers flagged",
           "QA sign-off gates release", "Captain holds final tap"])

def patient_screen(d):
    window_chrome(d, "ship-build \u2014 patient guidance")
    panel(d, 560, 200, 1360, 880, "TODAY \u2014 ONE STEP",
          ["", "Welcome aboard.", "", "One memory.", "",
           "[  Done  ]", "", "at your pace"])

def reqs_screen(d):
    window_chrome(d, "ship-build \u2014 requirements")
    panel(d, 120, 140, 1800, 980, "PRIORITY-1 REQUIREMENTS",
          ["16 requirements \u2014 10 Priority 1, 6 Priority 2",
           "32 Given / When / Then scenarios",
           "Task-erase creates a follow-up \u2014 nothing lost",
           "Crew DB \u2022 dynamic resume \u2022 help console",
           "Sync checks \u2022 calendar \u2022 Jira tandem"])

def data_screen(d):
    window_chrome(d, "ship-build \u2014 database viewer")
    panel(d, 120, 140, 900, 980, "NORMALIZED DATAPOINTS",
          ["199 datapoints \u2022 one schema",
           "entity / id / type / label / detail",
           "per-table CSVs + JSON",
           "sealed in a zip \u2014 staged, not published"])
    panel(d, 980, 140, 1800, 980, "PRIVATE STAYS PRIVATE",
          ["contacts \u2014 excluded", "health data \u2014 excluded",
           "private books \u2014 excluded",
           "recovery material \u2014 excluded"])

def approvals_screen(d):
    window_chrome(d, "ship-build \u2014 demo approvals")
    panel(d, 560, 200, 1360, 880, "ONE-BY-ONE APPROVALS",
          ["", "unrecognized sources \u2192 gated to pending",
           "approvals: Captain's tap only", "",
           "nothing auto-shares \u2014 ever"])

def closing_screen(d):
    d.text((W//2 - 480, 380), "My mission is to help others.",
           font=font(64), fill=GOLD)
    d.text((W//2 - 420, 500), "Rise again, one memory at a time.",
           font=font(44), fill=SOFT)

BEATS = [
    ("b1-title", title_screen,
     "Welcome aboard the USS Phoenix Ascendant. This is a staged demo of the software. Not published. Not shared."),
    ("b2-crew", crew_screen,
     "Every station has its crew. Robert, the Captain, creative right brain. Eve, Second in Command, the left brain holding the structure. And the dev team, each with a concrete assignment."),
    ("b3-patient", patient_screen,
     "For the patient: one thing per screen. One step a day. A voice that walks with you, at your pace."),
    ("b4-reqs", reqs_screen,
     "Sixteen requirements tracked, with thirty two acceptance scenarios. Erasing a task creates a follow-up, so nothing is ever silently lost."),
    ("b5-data", data_screen,
     "Every datapoint normalized into one schema, packaged and sealed. And the private stores stay private. Always."),
    ("b6-approvals", approvals_screen,
     "Demos go out one by one, on the Captain's tap alone. Unrecognized sources wait at the gate."),
    ("b7-closing", closing_screen,
     "My mission is to help others. Rise again, one memory at a time."),
]

frame_paths, seg_paths = [], []
for name, draw_fn, narration in BEATS:
    fp = card(draw_fn, name)
    frame_paths.append(fp)
    ap = os.path.join(AU, name + ".mp3")
    subprocess.run(["tts", "speak", "--text", narration, "--output", ap],
                   check=True, capture_output=True)
    # duration of narration
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", ap],
                       capture_output=True, text=True, check=True)
    dur = float(r.stdout.strip()) + 1.2
    seg = os.path.join(BASE, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", fp,
                    "-i", ap, "-t", f"{dur:.2f}",
                    "-vf", "scale=1920:1080", "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", seg],
                   check=True)
    seg_paths.append(seg)
    print(f"{name}: {dur:.1f}s")

lst = os.path.join(BASE, "concat.txt")
with open(lst, "w") as f:
    for s in seg_paths:
        f.write(f"file '{s}'\n")
out = os.path.join(BASE, "intro-demo.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                "-i", lst, "-c", "copy", out], check=True)
r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                    "format=duration,size", "-of", "csv=p=0", out],
                   capture_output=True, text=True, check=True)
print("intro-demo.mp4:", r.stdout.strip())
os.chmod(out, 0o600)

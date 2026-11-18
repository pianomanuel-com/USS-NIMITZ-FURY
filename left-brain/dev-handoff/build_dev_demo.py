#!/usr/bin/env python3
"""Build dev-demo.mp4: technical walkthrough for an advanced dev.
8 captioned sections x 15s = 120s, 1920x1080, burn-in on every frame."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
FRAMES = OUT / "frames"
FRAMES.mkdir(exist_ok=True)

W, H = 1920, 1080
BG = (13, 17, 23)        # dark
GOLD = (184, 140, 46)
WHITE = (235, 235, 235)
DIM = (150, 150, 150)
GREEN = (90, 200, 120)
BURN = "STAGED DEMO \u2013 NOT PUBLISHED"

def font(size, mono=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf" if mono else "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()

F_CAP = font(34)
F_TITLE = font(64)
F_BODY = font(30, mono=True)
F_SMALL = font(26, mono=True)
F_BURN = font(30)

SECTIONS = [
    {
        "caption": "DEV WALKTHROUGH 1/8 \u2014 OVERVIEW",
        "title": "USS Phoenix Ascendant",
        "body": [
            "Developer technical handoff \u2014 staged build, 2026-09-30",
            "",
            '"My mission is to help others." \u2014 Robert',
            "",
            "Patient-centered beta. No backend. No auth server.",
            "SQLite (mode 600) + static HTML + Python builders.",
            "Everything inspectable, regenerable, zippable.",
        ],
    },
    {
        "caption": "DEV WALKTHROUGH 2/8 \u2014 ARCHITECTURE",
        "title": "Architecture",
        "body": [
            "ship-build/  (integrated static pages, offline)",
            "     | reads / embeds",
            "crew.sqlite3 | requirements.sqlite3 | patient_guidance.sqlite3",
            "mission_ops.sqlite3 | templates.sqlite3 | build_instructions.sqlite3",
            "     |",
            "     v",
            "normalize_package.py  -->  normalized-data.json (199 datapoints)",
            "                         per-table CSVs --> normalized-datapoints.zip",
        ],
    },
    {
        "caption": "DEV WALKTHROUGH 3/8 \u2014 SCHEMAS (1/3)",
        "title": "crew \u00b7 requirements",
        "body": [
            "crew_members(name PK, rank, function, brain_side, status)",
            "  19 rows: Robert (Captain/Owner, Right) + Eve (2IC/CEO, Left)",
            "  + 17 dev-team planning personas (status='persona')",
            "",
            "requirements(id PK, title, detail, priority_level, status, source)",
            "scenarios(req_id, scenario_no, given_when_then)",
            "follow_ups(id PK, ref_type, ref_id, note, created_at)",
            "  16 requirements (10 P1) | 32 scenarios | 2 follow-ups",
        ],
    },
    {
        "caption": "DEV WALKTHROUGH 4/8 \u2014 SCHEMAS (2/3)",
        "title": "patient_guidance \u00b7 mission_ops",
        "body": [
            "daily_steps(id, date UNIQUE, title, detail, status, ...)",
            "routines(id, slot UNIQUE, title, detail, sort_order)",
            "wins_log(id, date, win, source['seed'|'robert'], ...)",
            "guidance_notes(id, note_key UNIQUE, note, ...)",
            "  7 steps | 3 routines | 1 win | 8 notes",
            "",
            "assignments(id, crew_member, role, task, priority[P1..P3], status)",
            "demo_requests(id, requester_name, requester_source,",
            "              requested_demo, status, decided_by, ...)",
            "  19 assignments | 3 demo requests (seeded)",
        ],
    },
    {
        "caption": "DEV WALKTHROUGH 5/8 \u2014 SCHEMAS (3/3)",
        "title": "templates \u00b7 build_instructions",
        "body": [
            "templates(id, name, kind, format['md'|'docx'], body_path,",
            "          version, created_date, notes)",
            "  9 rows -> 6 reusable templates under templates/",
            "",
            "instructions(id, date, instruction_text, category, status, source)",
            "  80 rows \u2014 append-only ops log of the whole project",
            "",
            "All six DBs: PRAGMA integrity_check = ok. All mode 600.",
        ],
    },
    {
        "caption": "DEV WALKTHROUGH 6/8 \u2014 PIPELINE",
        "title": "Normalize pipeline",
        "body": [
            "$ cd ~/workspace/ship-build && python3 normalize_package.py",
            "",
            "Reads the 6 share-safe DBs. Skips private-books,",
            "contacts, health, security/recovery by design.",
            "",
            "Every row -> {entity, id, type, label, detail{...},",
            "                source_db, exported_at}",
            "",
            "Output: normalized-data.json + 13 CSVs",
            "        -> shareable-data/normalized-datapoints.zip",
        ],
    },
    {
        "caption": "DEV WALKTHROUGH 7/8 \u2014 RUN IT",
        "title": "How to run",
        "body": [
            "$ sqlite3 ~/workspace/game-data/crew/crew.sqlite3 \\",
            '    "SELECT name, rank FROM crew_members;"',
            "",
            "$ cd ~/workspace/ship-build && python3 build_ship_pages.py",
            "$ cd ~/workspace/patient-guidance && python3 build_today_page.py",
            "$ cd ~/workspace/qa && python3 run_link_tests.py",
            "",
            "Pages open directly \u2014 no server:",
            "  ship-build/db-viewer.html, patient-guidance/today.html",
        ],
    },
    {
        "caption": "DEV WALKTHROUGH 8/8 \u2014 RULES",
        "title": "Conventions",
        "body": [
            "1. DBs stay mode 600. Never commit them to git.",
            "2. Synthetic data only in demos. No real PHI, ever.",
            "3. Nothing public without the Captain's tap. One-by-one",
            "   demo approvals; unrecognized sources stay gated.",
            "4. Staging first; backup before major changes.",
            "5. Free/trial quotas only. Local TTS, local ffmpeg.",
            "",
            "Start: README-FIRST.md -> DEV-HANDOFF.md -> ship-build/",
        ],
    },
]

def render(sec, idx):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # caption bar
    d.rectangle([0, 0, W, 90], fill=(20, 26, 36))
    d.text((60, 28), sec["caption"], font=F_CAP, fill=GOLD)
    d.line([0, 90, W, 90], fill=GOLD, width=2)
    # title
    d.text((60, 130), sec["title"], font=F_TITLE, fill=WHITE)
    # body
    y = 260
    for line in sec["body"]:
        if line.startswith("$ ") or line.startswith("  "):
            f = F_SMALL
        else:
            f = F_BODY
        d.text((60, y), line, font=f, fill=WHITE if not line.startswith("  ") or line.strip().startswith("$") else DIM)
        y += 52
    # burn-in
    d.rectangle([0, H - 80, W, H], fill=(20, 26, 36))
    d.line([0, H - 80, W, H - 80], fill=GOLD, width=2)
    tw = d.textlength(BURN, font=F_BURN)
    d.text(((W - tw) / 2, H - 62), BURN, font=F_BURN, fill=(200, 60, 60))
    p = FRAMES / f"sec{idx:02d}.png"
    img.save(p)
    return p

def main():
    segs = []
    for i, sec in enumerate(SECTIONS):
        png = render(sec, i)
        seg = OUT / f"seg{i:02d}.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-loop", "1", "-framerate", "30", "-t", "15", "-i", str(png),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
            str(seg),
        ], check=True)
        segs.append(seg)
    lst = OUT / "concat.txt"
    lst.write_text("".join(f"file '{s}'\n" for s in segs))
    out = OUT / "dev-demo.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
        "-i", str(lst),
        "-f", "lavfi", "-t", "120", "-i", "anullsrc=r=44100:cl=stereo",
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-shortest",
        str(out),
    ], check=True)
    for s in segs:
        s.unlink()
    lst.unlink()
    print(f"wrote {out} ({out.stat().st_size} bytes)")

if __name__ == "__main__":
    main()

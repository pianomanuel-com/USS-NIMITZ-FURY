#!/usr/bin/env python3
"""100-page Rodgon art workbook.

Rules (Robert's standing instructions):
- Left side: ONLY his unaltered photos of hand-drawn pictures (cropped to
  remove pen / video frame bars / captions, but otherwise untouched --
  no line extraction, nothing generated).
- Max two items per page (here: one reference per page, large).
- Right column: 5mm graph paper.
- 100 pages, cycling through the 4 reference photos.
"""
import datetime
import os
import sys
from PIL import Image
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

WORK = "/home/hatch/workspace/drawing/work"
OUT = "/home/hatch/workspace/your_files/rodgon-worksheet/rodgon-workbook-100.pdf"

# (source file, (l, t, r, b) cleanup crop -- trims non-art edges only)
SOURCES = [
    ("faces_pen.jpg", (0.00, 0.13, 1.00, 1.00)),
    ("profile.jpg", (0.00, 0.00, 1.00, 1.00)),
    ("sheet.jpg", (0.13, 0.08, 0.90, 0.94)),
    ("closeup.jpg", (0.08, 0.00, 1.00, 0.75)),
]

PAGES = 100
MAX_DIM = 1400  # downscale for sane file size; still crisp on reMarkable


def prep_images():
    prepped = []
    for fname, (l, t, r, b) in SOURCES:
        im = Image.open(os.path.join(WORK, fname)).convert("RGB")
        w, h = im.size
        im = im.crop((int(w * l), int(h * t), int(w * r), int(h * b)))
        if max(im.size) > MAX_DIM:
            im.thumbnail((MAX_DIM, MAX_DIM), Image.LANCZOS)
        out = os.path.join(WORK, "wb_" + fname)
        im.save(out, "JPEG", quality=82)
        prepped.append(out)
        print("prepped", out, im.size)
    return prepped


def build(prepped):
    c = canvas.Canvas(OUT, pagesize=letter)
    c.setTitle("Rodgon art workbook - 100 pages")
    W, H = letter
    margin, header_h, gap = 36, 30, 18
    body_top = H - margin - header_h
    body_bottom = margin
    split = margin + (W - 2 * margin) * 0.58
    art_x0, art_x1 = margin, split - gap / 2
    grid_x0, grid_x1 = split + gap / 2, W - margin
    art_w, art_h = art_x1 - art_x0, body_top - body_bottom

    # graph paper as a reusable Form XObject (drawn once, stamped per page)
    gw, gh = grid_x1 - grid_x0, body_top - body_bottom
    c.beginForm("gridpaper", 0, 0, gw, gh)
    step = 5 / 25.4 * 72
    c.setStrokeColorRGB(0.82, 0.82, 0.82)
    c.setLineWidth(0.4)
    x = 0.0
    while x <= gw + 0.01:
        c.line(x, 0, x, gh)
        x += step
    y = 0.0
    while y <= gh + 0.01:
        c.line(0, y, gw, y)
        y += step
    c.setStrokeColorRGB(0.45, 0.45, 0.45)
    c.setLineWidth(1.0)
    c.rect(0, 0, gw, gh, stroke=1, fill=0)
    c.endForm()

    datestr = datetime.date.today().isoformat()
    for i in range(PAGES):
        img = prepped[i % len(prepped)]
        c.setFont("Helvetica", 11)
        c.setFillColorRGB(0.25, 0.25, 0.25)
        c.drawString(margin, H - margin - 12,
                     f"Rodgon art workbook  -  {datestr}  -  p. {i + 1}/{PAGES}")
        c.setFont("Helvetica", 8)
        c.setFillColorRGB(0.5, 0.5, 0.5)
        c.drawRightString(W - margin, H - margin - 12, "reference left  |  sketch right")

        iw, ih = Image.open(img).size
        s = min(art_w / iw, art_h / ih)
        dw, dh = iw * s, ih * s
        dx = art_x0 + (art_w - dw) / 2
        dy = body_bottom + (art_h - dh) / 2
        c.drawImage(img, dx, dy, dw, dh, preserveAspectRatio=True, anchor="c")

        c.saveState()
        c.translate(grid_x0, body_bottom)
        c.doForm("gridpaper")
        c.restoreState()
        c.showPage()
    c.save()
    print("wrote", OUT)


if __name__ == "__main__":
    build(prep_images())

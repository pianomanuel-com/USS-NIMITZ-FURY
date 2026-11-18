#!/usr/bin/env python3
"""Rodgon figure-study worksheet builder.

Layout per page (portrait Letter):
  - Left column: up to 2 reference images, line-extracted ("extricated lines").
  - Right column: graph paper for sketching.
More than 2 images -> additional pages, 2 per page.
"""
import datetime
import os
import sys

import numpy as np
from PIL import Image, ImageFilter
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


def extract_lines(path, strength=1.0):
    """Pull line art out of a reference still: black lines on white paper."""
    img = Image.open(path).convert("L")
    bg = img.filter(ImageFilter.GaussianBlur(25))
    a = np.asarray(img).astype(np.int16)
    b = np.asarray(bg).astype(np.int16)
    diff = np.clip(b - a, 0, None)              # darkness vs local background
    soft = np.clip((diff - 10) * (255.0 / 70) * strength, 0, 255)
    line = Image.fromarray((255 - soft).astype(np.uint8), "L")
    line = line.filter(ImageFilter.MinFilter(3))  # knock out speckle
    return line.convert("RGB")


def draw_graph_paper(c, x0, y0, x1, y1, minor_pt=14.17):
    """5mm graph paper in the given rect (pt)."""
    c.saveState()
    p = c.beginPath()
    p.rect(x0, y0, x1 - x0, y1 - y0)
    c.clipPath(p, stroke=0, fill=0)
    # minor grid
    c.setStrokeColorRGB(0.82, 0.82, 0.82)
    c.setLineWidth(0.4)
    gx, n = x0, 0
    while gx <= x1:
        if n % 5 == 0:
            c.setStrokeColorRGB(0.62, 0.62, 0.62)
            c.setLineWidth(0.7)
        else:
            c.setStrokeColorRGB(0.82, 0.82, 0.82)
            c.setLineWidth(0.4)
        c.line(gx, y0, gx, y1)
        gx += minor_pt
        n += 1
    gy, n = y0, 0
    while gy <= y1:
        if n % 5 == 0:
            c.setStrokeColorRGB(0.62, 0.62, 0.62)
            c.setLineWidth(0.7)
        else:
            c.setStrokeColorRGB(0.82, 0.82, 0.82)
            c.setLineWidth(0.4)
        c.line(x0, gy, x1, gy)
        gy += minor_pt
        n += 1
    c.restoreState()
    c.setStrokeColorRGB(0.4, 0.4, 0.4)
    c.setLineWidth(1)
    c.rect(x0, y0, x1 - x0, y1 - y0, stroke=1, fill=0)


def fit_image(c, pil_img, x0, y0, x1, y1):
    """Draw image proportionally inside rect, with a thin border."""
    iw, ih = pil_img.size
    scale = min((x1 - x0) / iw, (y1 - y0) / ih)
    w, h = iw * scale, ih * scale
    dx, dy = x0 + (x1 - x0 - w) / 2, y0 + (y1 - y0 - h) / 2
    c.drawImage(ImageReader(pil_img), dx, dy, w, h, preserveAspectRatio=True)
    c.setStrokeColorRGB(0.55, 0.55, 0.55)
    c.setLineWidth(0.8)
    c.rect(dx, dy, w, h, stroke=1, fill=0)


def build_worksheet(image_paths, out_pdf):
    c = canvas.Canvas(out_pdf, pagesize=letter)
    W, H = letter
    margin = 36
    header_h = 30
    gap = 18
    body_top = H - margin - header_h
    body_bottom = margin
    # left column ~58%, right column graph paper ~42%
    split = margin + (W - 2 * margin) * 0.58
    left_x0, left_x1 = margin, split - gap / 2
    grid_x0, grid_x1 = split + gap / 2, W - margin

    art = [extract_lines(p) for p in image_paths]
    pages = [art[i:i + 2] for i in range(0, max(len(art), 1), 2)]
    if not art:
        pages = [[]]

    datestr = datetime.date.today().isoformat()
    for page in pages:
        c.setFont("Helvetica", 11)
        c.setFillColorRGB(0.25, 0.25, 0.25)
        c.drawString(margin, H - margin - 12, f"Rodgon figure study  -  {datestr}")
        c.setFont("Helvetica", 8)
        c.setFillColorRGB(0.5, 0.5, 0.5)
        c.drawRightString(W - margin, H - margin - 12, "reference left  |  sketch right")
        # left: up to 2 art slots stacked
        n = max(len(page), 1)
        slot_h = (body_top - body_bottom - (n - 1) * gap) / n
        for i, im in enumerate(page):
            sy1 = body_top - i * (slot_h + gap)
            sy0 = sy1 - slot_h
            fit_image(c, im, left_x0, sy0, left_x1, sy1)
        if not page:
            c.setFont("Helvetica-Oblique", 9)
            c.setFillColorRGB(0.6, 0.6, 0.6)
            c.drawCentredString((left_x0 + left_x1) / 2, (body_top + body_bottom) / 2,
                                "reference art goes here")
        draw_graph_paper(c, grid_x0, body_bottom, grid_x1, body_top)
        c.showPage()
    c.save()
    return out_pdf


if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/rodgon-worksheet-test.pdf"
    imgs = sys.argv[1].split(",") if len(sys.argv) > 1 and sys.argv[1] else []
    build_worksheet([p for p in imgs if p], out)
    print("wrote", out, os.path.getsize(out), "bytes")

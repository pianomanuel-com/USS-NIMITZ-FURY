#!/usr/bin/env python3
"""Human-form proportion study sheet.

Same worksheet format: left column = light-line construction mannequin
(7.5-head proportional scaffold), right column = graph paper.
"""
import datetime
import sys
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

sys.path.insert(0, "/home/hatch/workspace/drawing")
from rodgon_worksheet import draw_graph_paper


def draw_mannequin(c, cx, y_top, u):
    """cx: center x, y_top: top of head, u: one head-unit in pt."""
    y = lambda units: y_top - units * u
    x = lambda off: cx + off * u

    # --- head-unit grid + center line (very light) ---
    c.setStrokeColorRGB(0.86, 0.86, 0.86)
    c.setLineWidth(0.5)
    for i in range(0, 8):
        c.line(x(-1.6), y(i), x(1.6), y(i))
        c.setFont("Helvetica", 7)
        c.setFillColorRGB(0.7, 0.7, 0.7)
        c.drawRightString(x(-1.7), y(i) - 2.5, str(i))
        c.setStrokeColorRGB(0.86, 0.86, 0.86)
    c.line(x(-1.6), y(7.5), x(1.6), y(7.5))
    c.setFont("Helvetica", 7)
    c.setFillColorRGB(0.7, 0.7, 0.7)
    c.drawRightString(x(-1.7), y(7.5) - 2.5, "7\u00bd")
    c.line(cx, y(0), cx, y(7.5))

    # --- figure (medium gray, round caps) ---
    c.setStrokeColorRGB(0.42, 0.42, 0.42)
    c.setFillColorRGB(0.42, 0.42, 0.42)
    c.setLineCap(1)

    # head: oval + face cross
    c.setLineWidth(1.4)
    c.ellipse(x(-0.38), y(1.0), x(0.38), y(0.0), stroke=1, fill=0)
    c.setLineWidth(0.7)
    c.line(cx, y(0.05), cx, y(0.95))          # face center
    c.line(x(-0.38), y(0.62), x(0.38), y(0.62))  # brow line

    # neck
    c.setLineWidth(0.18 * u)
    c.line(cx, y(1.0), cx, y(1.35))

    # ribcage + pelvis (mannequin masses)
    c.setLineWidth(1.4)
    c.ellipse(x(-0.78), y(2.85), x(0.78), y(1.35), stroke=1, fill=0)   # ribcage
    c.ellipse(x(-0.62), y(4.55), x(0.62), y(3.55), stroke=1, fill=0)   # pelvis

    # arms: upper / fore / hand
    for s in (-1, 1):
        c.setLineWidth(0.11 * u)
        c.line(x(s * 0.92), y(1.5), x(s * 1.02), y(2.7))    # upper arm
        c.setLineWidth(0.085 * u)
        c.line(x(s * 1.02), y(2.7), x(s * 0.94), y(3.7))   # forearm
        c.setLineWidth(0.065 * u)
        c.line(x(s * 0.94), y(3.7), x(s * 0.94), y(4.25))  # hand

    # legs: thigh / calf / foot
    for s in (-1, 1):
        c.setLineWidth(0.15 * u)
        c.line(x(s * 0.42), y(4.3), x(s * 0.48), y(5.5))    # thigh
        c.setLineWidth(0.11 * u)
        c.line(x(s * 0.48), y(5.5), x(s * 0.44), y(6.95))  # calf
        c.setLineWidth(0.075 * u)
        c.line(x(s * 0.44), y(6.95), x(s * 0.44), y(7.35)) # ankle
        c.line(x(s * 0.44), y(7.35), x(s * 0.72), y(7.45)) # foot

    # landmark ticks on the right
    c.setLineWidth(0.6)
    c.setFont("Helvetica", 6.5)
    c.setFillColorRGB(0.55, 0.55, 0.55)
    marks = [(1.0, "chin"), (1.33, "shoulders"), (2.0, "nipples"),
             (3.0, "navel"), (3.75, "pubis"), (5.5, "knees"), (7.0, "ankles")]
    for units, label in marks:
        c.setStrokeColorRGB(0.6, 0.6, 0.6)
        c.line(x(1.6), y(units), x(1.75), y(units))
        c.drawString(x(1.82), y(units) - 2.2, label)


def build(out_pdf):
    c = canvas.Canvas(out_pdf, pagesize=letter)
    W, H = letter
    margin, header_h, gap = 36, 30, 18
    body_top = H - margin - header_h
    body_bottom = margin
    split = margin + (W - 2 * margin) * 0.58
    left_x0, left_x1 = margin, split - gap / 2
    grid_x0, grid_x1 = split + gap / 2, W - margin

    c.setFont("Helvetica", 11)
    c.setFillColorRGB(0.25, 0.25, 0.25)
    datestr = datetime.date.today().isoformat()
    c.drawString(margin, H - margin - 12, f"The human form \u2014 proportion study  -  {datestr}")
    c.setFont("Helvetica", 8)
    c.setFillColorRGB(0.5, 0.5, 0.5)
    c.drawRightString(W - margin, H - margin - 12, "scaffold left  |  sketch right")

    u = (body_top - body_bottom) / 7.5
    cx = (left_x0 + left_x1) / 2
    draw_mannequin(c, cx, body_top, u)

    draw_graph_paper(c, grid_x0, body_bottom, grid_x1, body_top)
    c.showPage()
    c.save()
    return out_pdf


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/human-form.pdf"
    build(out)
    print("wrote", out)

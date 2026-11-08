#!/usr/bin/env python3
"""Build a one-page "I am thankful for..." writing worksheet.

The page has a name line, the prompt with autumn leaves, and blank
writing lines for the rest of the page.
"""

from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "writing" / "thankful"
PDF_PATH = OUT_DIR / "i-am-thankful-for.pdf"

PAGE_W, PAGE_H = letter
LEFT = 48
RIGHT = 48
TOP = 40
BOTTOM = 36
LINE_GAP = 34
BODY_SIZE = 14
TITLE_SIZE = 28
TITLE = "I am thankful for..."

# Tip-to-stem height of the leaf path below, in path units.
LEAF_UNITS = 48
LEAF_STROKE = (0.28, 0.14, 0.06)
TITLE_COLOR = (0.32, 0.16, 0.07)

ORANGE = (0.84, 0.40, 0.10)
RED = (0.73, 0.24, 0.13)
GOLD = (0.82, 0.58, 0.12)
BROWN = (0.55, 0.32, 0.12)
RUST = (0.66, 0.30, 0.11)


def draw_leaf(c, x, y, length, rotation, fill):
    """Draw one autumn leaf. length is the tip-to-stem height in points."""
    c.saveState()
    c.translate(x, y)
    c.rotate(rotation)
    scale = length / LEAF_UNITS
    c.scale(scale, scale)
    c.setLineJoin(1)
    c.setLineCap(1)
    c.setFillColorRGB(*fill)
    c.setStrokeColorRGB(*LEAF_STROKE)
    c.setLineWidth(1.15 / scale)

    path = c.beginPath()
    path.moveTo(0, 26)
    path.curveTo(8, 20, 7, 13, 3.2, 9)
    path.curveTo(11, 13, 18, 12, 17.5, 8)
    path.curveTo(16, 5, 9, 5, 6.5, 2.5)
    path.curveTo(14, 3, 20, -1, 17.5, -5)
    path.curveTo(14, -7, 8, -5, 5.5, -8)
    path.curveTo(11, -9, 12, -15, 7, -15.5)
    path.curveTo(4, -16.5, 1.6, -18, 0.9, -19)
    path.lineTo(0, -22)
    path.lineTo(-0.9, -19)
    path.curveTo(-1.6, -18, -4, -16.5, -7, -15.5)
    path.curveTo(-12, -15, -11, -9, -5.5, -8)
    path.curveTo(-8, -5, -14, -7, -17.5, -5)
    path.curveTo(-20, -1, -14, 3, -6.5, 2.5)
    path.curveTo(-9, 5, -16, 5, -17.5, 8)
    path.curveTo(-18, 12, -11, 13, -3.2, 9)
    path.curveTo(-7, 13, -8, 20, 0, 26)
    path.close()
    c.drawPath(path, fill=1, stroke=1)

    c.setStrokeColorRGB(*LEAF_STROKE)
    c.setLineWidth(0.7 / scale)
    c.line(0, 20, 0, -16)
    c.setLineWidth(0.45 / scale)
    for x2, y2 in (
        (14, 9),
        (-14, 9),
        (15, -3),
        (-15, -3),
        (6, -13),
        (-6, -13),
    ):
        c.line(0, y2 + 2, x2, y2)

    c.restoreState()


def draw_header(c):
    y = PAGE_H - TOP
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica", BODY_SIZE)
    c.drawString(LEFT, y, "Name:")
    name_line = LEFT + c.stringWidth("Name: ", "Helvetica", BODY_SIZE)
    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(0.8)
    c.line(name_line, y - 2, name_line + 220, y - 2)

    date_label = name_line + 250
    c.drawString(date_label, y, "Date:")
    date_line = date_label + c.stringWidth("Date: ", "Helvetica", BODY_SIZE)
    c.line(date_line, y - 2, PAGE_W - RIGHT, y - 2)
    return y


def draw_title(c, name_y):
    """Draw the prompt and the leaves around it. Return the line start."""
    title_y = name_y - 68
    c.setFont("Helvetica-Bold", TITLE_SIZE)
    title_width = c.stringWidth(TITLE, "Helvetica-Bold", TITLE_SIZE)
    center = PAGE_W / 2
    title_left = center - title_width / 2
    title_right = center + title_width / 2

    # dx is outward from the title edge. Right-side leaves mirror the rotation.
    side_leaves = (
        (36, 12, 58, 22, ORANGE),
        (64, 24, 38, -16, GOLD),
        (22, 2, 30, 46, RUST),
        (98, 10, 36, 10, RED),
        (50, 40, 26, -32, BROWN),
        (82, -6, 28, 50, GOLD),
        (28, 34, 22, 18, ORANGE),
    )
    for dx, dy, length, rotation, fill in side_leaves:
        draw_leaf(c, title_left - dx, title_y + dy, length, rotation, fill)
        draw_leaf(c, title_right + dx, title_y + dy, length, -rotation, fill)

    below = (
        (-62, -16, 22, 28, RUST),
        (62, -16, 22, -28, RED),
        (-24, -22, 20, -12, GOLD),
        (24, -22, 20, 14, ORANGE),
        (0, -20, 18, 6, BROWN),
    )
    for dx, dy, length, rotation, fill in below:
        draw_leaf(c, center + dx, title_y + dy, length, rotation, fill)

    c.setFillColorRGB(*TITLE_COLOR)
    c.setFont("Helvetica-Bold", TITLE_SIZE)
    c.drawCentredString(center, title_y, TITLE)
    return title_y - 50


def draw_writing_lines(c, lines_top):
    y = lines_top
    c.setStrokeColorRGB(0.35, 0.35, 0.35)
    c.setLineWidth(0.8)
    while y >= BOTTOM:
        c.line(LEFT, y, PAGE_W - RIGHT, y)
        y -= LINE_GAP


def write_pdf(path):
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle("I Am Thankful For")
    name_y = draw_header(c)
    lines_top = draw_title(c, name_y)
    draw_writing_lines(c, lines_top)
    c.save()


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_pdf(PDF_PATH)
    print(f"Wrote {PDF_PATH}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render entry.png: a one-page newspaper front page summing up the world
news of Sunday 29 November 2026. Six stories, one clean composition.

Output: 1024x1024 PNG, deterministic (no timestamps, no randomness).
Run: python3 render.py  -> writes entry.png next to this file.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (246, 243, 236)
NAVY = (22, 35, 63)
GOLD = (201, 162, 39)
GOLD_LIGHT = (232, 184, 75)
INK = (26, 26, 26)
MUTED = (90, 90, 90)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
RULE = (180, 172, 156)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 62)
F_DATE = font("DejaVuSans-Bold.ttf", 40)
F_KICKER = font("DejaVuSans.ttf", 22)
F_HEAD = font("DejaVuSans-Bold.ttf", 25)
F_BODY = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 18)
F_NUM = font("DejaVuSans-Bold.ttf", 24)

# (accent colour, headline, body) — facts as reported on 29 Nov 2026.
STORIES = [
    (
        (29, 78, 216),
        "SPAIN VOTES",
        "Snap general election: 38.6 million voters choose all 350 "
        "Congress seats. Polls put Feijóo's PP ahead, likely needing "
        "far-right Vox support to govern.",
    ),
    (
        (179, 38, 30),
        "AFGHANISTAN BLAST",
        "Blast beside a school in Asadabad, Kunar province: at least "
        "10 killed and 110 injured, mostly children.",
    ),
    (
        (109, 40, 217),
        "MYANMAR AIRSTRIKE",
        "Military airstrike hits a wedding venue in Moe Bye, Shan "
        "state: at least 21 killed, including 5 children, with the "
        "toll rising toward 30.",
    ),
    (
        (15, 118, 110),
        "RUSSIA-UKRAINE",
        "Russia says it downed 1,246 Ukrainian drones overnight; at "
        "least 10 killed in Ukraine, 7 in Nizhyn. US envoys Kushner "
        "and Witkoff met Putin in Moscow.",
    ),
    (
        (21, 128, 61),
        "ISRAEL UNITY TALKS",
        "Caretaker PM Netanyahu offers a rotating unity government led "
        "first by opposition leader Gadi Eisenkot. Coalition talks run "
        "to a 6 December deadline.",
    ),
    (
        (180, 83, 9),
        "BLACK FRIDAY RECORD",
        "US online sales hit a record $13.1 billion, up 11% on last "
        "year, according to Adobe Analytics.",
    ),
]


def wrap(draw, text, font_obj, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font_obj) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_card(draw, x, y, w, h, index, accent, headline, body):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=CARD, outline=BORDER, width=2)
    # Accent bar along the top of the card.
    draw.rounded_rectangle([x, y, x + w, y + 8], radius=4, fill=accent)
    draw.rectangle([x, y + 4, x + w, y + 8], fill=accent)

    pad = 20
    cx, cy = x + pad, y + 24
    # Number badge.
    draw.ellipse([cx, cy, cx + 44, cy + 44], fill=accent)
    num = str(index + 1)
    tw = draw.textlength(num, font=F_NUM)
    draw.text((cx + (44 - tw) / 2, cy + 8), num, font=F_NUM, fill=(255, 255, 255))
    # Headline beside the badge.
    hx = cx + 58
    hw = w - pad * 2 - 58
    head_lines = wrap(draw, headline, F_HEAD, hw)
    hy = cy + 2
    for line in head_lines[:2]:
        draw.text((hx, hy), line, font=F_HEAD, fill=INK)
        hy += 30
    # Body text below.
    by = y + 24 + 56
    body_lines = wrap(draw, body, F_BODY, w - pad * 2)
    for line in body_lines[:5]:
        draw.text((x + pad, by), line, font=F_BODY, fill=(58, 58, 58))
        by += 27


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead band.
    draw.rectangle([0, 0, W, 168], fill=NAVY)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=F_TITLE)
    draw.text(((W - tw) / 2, 22), title, font=F_TITLE, fill=(255, 255, 255))
    date = "SUNDAY 29 NOVEMBER 2026"
    dw = draw.textlength(date, font=F_DATE)
    draw.text(((W - dw) / 2, 100), date, font=F_DATE, fill=GOLD_LIGHT)
    draw.rectangle([0, 168, W, 172], fill=GOLD)

    # Kicker line under the masthead (shrunk until it fits the width).
    kicker = "Six stories from one day — Spain · Afghanistan · Myanmar · Ukraine · Israel · USA"
    kicker_font = F_KICKER
    while (draw.textlength(kicker, font=kicker_font) > W - 48
           and kicker_font.size > 14):
        kicker_font = font("DejaVuSans.ttf", kicker_font.size - 1)
    kw = draw.textlength(kicker, font=kicker_font)
    draw.text(((W - kw) / 2, 188), kicker, font=kicker_font, fill=MUTED)

    # Story grid: 2 columns x 3 rows.
    margin = 24
    gap = 16
    cell_w = (W - margin * 2 - gap) // 2
    cell_h = 240
    top = 226
    for i, (accent, headline, body) in enumerate(STORIES):
        col = i % 2
        row = i // 2
        x = margin + col * (cell_w + gap)
        y = top + row * (cell_h + gap)
        draw_card(draw, x, y, cell_w, cell_h, i, accent, headline, body)

    # Footer.
    foot = "All six events happened or were first reported on Sunday 29 November 2026."
    fw = draw.textlength(foot, font=F_FOOT)
    draw.text(((W - fw) / 2, 992), foot, font=F_FOOT, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

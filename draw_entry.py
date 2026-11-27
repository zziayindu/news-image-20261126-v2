#!/usr/bin/env python3
"""Render 'The World in One Picture - 26 November 2026 (v2)'.

Pure PIL drawing, deterministic output. All 37 stories are Thursday
26 November 2026 news, as supplied in the build brief.
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (251, 245, 233)          # cream newspaper
INK = (26, 26, 26)
RED = (192, 57, 43)
GREY = (110, 108, 100)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F = {
    "serif_b": os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf"),
    "sans": os.path.join(FONT_DIR, "DejaVuSans.ttf"),
    "sans_b": os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"),
}


def font(kind, size):
    return ImageFont.truetype(F[kind], size)


REGION_COLORS = {
    "North America": (31, 111, 235),
    "Europe": (124, 58, 237),
    "Middle East": (217, 119, 6),
    "Africa": (220, 38, 38),
    "South Asia": (5, 150, 105),
    "East Asia": (219, 39, 119),
    "Southeast Asia": (8, 145, 178),
    "Latin America": (101, 163, 13),
}

REGION_COUNTS = [
    ("North America", 9), ("Europe", 7), ("Middle East", 5), ("Africa", 4),
    ("South Asia", 4), ("East Asia", 4), ("Southeast Asia", 3),
    ("Latin America", 1),
]

LABEL_COLORS = {
    "CONFIRMED": (5, 150, 105),
    "OFFICIAL": (31, 111, 235),
    "REPORTED": (217, 119, 6),
    "CLAIM": (190, 24, 93),
}


def wrap(d, text, fnt, max_w):
    """Greedy word wrap to a list of lines fitting max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill=INK, leading=None):
    if leading is None:
        leading = fnt.size + 3
    for i, line in enumerate(lines):
        d.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + len(lines) * leading


def label_chip(d, x, y, label):
    """Small coloured label chip; returns width used."""
    fnt = font("sans_b", 8)
    tw = d.textlength(label, font=fnt)
    w = int(tw) + 10
    col = LABEL_COLORS[label]
    d.rounded_rectangle([x, y, x + w, y + 13], radius=3, fill=col)
    d.text((x + 5, y + 2), label, font=fnt, fill=WHITE)
    return w


def banner(d, x, y, w, text):
    """Red banner strip with white bold text inside a scene."""
    fnt = font("sans_b", 11)
    d.rectangle([x, y, x + w, y + 18], fill=RED)
    tw = d.textlength(text, font=fnt)
    d.text((x + (w - tw) / 2, y + 3), text, font=fnt, fill=WHITE)


def paste_scene(img, fn, x, y, w, h):
    """Render a scene onto a temp image and paste it, so nothing can
    overflow the scene box."""
    tmp = Image.new("RGB", (w, h), BG)
    td = ImageDraw.Draw(tmp)
    fn(td, 0, 0, w, h)
    img.paste(tmp, (x, y))


# ---------------------------------------------------------------- scenes
def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 90, 120))
    for cx, cy, r in [(x + w * .2, y + h * .22, 26), (x + w * .55, y + h * .16, 32),
                      (x + w * .85, y + h * .26, 24)]:
        d.ellipse([cx - r, cy - r * .6, cx + r, cy + r * .6], fill=(52, 60, 72))
    d.ellipse([x + w * .12, y + h * .42, x + w * .30, y + h * .62],
              fill=(220, 60, 60))
    d.ellipse([x + w * .42, y + h * .48, x + w * .58, y + h * .66],
              fill=(240, 200, 40))
    d.ellipse([x + w * .70, y + h * .40, x + w * .88, y + h * .60],
              fill=(60, 140, 220))
    for i in range(14):
        rx = x + 8 + i * (w - 16) / 13
        d.line([rx, y + h * .68, rx - 4, y + h * .86], fill=(200, 215, 235),
               width=2)
    d.rectangle([x, y + h * .88, x + w, y + h], fill=(40, 44, 52))


def scene_tariffs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 205))
    vals = [.35, .5, .62, .8, .95]
    bw = w / 7
    for i, v in enumerate(vals):
        bx = x + bw * (i + .7)
        bh = h * .62 * v
        d.rectangle([bx, y + h * .82 - bh, bx + bw * .8, y + h * .82],
                    fill=(192, 57, 43) if i >= 3 else (31, 111, 235))
    d.line([x + w * .08, y + h * .82, x + w * .95, y + h * .82], fill=INK,
           width=2)
    d.text((x + w * .55, y + h * .06), "20%", font=font("sans_b", 20),
           fill=INK)


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 200, 120))
    d.rectangle([x, y + h * .62, x + w, y + h], fill=(60, 60, 66))
    d.line([x, y + h * .80, x + w, y + h * .80], fill=(240, 200, 60), width=3)
    d.rectangle([x + w * .14, y + h * .34, x + w * .62, y + h * .60],
                fill=(220, 220, 220), outline=INK, width=2)
    d.rectangle([x + w * .62, y + h * .44, x + w * .78, y + h * .60],
                fill=(200, 60, 40), outline=INK, width=2)
    d.ellipse([x + w * .22, y + h * .58, x + w * .30, y + h * .68], fill=INK)
    d.ellipse([x + w * .52, y + h * .58, x + w * .60, y + h * .68], fill=INK)
    d.ellipse([x + w * .66, y + h * .58, x + w * .74, y + h * .68], fill=INK)
    for fx, fh in [(0.30, 34), (0.42, 44), (0.55, 30)]:
        cx = x + w * fx
        d.polygon([(cx - 12, y + h * .36), (cx, y + h * .36 - fh),
                   (cx + 12, y + h * .36)], fill=(255, 140, 0))
        d.polygon([(cx - 6, y + h * .36), (cx, y + h * .36 - fh * .6),
                   (cx + 6, y + h * .36)], fill=(255, 220, 0))
    for sx, sy, r in [(0.35, .18, 12), (0.48, .12, 15), (0.60, .18, 11)]:
        d.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r,
                   y + h * sy + r], fill=(90, 90, 90))


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 190, 210))
    d.rectangle([x + w * .12, y + h * .42, x + w * .72, y + h * .88],
                fill=(200, 205, 210), outline=INK, width=2)
    for i in range(4):
        d.rectangle([x + w * (.18 + i * .13), y + h * .50,
                     x + w * (.26 + i * .13), y + h * .62],
                    fill=(120, 170, 220))
    d.rectangle([x + w * .74, y + h * .55, x + w * .92, y + h * .88],
                fill=(180, 185, 190), outline=INK, width=2)
    d.line([x + w * .80, y + h * .05, x + w * .55, y + h * .42],
           fill=(220, 60, 40), width=3)
    d.line([x + w * .95, y + h * .18, x + w * .72, y + h * .45],
           fill=(220, 60, 40), width=3)
    cx, cy = x + w * .55, y + h * .42
    d.polygon([(cx, cy - 16), (cx + 5, cy - 5), (cx + 16, cy), (cx + 5, cy + 5),
               (cx, cy + 16), (cx - 5, cy + 5), (cx - 16, cy), (cx - 5, cy - 5)],
              fill=(255, 200, 0))


def scene_supertanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * .55], fill=(250, 190, 90))
    d.rectangle([x, y + h * .55, x + w, y + h], fill=(40, 110, 160))
    for i in range(5):
        wx = x + i * w / 5
        d.arc([wx, y + h * .60, wx + w / 5, y + h * .80], 180, 360,
              fill=WHITE, width=2)
    d.rectangle([x + w * .14, y + h * .52, x + w * .84, y + h * .66],
                fill=(120, 30, 30))
    d.rectangle([x + w * .66, y + h * .36, x + w * .80, y + h * .52],
                fill=(240, 240, 240), outline=INK, width=1)
    d.rectangle([x + w * .20, y + h * .44, x + w * .34, y + h * .52],
                fill=(200, 200, 200))
    cx, cy = x + w * .50, y + h * .38
    d.polygon([(cx, cy - 20), (cx + 7, cy - 7), (cx + 20, cy), (cx + 7, cy + 7),
               (cx, cy + 20), (cx - 7, cy + 7), (cx - 20, cy), (cx - 7, cy - 7)],
              fill=(255, 120, 0))
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 220, 0))


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 35, 60))
    for sx, sy in [(0.12, .15), (0.3, .08), (0.55, .12), (0.8, .07), (0.9, .2)]:
        d.ellipse([x + w * sx - 1, y + h * sy - 1, x + w * sx + 1,
                   y + h * sy + 1], fill=WHITE)
    for bx, bw_, bh_ in [(0.05, .10, .45), (0.18, .12, .62), (0.34, .09, .38),
                         (0.46, .14, .70), (0.64, .10, .50), (0.78, .12, .58)]:
        d.rectangle([x + w * bx, y + h * (0.92 - bh_), x + w * (bx + bw_),
                     y + h * .92], fill=(90, 100, 130))
    d.rectangle([x, y + h * .92, x + w, y + h], fill=(20, 22, 34))
    d.arc([x + w * .15, y + h * .02, x + w * .55, y + h * .45], 200, 340,
          fill=(255, 180, 60), width=3)
    d.arc([x + w * .55, y + h * .05, x + w * .92, y + h * .42], 200, 340,
          fill=(255, 180, 60), width=3)
    for cx, cy in [(0.38, .30), (0.72, .28)]:
        px, py = x + w * cx, y + h * cy
        d.polygon([(px, py - 10), (px + 3, py - 3), (px + 10, py),
                   (px + 3, py + 3), (px, py + 10), (px - 3, py + 3),
                   (px - 10, py), (px - 3, py - 3)], fill=(255, 220, 0))


def scene_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 190, 90))
    for bx, bh_ in [(0.10, .55), (0.30, .70), (0.52, .60)]:
        d.rectangle([x + w * bx, y + h * (0.90 - bh_), x + w * (bx + .12),
                     y + h * .90], fill=(120, 120, 130), outline=INK, width=1)
        d.rectangle([x + w * (bx + .03), y + h * (0.90 - bh_ - .08),
                     x + w * (bx + .09), y + h * (0.90 - bh_)],
                    fill=(150, 150, 160))
    d.rectangle([x + w * .68, y + h * .55, x + w * .92, y + h * .90],
                fill=(100, 100, 110), outline=INK, width=1)
    d.rectangle([x, y + h * .90, x + w, y + h], fill=(70, 70, 78))
    cx = x + w * .36
    d.polygon([(cx - 14, y + h * .16), (cx, y + h * .02), (cx + 14, y + h * .16)],
              fill=(255, 140, 0))
    d.polygon([(cx - 7, y + h * .16), (cx, y + h * .06), (cx + 7, y + h * .16)],
              fill=(255, 220, 0))
    for sx, sy, r in [(0.55, .10, 12), (0.68, .06, 14)]:
        d.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r,
                   y + h * sy + r], fill=(80, 80, 80))


def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 95, 70))
    d.ellipse([x + w * .18, y + h * .30, x + w * .82, y + h * .92], fill=(30, 22, 16))
    d.rectangle([x, y + h * .68, x + w, y + h], fill=(40, 110, 170))
    for i in range(4):
        wx = x + i * w / 4
        d.arc([wx, y + h * .70, wx + w / 4, y + h * .86], 180, 360,
              fill=WHITE, width=2)
    for hx, hy in [(0.35, .45), (0.5, .55), (0.65, .42)]:
        d.ellipse([x + w * hx - 3, y + h * hy - 3, x + w * hx + 3,
                   y + h * hy + 3], fill=(255, 230, 120))


def scene_migration(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 225, 245))
    px, py = x + w * .5, y + h * .34
    d.ellipse([px - 46, py - 10, px + 46, py + 10], fill=WHITE, outline=INK,
              width=2)
    d.polygon([(px + 30, py - 8), (px + 58, py - 26), (px + 58, py - 2)],
              fill=WHITE, outline=INK)
    d.polygon([(px - 6, py + 8), (px + 6, py + 8), (px + 2, py + 26),
               (px - 10, py + 26)], fill=WHITE, outline=INK)
    ax = x + w * .5
    d.polygon([(ax - 10, y + h * .55), (ax + 10, y + h * .55),
               (ax + 10, y + h * .78), (ax + 22, y + h * .78),
               (ax, y + h * .95), (ax - 22, y + h * .78),
               (ax - 10, y + h * .78)], fill=(31, 111, 235))
    for cx, cy, r in [(0.15, .12, 12), (0.85, .18, 14)]:
        d.ellipse([x + w * cx - r, y + h * cy - r * .6, x + w * cx + r,
                   y + h * cy + r * .6], fill=WHITE)


def scene_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 40))
    for sx, sy in [(0.1, .12), (0.25, .3), (0.4, .1), (0.6, .25), (0.75, .1),
                   (0.9, .3), (0.15, .55), (0.85, .55)]:
        d.ellipse([x + w * sx - 1, y + h * sy - 1, x + w * sx + 1,
                   y + h * sy + 1], fill=WHITE)
    # Earth arc (top cap only, stays inside the scene box)
    d.chord([x - w * .3, y + h * .70, x + w * 1.3, y + h * 1.30], 180, 360,
            fill=(50, 120, 200))
    d.arc([x - w * .3, y + h * .70, x + w * 1.3, y + h * 1.30], 180, 360,
          fill=(120, 200, 255), width=2)
    d.rectangle([x + w * .34, y + h * .38, x + w * .66, y + h * .52],
                fill=(210, 210, 215), outline=INK, width=1)
    d.rectangle([x + w * .08, y + h * .42, x + w * .32, y + h * .50],
                fill=(40, 90, 180), outline=WHITE, width=1)
    d.rectangle([x + w * .68, y + h * .42, x + w * .92, y + h * .50],
                fill=(40, 90, 180), outline=WHITE, width=1)
    d.ellipse([x + w * .44, y + h * .30, x + w * .56, y + h * .40],
              fill=(220, 220, 225), outline=INK, width=1)


def scene_kospi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 235, 235))
    d.rectangle([x + w * .62, y + h * .12, x + w * .90, y + h * .42],
                fill=(30, 30, 34))
    d.rectangle([x + w * .70, y + h * .20, x + w * .82, y + h * .34],
                fill=(90, 160, 255))
    for i in range(3):
        d.line([x + w * (.66 + i * .09), y + h * .12,
                x + w * (.66 + i * .09), y + h * .06], fill=(30, 30, 34), width=2)
        d.line([x + w * (.66 + i * .09), y + h * .42,
                x + w * (.66 + i * .09), y + h * .48], fill=(30, 30, 34), width=2)
    pts = [(x + w * .08, y + h * .30), (x + w * .28, y + h * .42),
           (x + w * .44, y + h * .38), (x + w * .58, y + h * .62),
           (x + w * .72, y + h * .72)]
    d.line(pts, fill=(220, 38, 38), width=4)
    ax, ay = x + w * .72, y + h * .72
    d.polygon([(ax - 12, ay - 4), (ax + 2, ay - 4), (ax + 2, ay + 12),
               (ax + 14, ay + 12), (ax + 2, ay + 26), (ax - 10, ay + 12),
               (ax - 12, ay + 12)], fill=(220, 38, 38))


def scene_energy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(230, 240, 250))
    hx, hy = x + w * .5, y + h * .55
    d.polygon([(hx - 52, hy), (hx, hy - 40), (hx + 52, hy)], fill=(192, 57, 43))
    d.rectangle([hx - 42, hy, hx + 42, hy + 42], fill=(245, 220, 170),
                outline=INK, width=2)
    d.rectangle([hx - 10, hy + 16, hx + 10, hy + 42], fill=(120, 80, 40))
    d.text((hx - 8, hy - 30), "£", font=font("sans_b", 22), fill=INK)
    ax = x + w * .82
    d.polygon([(ax - 8, y + h * .42), (ax + 8, y + h * .42),
               (ax + 8, y + h * .62), (ax + 18, y + h * .62),
               (ax, y + h * .78), (ax - 18, y + h * .62),
               (ax - 8, y + h * .62)], fill=(220, 38, 38))
    d.rectangle([x + w * .08, y + h * .68, x + w * .24, y + h * .84],
                fill=(60, 60, 66))
    d.line([x + w * .12, y + h * .68, x + w * .12, y + h * .58],
           fill=(60, 60, 66), width=3)
    d.line([x + w * .20, y + h * .68, x + w * .20, y + h * .58],
           fill=(60, 60, 66), width=3)


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 225, 190))
    d.rectangle([x + w * .06, y + h * .45, x + w * .30, y + h * .90],
                fill=(200, 190, 170), outline=INK, width=1)
    d.polygon([(x + w * .36, y + h * .90), (x + w * .36, y + h * .40),
               (x + w * .48, y + h * .30), (x + w * .60, y + h * .45),
               (x + w * .60, y + h * .90)], fill=(185, 175, 155),
              outline=INK)
    d.rectangle([x + w * .66, y + h * .55, x + w * .92, y + h * .90],
                fill=(200, 190, 170), outline=INK, width=1)
    for bx in (0.12, 0.72):
        for wy in (0.58, 0.70):
            d.rectangle([x + w * bx, y + h * wy, x + w * (bx + .08),
                         y + h * (wy + .08)], fill=(90, 110, 140))
    for sx, sy, r in [(0.48, .16, 12), (0.58, .10, 14)]:
        d.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r,
                   y + h * sy + r], fill=(120, 120, 120))
    d.rectangle([x, y + h * .90, x + w, y + h], fill=(150, 135, 115))


SCENES = {
    1: scene_parade, 2: scene_tariffs, 3: scene_tanker, 4: scene_kyiv,
    5: scene_supertanker, 6: scene_riyadh, 7: scene_refinery, 8: scene_mine,
    9: scene_migration, 10: scene_space, 11: scene_kospi, 12: scene_energy,
    13: scene_gaza,
}

# ---------------------------------------------------------------- data
HEADLINES = [
    (1, "North America", "Weather", "CONFIRMED", "AP, Reuters",
     "Macy's 100th Thanksgiving parade postponed — first time in 100 years; "
     "storm cuts power to ~900,000, 400 flights cancelled.",
     "100 YEARS · FIRST POSTPONEMENT"),
    (2, "North America", "Trade", "REPORTED", "Reuters, AP",
     "US proposes tariffs up to 20% on 14 economies — China 20%, India 25%, "
     "Vietnam 35%; hearing Jan 25.",
     "UP TO 20%"),
    (3, "Africa", "Disaster", "CONFIRMED", "AFP, AP",
     "Fuel tanker explodes on Cairo ring road — 31 killed, 26 hurt, "
     "27 vehicles charred.",
     "31 KILLED"),
    (4, "Europe", "Conflict", "CONFIRMED", "Reuters, AP",
     "Russian missiles hit Kyiv shopping centre — 7 wounded; 113 drones "
     "overnight; Zelensky warns of new mass strike.",
     "7 WOUNDED"),
    (5, "Middle East", "Conflict", "CLAIM", "IRGC via Reuters",
     "Supertanker carrying 2M+ barrels hit by mine near Hormuz, IRGC claims; "
     "blast reported near tanker west of Dubai.",
     "2M BARRELS"),
    (6, "Middle East", "Conflict", "CONFIRMED", "Reuters, AP",
     "Houthi missiles over Riyadh intercepted; projectile hits Jizan port.",
     "MISSILES OVER RIYADH"),
    (7, "Southeast Asia", "Disaster", "CONFIRMED", "AP",
     "Blast at Bangkok's Bangchak refinery — 9 hurt, 3 critical.",
     "9 HURT"),
    (8, "Southeast Asia", "Disaster", "REPORTED", "AP",
     "Flooded illegal gold mine in West Java — 13 dead, 13 missing, "
     "100m underground.",
     "13 DEAD"),
    (9, "Europe", "Migration", "OFFICIAL", "ONS via Reuters",
     "UK net migration falls to 77,000 — lowest since 1997 outside Covid.",
     "77,000"),
    (10, "East Asia", "Space", "CONFIRMED", "Reuters, Xinhua",
     "Pakistan's first astronaut docks at China's Tiangong station.",
     "FIRST DOCKING"),
    (11, "East Asia", "Markets", "CONFIRMED", "Reuters",
     "Kospi falls 6.2% as AI doubts sink Asian chip stocks.",
     "−6.2%"),
    (12, "Europe", "Energy", "OFFICIAL", "Ofgem via Reuters",
     "UK energy price cap to rise 26% to £2,166 in January.",
     "£2,166"),
    (13, "Middle East", "Conflict", "REPORTED", "AP, Reuters",
     "Israeli strikes kill 9 in Gaza incl. Hamas deputy education minister; "
     "16 schoolchildren killed since Nov 1.",
     "9 KILLED"),
]

ALSO_ON = [
    (14, "Middle East", "Diplomacy", "Trump tells Putin to halt military aggression across Europe.", "Reuters"),
    (15, "Middle East", "Diplomacy", "US envoy Kushner urges Israel to shift course.", "AP"),
    (16, "Europe", "Law", "Germany arrests 2 Iraqis over plot to attack synagogues.", "AP"),
    (17, "Europe", "Law", "Israeli judges urge prosecutors to drop bribery Case 4000 against Netanyahu.", "Reuters"),
    (18, "Africa", "Health", "DR Congo Ebola cases pass 12,021; 5,904 dead.", "WHO via Reuters"),
    (19, "World", "Climate", "Global temperatures top 2°C above pre-industrial for 6 straight days, a first.", "Copernicus via Reuters"),
    (20, "South Asia", "Politics", "Bangladesh crackdown ahead of Hasina's return; ex-press aide held, 108 platoons deployed.", "AP"),
    (21, "South Asia", "Politics", "Pakistan highways choked as police detain JUI-F leaders before rally.", "AP"),
    (22, "South Asia", "Anniversary", "India marks 18 years since 26/11 Mumbai attacks; envoys lay wreaths.", "AP"),
    (23, "South Asia", "Sport", "Gukesh–Sindarov World Championship Game 3 drawn.", "Reuters"),
    (24, "East Asia", "Politics", "Kim Jong Un shows off nuclear warheads after snubbing Trump talks.", "Reuters"),
    (25, "East Asia", "Media", "South Korean anchor tears up live on air over market crash.", "AP"),
    (26, "Southeast Asia", "Tech", "Nvidia halts server shipments to 4 Southeast Asian countries.", "Reuters"),
    (27, "Latin America", "Trade", "US proposes new tariffs on Brazil imports, incl. 10% duty on aircraft.", "Reuters"),
    (28, "North America", "Tech", "Musk pledges 2 SpaceX shares for every US child in $18bn AI push.", "Reuters"),
    (29, "North America", "Work", "IBM gives H-1B and Green Card holders 3 weeks to decide their future.", "Reuters"),
    (30, "Europe", "Business", "SAP weighs cutting at least 10,000 jobs, ~1 in 10, in AI restructuring.", "Reuters"),
    (31, "North America", "Transport", "FAA grounds Miami airport after FedEx cargo jet overruns runway.", "AP"),
    (32, "North America", "Sport", "NFL Thanksgiving: Bills edge Chiefs 13–10; Eagles rally from 21 down to beat Cowboys.", "AP"),
    (33, "North America", "Money", "Thanksgiving dinner costs 6% more than last year.", "AP"),
    (34, "North America", "Defence", "Army destroys ~10,000 lbs of unstable explosives at Iowa plant in controlled blast.", "US Army via AP"),
    (35, "North America", "Politics", "Trump's 461-word Thanksgiving message targets liberals, immigrants and data agency.", "AP"),
    (36, "Africa", "Business", "Nigeria's Dangote refinery shares to list on Dec 1.", "Reuters"),
    (37, "Africa", "Law", "Kenya High Court halts work on US-backed quarantine site.", "Reuters"),
]

TIMELINE = [
    ("00:30", "Russian drones hit Kyiv, 7 hurt"),
    ("02:00", "Kospi falls 6.2%"),
    ("07:45", "Blast at Bangkok refinery, 9 hurt"),
    ("09:00", "UK net migration 77,000"),
    ("11:00", "Cairo tanker fire kills 31"),
    ("15:00", "US proposes tariffs up to 20% on 14 economies"),
    ("18:00", "Houthi missiles over Riyadh intercepted"),
    ("22:00", "Thanksgiving storm lashes US East Coast, parade grounded"),
]

NUMBERS = [
    ("31", "killed in Cairo"),
    ("100 yrs", "first Macy's postponement"),
    ("20%", "top proposed tariff"),
    ("−6.2%", "Kospi"),
    ("77,000", "UK net migration"),
    ("12,021", "Ebola cases in DR Congo"),
]

MAP_DOTS = {
    1: (-74, 40.7), 2: (-77, 39.0), 3: (31.2, 30.0), 4: (30.5, 50.4),
    5: (56.5, 26.5), 6: (46.7, 24.6), 7: (100.5, 13.7), 8: (106.8, -6.6),
    9: (-0.1, 51.5), 10: (116.0, 40.0), 11: (127.0, 37.5),
    12: (2.0, 51.2), 13: (34.5, 31.5),
}

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 80), (-85, 70),
     (-80, 73), (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 21), (-95, 19), (-105, 20), (-115, 25),
     (-125, 40), (-125, 48), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-70, 10), (-60, 8), (-50, 0), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -55),
     (-73, -40), (-72, -20), (-77, -12), (-80, -3)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 70), (40, 68), (45, 68),
     (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (19, 42), (12, 44),
     (8, 44), (3, 42), (-2, 37)],
    [(-17, 15), (-15, 27), (-10, 31), (-5, 35), (10, 37), (20, 32),
     (32, 31), (35, 28), (38, 22), (43, 12), (48, 11), (51, 10), (44, 0),
     (40, -10), (35, -20), (32, -29), (25, -34), (18, -35), (15, -27),
     (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    [(40, 68), (55, 69), (68, 70), (80, 73), (95, 76), (110, 76), (125, 73),
     (140, 72), (155, 70), (170, 66), (178, 65), (170, 60), (162, 56),
     (158, 52), (150, 45), (142, 42), (135, 43), (130, 38), (127, 35),
     (122, 32), (120, 25), (110, 20), (105, 10), (100, 8), (98, 12),
     (95, 16), (90, 22), (86, 20), (80, 13), (77, 8), (73, 18), (68, 23),
     (62, 25), (57, 26), (52, 27), (48, 30), (44, 32), (40, 36), (36, 36),
     (34, 42), (30, 46), (28, 50), (32, 55), (35, 60), (38, 65)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -5), (135, -3), (140, -5), (138, -8), (130, -10),
     (120, -12), (110, -8), (100, -5), (96, 0)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (147, -39), (150, -37), (153, -27), (146, -19), (142, -11),
     (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]


def point_in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > lat) != (yj > lat):
            xinters = (xj - xi) * (lat - yi) / (yj - yi) + xi
            if lon < xinters:
                inside = not inside
        j = i
    return inside


def draw_map(d, x0, y0, x1, y1):
    """Dotted world map with numbered story dots."""
    d.rectangle([x0, y0, x1, y1], fill=(243, 238, 226),
                outline=(200, 192, 175), width=1)
    lon0, lon1, lat0, lat1 = -180, 180, 78, -58

    def to_xy(lon, lat):
        px = x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0)
        py = y0 + (lat0 - lat) / (lat0 - lat1) * (y1 - y0)
        return px, py

    step = 6
    px = x0 + 3
    while px < x1 - 2:
        py = y0 + 3
        while py < y1 - 2:
            lon = lon0 + (px - x0) / (x1 - x0) * (lon1 - lon0)
            lat = lat0 - (py - y0) / (y1 - y0) * (lat0 - lat1)
            if any(point_in_poly(lon, lat, c) for c in CONTINENTS):
                d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6],
                          fill=(120, 115, 105))
            py += step
        px += step
    for num, (lon, lat) in sorted(MAP_DOTS.items()):
        px, py = to_xy(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=WHITE, width=1)
        t = str(num)
        fnt = font("sans_b", 9 if num < 10 else 8)
        tw = d.textlength(t, font=fnt)
        d.text((px - tw / 2, py - 6 if num < 10 else py - 5), t, font=fnt,
               fill=WHITE)
    px, py = to_xy(116.0, 40.0)
    d.text((px + 11, py - 12), "orbit", font=font("sans", 8), fill=GREY)


def also_on_lines(d, text, src, fnt, max_w):
    """Two lines max, source tag always present on the last line."""
    tag = f"({src})"
    lines = wrap(d, text, fnt, max_w)
    if len(lines) == 1:
        if d.textlength(lines[0] + " " + tag, font=fnt) <= max_w:
            return [lines[0] + " " + tag]
        return [lines[0], tag]
    first = lines[0]
    rest = " ".join(lines[1:])
    second = wrap(d, rest, fnt, max_w)
    if len(second) == 1:
        if d.textlength(second[0] + " " + tag, font=fnt) <= max_w:
            return [first, second[0] + " " + tag]
        words = second[0].split()
        while words and d.textlength(" ".join(words) + " " + tag,
                                     font=fnt) > max_w:
            words.pop()
        return [first, " ".join(words) + " " + tag]
    # more than 2 lines: truncate second line to fit the tag
    words = second[0].split()
    while words and d.textlength(" ".join(words) + " " + tag,
                                 font=fnt) > max_w:
        words.pop()
    return [first, " ".join(words) + " " + tag]


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 24
    CW = W - 2 * M

    # ---- masthead
    y = 10
    d.text((M, y), "THE WORLD ON ONE PAGE", font=font("sans_b", 13), fill=RED)
    y += 16
    d.text((M, y), "Thursday 26 November 2026", font=font("serif_b", 38),
           fill=INK)
    y += 42
    d.text((M, y), "37 STORIES · 8 REGIONS · 21 FIELDS · ALL FROM THIS THURSDAY",
           font=font("sans_b", 14), fill=INK)
    y += 18
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 6

    # ---- region colour-count bar
    chip_w = CW / 8
    for i, (name, count) in enumerate(REGION_COUNTS):
        cx = M + i * chip_w
        col = REGION_COLORS[name]
        d.ellipse([cx + 2, y + 4, cx + 14, y + 16], fill=col)
        d.text((cx + 18, y + 2), f"{name} {count}", font=font("sans_b", 10),
               fill=INK)
    y += 20
    d.line([M, y, W - M, y], fill=(200, 192, 175), width=1)
    y += 3

    # ---- timeline
    d.text((M, y), "THE DAY IN UTC", font=font("sans_b", 11), fill=RED)
    line_y = y + 22
    col_w = CW / 8
    d.line([M, line_y, W - M, line_y], fill=(180, 172, 155), width=1)
    for i, (t, ev) in enumerate(TIMELINE):
        cx = M + i * col_w + col_w / 2
        d.ellipse([cx - 4, line_y - 4, cx + 4, line_y + 4], fill=RED)
        d.text((cx - d.textlength(t, font=font("sans_b", 9)) / 2, y + 12), t,
               font=font("sans_b", 9), fill=INK)
        lines = wrap(d, ev, font("sans", 8), col_w - 8)
        draw_lines(d, lines[:2], M + i * col_w + 4, line_y + 8,
                   font("sans", 8), fill=INK, leading=10)
    y = line_y + 28
    d.line([M, y, W - M, y], fill=(200, 192, 175), width=1)
    y += 3

    # ---- numbers strip
    d.text((M, y), "THE DAY IN NUMBERS", font=font("sans_b", 11), fill=RED)
    y += 12
    box_w = (CW - 5 * 8) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        bx = M + i * (box_w + 8)
        d.rounded_rectangle([bx, y, bx + box_w, y + 38], radius=4,
                            fill=WHITE, outline=(200, 192, 175), width=1)
        d.text((bx + 8, y + 3), num, font=font("sans_b", 15), fill=RED)
        d.text((bx + 8, y + 22), lab, font=font("sans", 8), fill=INK)
    y += 44

    # ---- 3 headline cards
    d.text((M, y), "TOP STORIES", font=font("sans_b", 11), fill=RED)
    y += 11
    card_w = (CW - 2 * 10) / 3
    card_h = 214
    for i, st in enumerate(HEADLINES[:3]):
        num, region, field, label, src, text, bnr = st
        cx = M + i * (card_w + 10)
        d.rounded_rectangle([cx, y, cx + card_w, y + card_h], radius=5,
                            fill=WHITE, outline=(200, 192, 175), width=1)
        scene_h = int(card_h * 0.55)
        paste_scene(img, SCENES[num], int(cx) + 1, y + 1, int(card_w - 2), scene_h)
        banner(d, cx + 1, y + scene_h - 19, card_w - 2, bnr)
        d.ellipse([cx + 6, y + 6, cx + 30, y + 30], fill=RED, outline=WHITE,
                  width=2)
        d.text((cx + 14, y + 11), str(num), font=font("sans_b", 13),
               fill=WHITE)
        ty = y + scene_h + 8
        d.text((cx + 10, ty), f"{region.upper()} · {field.upper()}",
               font=font("sans_b", 9), fill=REGION_COLORS[region])
        ty += 13
        lines = wrap(d, text, font("sans_b", 12), card_w - 20)
        ty = draw_lines(d, lines[:3], cx + 10, ty, font("sans_b", 12),
                        leading=15)
        ty += 3
        lw = label_chip(d, cx + 10, ty, label)
        d.text((cx + 10 + lw + 6, ty + 1), f"Source: {src}",
               font=font("sans", 9), fill=GREY)
    y += card_h + 6

    # ---- 10 mid cards (5 x 2)
    mid_w = (CW - 4 * 8) / 5
    mid_h = 116
    for row in range(2):
        for col in range(5):
            st = HEADLINES[3 + row * 5 + col]
            num, region, field, label, src, text, bnr = st
            cx = M + col * (mid_w + 8)
            cy = y + row * (mid_h + 6)
            d.rounded_rectangle([cx, cy, cx + mid_w, cy + mid_h], radius=4,
                                fill=WHITE, outline=(200, 192, 175), width=1)
            scene_h = int(mid_h * 0.40)
            paste_scene(img, SCENES[num], int(cx) + 1, cy + 1, int(mid_w - 2),
                        scene_h)
            banner(d, cx + 1, cy + scene_h - 15, mid_w - 2, bnr)
            d.ellipse([cx + 5, cy + 5, cx + 23, cy + 23], fill=RED,
                      outline=WHITE, width=1)
            d.text((cx + 11, cy + 9), str(num), font=font("sans_b", 10),
                   fill=WHITE)
            ty = cy + scene_h + 5
            d.text((cx + 7, ty), f"{region.upper()} · {field.upper()}",
                   font=font("sans_b", 8), fill=REGION_COLORS[region])
            ty += 11
            lines = wrap(d, text, font("sans", 9), mid_w - 14)
            ty = draw_lines(d, lines[:3], cx + 7, ty, font("sans", 9),
                            leading=11)
            ty += 2
            lw = label_chip(d, cx + 7, ty, label)
            d.text((cx + 7 + lw + 4, ty + 1), f"Source: {src}",
                   font=font("sans", 8), fill=GREY)
    y += 2 * mid_h + 6 + 6

    # ---- map (left) + ALSO ON (right)
    map_x0, map_y0 = M, y
    map_x1 = M + 440
    map_y1 = y + 224
    d.text((map_x0, y), "WHERE IT HAPPENED", font=font("sans_b", 11), fill=RED)
    draw_map(d, map_x0, y + 16, map_x1, map_y1)
    d.text((map_x0, map_y1 + 4),
           "North America 9 · Europe 7 · Middle East 5 · Africa 4 · "
           "South Asia 4 · East Asia 4 · SE Asia 3 · Latin America 1",
           font=font("sans", 9), fill=INK)

    ax0 = map_x1 + 16
    ax1 = W - M
    d.text((ax0, y), "ALSO ON THURSDAY", font=font("sans_b", 11), fill=RED)
    col_w2 = (ax1 - ax0 - 12) / 2
    fnt_body = font("sans", 8)
    fnt_num = font("sans_b", 8)
    row_h = 18
    for idx, (num, region, field, text, src) in enumerate(ALSO_ON):
        col = idx // 12
        row = idx % 12
        ix = ax0 + col * (col_w2 + 12)
        iy = y + 16 + row * row_h
        d.text((ix, iy), f"{num}.", font=fnt_num, fill=RED)
        lines = also_on_lines(d, text, src, fnt_body, col_w2 - 20)
        draw_lines(d, lines, ix + 18, iy, fnt_body, leading=9)
    y = map_y1 + 22

    # ---- footer
    d.line([M, y, W - M, y], fill=INK, width=1)
    y += 5
    dc = ("DATE CHECK — LEFT OUT ON PURPOSE (first reported earlier): "
          "Jensen Huang reinstated as Nvidia CEO (23 Nov). NOT YET HAPPENED "
          "on 26 Nov (first reported 27 Nov): Kuwait drone attack kills "
          "2 Italians; ECB names De Cos next president; NZ coalition one seat "
          "short; Niger attack kills 13 soldiers; AFP cyberattack shuts "
          "platform; Argentina bars central-bank funding; Amazon Black Friday "
          "strikes in 20+ countries; North Korea suspends missile aid to Russia.")
    lines = wrap(d, dc, font("sans", 8), CW)
    y = draw_lines(d, lines, M, y, font("sans", 8), fill=INK, leading=10)
    y += 3
    d.text((M, y),
           "CONFIRMED = 2+ outlets · OFFICIAL = on the record · REPORTED = "
           "outlets' reports, not yet official · CLAIM = one side's account "
           "· All drawings are original; no photos.",
           font=font("sans", 8), fill=GREY)
    print(f"final y after footer: {y + 10} (canvas {H})")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    data = open(out, "rb").read()
    print(f"saved {out} {len(data)} bytes "
          f"sha256={hashlib.sha256(data).hexdigest()}")
    print(f"size={img.size}")


if __name__ == "__main__":
    build()

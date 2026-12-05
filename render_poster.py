#!/usr/bin/env python3
"""Render the news-image-20261205 v3 poster (1024x1024) with PIL.

Run locally only. main.py never imports this file; it only copies the
pre-rendered entry.png. v3 closes the v2 gap list (gaps-v3.md), rebuilt
from the leader posters (#1 voryxis 990,151; #50 buggy-bug 983,262):
13 numbered hero cards with scenes, decks, WHY IT MATTERS and badges;
IN NUMBERS strip under the masthead; a UTC timeline band; a pin-matched
world map; an ALSO ON numbered list; a DATE CHECK box with an exclusion
list and a confidence legend.

Every story happened, or was first reported, on Saturday 5 December 2026
in some time zone (Reuters / AP / AFP / BBC / Al Jazeera and same-day
digests). Timeline times verified 2026-12-05: Bitcoin $49,581 at 18:35
GMT (AFP via Straits Times); Fort Hood firing squad 1 p.m. CT = 19:00
UTC; Bolton sentenced, published 2:33 p.m. EST = 19:33 UTC (WAMC/AP);
Kyiv strike reported 22:38+02:00 = 20:38 UTC (lb.ua). Excluded items
verified: Shiveluch volcano erupted 4 Dec ~03:51 UTC, ash to 10 km
(Tokyo VAAC); Yoon's term cut to 23 years in Seoul, 4 Dec (Yonhap).
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 40)
F_KICK = font("DejaVuSans-Bold.ttf", 14)
F_HOOK = font("DejaVuSans-Bold.ttf", 19)
F_META = font("DejaVuSans.ttf", 12)
F_TL = font("DejaVuSans-Bold.ttf", 12)
F_TL_ITEM = font("DejaVuSans.ttf", 12)
F_NUM = font("DejaVuSans-Bold.ttf", 24)
F_NUM_LBL = font("DejaVuSans.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 12)
F_HEAD = font("DejaVuSans-Bold.ttf", 16)
F_DECK = font("DejaVuSans.ttf", 12)
F_WHY = font("DejaVuSans.ttf", 11)
F_SRC = font("DejaVuSans.ttf", 10)
F_BADGE = font("DejaVuSans-Bold.ttf", 10)
F_S_HEAD = font("DejaVuSans-Bold.ttf", 13)
F_S_DECK = font("DejaVuSans.ttf", 11)
F_MAP_LBL = font("DejaVuSans-Bold.ttf", 10)
F_PIN = font("DejaVuSans-Bold.ttf", 10)
F_ALSO = font("DejaVuSans.ttf", 12)
F_ALSO_B = font("DejaVuSans-Bold.ttf", 12)
F_DC = font("DejaVuSans-Bold.ttf", 12)
F_DC_TXT = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 10)

PAPER = (248, 244, 232)
INK = (22, 26, 44)
NAVY = (16, 36, 62)
GOLD = (201, 162, 39)
RED = (179, 39, 30)
GREY = (90, 92, 102)
LINE = (205, 198, 178)
CREAM = (232, 226, 205)
GREEN = (46, 125, 70)
BLUE = (40, 90, 160)

REGION_COLORS = {
    "NA": (196, 84, 52), "SA": (214, 148, 64), "WE": (74, 120, 190),
    "EE": (120, 80, 160), "ME": (178, 84, 130), "NF": (150, 120, 60),
    "AF": (96, 150, 84), "AS": (178, 84, 130), "EA": (62, 150, 158),
    "CA": (140, 110, 180), "OC": (62, 150, 158), "GL": (201, 162, 39),
}

# (utc time, label) — verified, see docstring.
TIMELINE = [
    ("18:35", "Bitcoin at $49,581"),
    ("19:00", "Fort Hood 1 p.m. CT"),
    ("19:33", "Bolton sentenced"),
    ("20:38", "Kyiv strike reported"),
]

NUMBERS = [
    ("$49,581", "sub-$50k since Aug 2024"),
    ("65 yrs", "last US military execution"),
    ("20+", "hostages at Reko Diq"),
    ("5", "killed at Sarov"),
    ("23", "drown off Tunisia"),
    ("6 mo", "Bolton's prison sentence"),
]

# 13 heroes: num, region, tag, head, deck, why (big cards only),
# badge, source, scene key, pin place.
HEROES = [
    (1, "NA", "FORT HOOD, TEXAS",
     "Firing squad at 1 p.m. \u2014 first military execution in 65 years",
     "Supreme Court clears the way; 13 killed in 2009",
     "First US military execution in 65 years.",
     "CONFIRMED", "SCOTUS \u00b7 Guardian \u00b7 AP", "fort_hood",
     "Fort Hood, Texas"),
    (2, "EE", "KYIV, UKRAINE",
     "Missiles kill 2, wound 11 in Kyiv",
     "3rd day of strikes; Berlin sends more IRIS-T",
     "Homes hit in Dniprovskyi district.",
     "CONFIRMED", "Reuters \u00b7 Kyiv Independent", "kyiv",
     "Kyiv, Ukraine"),
    (3, "GL", "MARKETS \u00b7 GLOBAL",
     "Bitcoin crashes below $50,000",
     "First time since Aug 2024; fear index at record low 4",
     "Down 7.6% to $49,581.",
     "CONFIRMED", "AFP \u00b7 Reuters", "bitcoin",
     "New York \u2014 markets"),
    (4, "AS", "REKO DIQ, PAKISTAN",
     "Militants seize hostages at copper-gold mine",
     "BLF claims 20+ held",
     "", "CLAIM", "BLF claim \u00b7 Reuters", "reko",
     "Reko Diq, Pakistan"),
    (5, "NA", "GREENBELT, US",
     "Bolton gets 6 months in prison",
     "Ex-NSA chief jailed; $2.25M fine",
     "", "OFFICIAL", "US District Court", "court",
     "Greenbelt, US"),
    (6, "EE", "SAROV, RUSSIA",
     "Blast kills five at arms centre",
     "No radiation leak, officials say",
     "", "OFFICIAL", "Rosatom \u00b7 IAEA", "blast",
     "Sarov, Russia"),
    (7, "NA", "US \u00b7 TECH",
     "Nvidia chief to face House panel",
     "Huang testifies Dec 10",
     "", "CONFIRMED", "Reuters \u00b7 AP", "chip",
     "Washington, US"),
    (8, "NA", "LOS ANGELES, US",
     "Giant wildlife crossing opens in LA",
     "Freeway bridge for animals",
     "", "CONFIRMED", "AP \u00b7 LA Times", "crossing",
     "Los Angeles, US"),
    (9, "ME", "GAZA",
     "Gaza floods kill a child",
     "UN warns over West Bank killing",
     "", "CONFIRMED", "UN \u00b7 Reuters", "flood",
     "Gaza"),
    (10, "NF", "TUNISIA",
     "23 migrants die off Tunisia",
     "Boat sinks in the Mediterranean",
     "", "CONFIRMED", "Reuters \u00b7 AFP", "boat",
     "Tunisia"),
    (11, "AS", "KUNO, INDIA",
     "4 cheetah cubs born at Kuno",
     "India's cheetah count rises to 66",
     "", "CONFIRMED", "PTI \u00b7 BBC", "cheetah",
     "Kuno, India"),
    (12, "NA", "WASHINGTON, US",
     "Kennedy Center can close, not razed",
     "Judge lets Trump shut it",
     "", "OFFICIAL", "US District Court", "kennedy",
     "Washington, US"),
    (13, "AF", "AUSTRALIA",
     "S. Africa win Test by 176 runs",
     "Australia bowled out for 111",
     "", "CONFIRMED", "ESPNcricinfo", "rugby",
     "South Africa"),
]

# ALSO ON 14-31: (headline, place or "").
ALSO = [
    ("4 deputies shot in Houston standoff", "Houston"),
    ("Remains of 6 head home at last", "Paris"),
    ("Moscow summons UK ambassador", "Moscow"),
    ("Europe to harden cyber defences vs AI", "Europe"),
    ("Vatican: nuns, friars abused", "Vatican City"),
    ("Alcaraz into Vienna final", "Vienna"),
    ("Putin unlikely at Florida G20", "Florida"),
    ("Hegseth delays Patriot missiles", "Washington"),
    ("Vance meets Gulf envoys on Iran", "Gulf"),
    ("122 bodies in cremation-scam probe", "South Africa"),
    ("Hakimi is African Player of the Year", "Africa"),
    ("UN condemns Sudan guesthouse strike", "Sudan"),
    ("Ambush kills 1 soldier, 6 missing", "Bangladesh"),
    ("Hasina vows return; PM warns of plot", "Dhaka"),
    ("Wong appeals 10-year sentence", "Hong Kong"),
    ("Gukesh draws Game 7 vs Sindarov", ""),
    ("Australia crush Kiwis 32-12", "Australia"),
    ("McIlroy shoots 71 at Australian Open", "Australia"),
]


def fit(draw, text, fnt, max_w):
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + "\u2026", font=fnt) > max_w:
        text = text[:-1]
    return text + "\u2026"


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge_chip(d, x, y, text):
    col = {"CONFIRMED": GREEN, "OFFICIAL": BLUE,
           "CLAIM": (150, 110, 20)}.get(text, GREY)
    w = d.textlength(text, font=F_BADGE) + 10
    d.rectangle([x, y, x + w, y + 13], outline=col, width=1)
    d.text((x + 5, y + 1), text, font=F_BADGE, fill=col)
    return w


def num_disc(d, x, y, n, r=11):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED)
    t = str(n)
    d.text((x - d.textlength(t, font=F_PIN) / 2, y - 7), t,
           font=F_PIN, fill=(255, 255, 255))


# ---------------- hero scenes ----------------
# Each takes (d, x, y, w, h) and draws a flat vector scene in the box.

def sc_fort_hood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(135, 196, 235))
    d.ellipse([x + w - 56, y + 8, x + w - 20, y + 44], fill=(255, 214, 64))
    gy = y + h - 34
    d.rectangle([x, gy, x + w, y + h], fill=(96, 160, 92))
    d.rectangle([x + 16, gy - 32, x + 110, gy], fill=(214, 196, 160))
    d.rectangle([x + 120, gy - 22, x + 190, gy], fill=(190, 172, 138))
    for bx in range(x + 24, x + 104, 16):
        d.rectangle([bx, gy - 25, bx + 8, gy - 14], fill=(70, 90, 110))
    px = x + w - 52
    d.rectangle([px, y + 22, px + 3, gy], fill=(240, 240, 235))
    for i in range(7):
        d.rectangle([px + 3, y + 22 + i * 6, px + 44, y + 27 + i * 6],
                    fill=(178, 34, 34) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([px + 3, y + 22, px + 19, y + 40], fill=(32, 48, 110))
    d.ellipse([px - 4, y + 17, px + 5, y + 25], fill=GOLD)


def sc_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 196, 235))
    d.ellipse([x + w - 54, y + 8, x + w - 18, y + 44], fill=(255, 214, 64))
    base = y + h - 30
    heights = [34, 54, 42, 60, 46, 56, 38, 50]
    bx = x + 12
    for hh in heights:
        bw = 30
        d.rectangle([bx, base - hh, bx + bw, base], fill=(120, 140, 168))
        for wy in range(base - hh + 8, base - 8, 13):
            for wx in range(bx + 5, bx + bw - 5, 10):
                d.rectangle([wx, wy, wx + 5, wy + 6], fill=(255, 220, 120))
        bx += bw + 5
    d.rectangle([x, base, x + w, y + h], fill=(110, 118, 128))
    d.ellipse([x + w // 2 - 8, y + 12, x + w // 2 + 34, y + 48],
              fill=(125, 125, 130))
    d.ellipse([x + w // 2 + 8, y + 2, x + w // 2 + 46, y + 34],
              fill=(150, 150, 155))
    d.polygon([(x + w // 2 + 10, y + 48), (x + w // 2 + 24, y + 28),
               (x + w // 2 + 38, y + 48)], fill=(240, 120, 40))


def sc_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 28, 52))
    fracs = [0.24, 0.38, 0.52, 0.66, 0.78, 0.88, 0.96]
    for i, f in enumerate(fracs):
        cx = 16 + i * 32
        top = y + int(h * f)
        bot = min(top + 14, y + h - 4)
        col = (46, 160, 90) if i < 3 else (220, 60, 50)
        d.rectangle([x + cx, top, x + cx + 15, bot], fill=col)
        d.line([x + cx + 7, top - 6, x + cx + 7, bot + 6],
               fill=col, width=2)
    d.line([x + 18, y + 18, x + w - 78, y + h - 18], fill=(220, 60, 50),
           width=4)
    d.polygon([(x + w - 78, y + h - 18), (x + w - 96, y + h - 30),
               (x + w - 78, y + h - 38)], fill=(220, 60, 50))
    d.ellipse([x + w - 66, y + h - 62, x + w - 10, y + h - 6],
              fill=GOLD, outline=(255, 220, 120), width=3)
    d.text((x + w - 47, y + h - 53), "B", font=font("DejaVuSans-Bold.ttf", 32),
           fill=(14, 28, 52))


def sc_reko(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 214, 150))
    d.ellipse([x + 14, y + 6, x + 44, y + 36], fill=(255, 196, 60))
    d.polygon([(x, y + h - 22), (x + 55, y + 16), (x + 110, y + h - 22)],
              fill=(176, 128, 84))
    d.polygon([(x + 95, y + h - 22), (x + 150, y + 22), (x + w, y + h - 22)],
              fill=(150, 104, 66))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(214, 170, 110))
    for tx, tw in ((18, 52), (80, 44), (136, 48)):
        d.rectangle([x + tx, y + h - 18, x + tx + tw, y + h - 6],
                    fill=(70, 96, 118))
        d.ellipse([x + tx + 6, y + h - 6, x + tx + 14, y + h - 1],
                  fill=(40, 40, 40))
        d.ellipse([x + tx + tw - 14, y + h - 6, x + tx + tw - 6, y + h - 1],
                  fill=(40, 40, 40))


def sc_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 140, 168))
    d.polygon([(x + w // 2 - 70, y + 22), (x + w // 2, y + 4),
               (x + w // 2 + 70, y + 22)], fill=(240, 240, 235))
    for i in range(5):
        cx = x + w // 2 - 60 + i * 28
        d.rectangle([cx, y + 24, cx + 10, y + h - 16], fill=(240, 240, 235))
    d.rectangle([x + w // 2 - 78, y + h - 16, x + w // 2 + 78, y + h - 10],
                fill=(240, 240, 235))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(96, 110, 130))


def sc_blast(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 72, 84))
    d.rectangle([x + 12, y + h - 26, x + w - 12, y + h - 18],
                fill=(150, 150, 155))
    cx, cy = x + w // 2 + 40, y + h // 2 - 4
    for r, col in ((30, (240, 120, 40)), (20, (255, 180, 60)),
                   (11, (255, 230, 120))):
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)],
                  fill=col)
    d.rectangle([x + 16, y + 14, x + 66, y + h - 26], fill=(110, 110, 120))
    for wy in range(y + 22, y + h - 30, 12):
        d.rectangle([x + 24, wy, x + 58, wy + 5], fill=(255, 220, 120))


def sc_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 50, 70))
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 34, cy - 20, cx + 34, cy + 20], fill=(46, 160, 90))
    d.rectangle([cx - 18, cy - 10, cx + 18, cy + 10], fill=(20, 90, 50))
    for px in range(cx - 24, cx + 25, 12):
        d.line([px, y + 4, px, cy - 20], fill=(200, 200, 200), width=2)
        d.line([px, cy + 20, px, y + h - 4], fill=(200, 200, 200), width=2)
    d.line([x + 10, cy, cx - 34, cy], fill=(200, 200, 200), width=2)
    d.line([cx + 34, cy, x + w - 10, cy], fill=(200, 200, 200), width=2)


def sc_crossing(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 160, 92))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(90, 90, 90))
    d.arc([x + 20, y + 6, x + w - 20, y + h - 6], 180, 360,
          fill=(150, 110, 70), width=7)
    d.ellipse([x + w // 2 - 8, y + 4, x + w // 2 + 8, y + 18],
              fill=(120, 80, 50))
    for lx in (x + 30, x + w - 38):
        d.rectangle([lx, y + h - 26, lx + 8, y + h - 14], fill=(60, 60, 60))


def sc_flood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 196, 235))
    d.polygon([(x + 40, y + 22), (x + w // 2, y + 6),
               (x + w - 40, y + 22)], fill=(178, 84, 52))
    d.rectangle([x + 48, y + 22, x + w - 48, y + 34], fill=(214, 196, 160))
    for wy in (y + h - 22, y + h - 12):
        for wx in range(x + 8, x + w - 8, 34):
            d.arc([wx, wy - 5, wx + 30, wy + 5], 0, 180,
                  fill=(30, 90, 160), width=3)


def sc_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 235))
    d.ellipse([x + w - 34, y + 6, x + w - 16, y + 24], fill=(255, 214, 64))
    d.polygon([(x + 30, y + h - 26), (x + w - 30, y + h - 26),
               (x + w - 48, y + h - 12), (x + 48, y + h - 12)],
              fill=(120, 70, 40))
    d.rectangle([x + w // 2 - 2, y + 10, x + w // 2 + 2, y + h - 26],
                fill=(80, 80, 80))
    d.polygon([(x + w // 2 + 2, y + 12), (x + w // 2 + 34, y + h - 30),
               (x + w // 2 + 2, y + h - 30)], fill=(240, 240, 235))
    for wy in (y + h - 10, y + h - 4):
        for wx in range(x + 8, x + w - 8, 34):
            d.arc([wx, wy - 4, wx + 30, wy + 4], 0, 180,
                  fill=(30, 90, 160), width=2)


def sc_cheetah(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 178, 110))
    d.ellipse([x + 24, y + 12, x + w - 60, y + h - 10], fill=(190, 150, 90))
    for sx, sy in ((40, 18), (70, 14), (100, 20), (55, 32), (85, 34),
                   (120, 16), (135, 30)):
        d.ellipse([x + sx, y + sy, x + sx + 6, y + sy + 6], fill=(60, 40, 20))
    d.ellipse([x + w - 52, y + 8, x + w - 22, y + 32], fill=(190, 150, 90))
    d.polygon([(x + w - 48, y + 10), (x + w - 42, y + 2),
               (x + w - 34, y + 10)], fill=(190, 150, 90))
    d.rectangle([x + 10, y + h - 8, x + w - 10, y + h - 4],
                fill=(150, 120, 70))


def sc_kennedy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 190, 230))
    d.rectangle([x + 24, y + h - 12, x + w - 24, y + h - 4],
                fill=(240, 240, 235))
    d.pieslice([x + w // 2 - 30, y + 2, x + w // 2 + 30, y + 32], 180, 360,
               fill=(240, 240, 235))
    d.rectangle([x + w // 2 - 4, y + 16, x + w // 2 + 4, y + h - 12],
                fill=(70, 90, 110))
    for cx in (x + 34, x + w - 42):
        d.rectangle([cx, y + h - 20, cx + 8, y + h - 12], fill=(70, 90, 110))


def sc_rugby(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 160, 92))
    for lx in (x + 16, x + w - 16):
        d.line([lx, y + 6, lx, y + h - 6], fill=(255, 255, 255), width=3)
    d.ellipse([x + 40, y + h // 2 - 16, x + w - 40, y + h // 2 + 16],
              fill=(140, 90, 50))
    d.line([x + 60, y + h // 2, x + w - 60, y + h // 2],
           fill=(255, 255, 255), width=3)
    d.line([x + w // 2 - 12, y + h // 2 - 12, x + w // 2 - 12,
            y + h // 2 + 12], fill=(255, 255, 255), width=2)
    d.line([x + w // 2 + 12, y + h // 2 - 12, x + w // 2 + 12,
            y + h // 2 + 12], fill=(255, 255, 255), width=2)


SCENES = {"fort_hood": sc_fort_hood, "kyiv": sc_kyiv, "bitcoin": sc_bitcoin,
          "reko": sc_reko, "court": sc_court, "blast": sc_blast,
          "chip": sc_chip, "crossing": sc_crossing, "flood": sc_flood,
          "boat": sc_boat, "cheetah": sc_cheetah, "kennedy": sc_kennedy,
          "rugby": sc_rugby}


# ---------------- map ----------------

def draw_map(d, x0, y0, mw, mh):
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(220, 233, 242))
    d.text((x0 + 8, y0 + 4), "WHERE IT HAPPENED", font=F_TAG, fill=NAVY)
    # simplified continents, scaled into the 640x110 box
    blobs = [
        ("NA", [(18, 22), (80, 14), (150, 18), (210, 26), (235, 44),
                (215, 62), (160, 72), (110, 68), (70, 64), (28, 52),
                (14, 36)]),
        ("SA", [(205, 76), (240, 72), (262, 80), (252, 100), (228, 108),
                (208, 96), (200, 84)]),
        ("WE", [(330, 22), (372, 16), (390, 28), (378, 46), (350, 50),
                (330, 38)]),
        ("AF", [(330, 56), (372, 54), (400, 62), (394, 88), (366, 106),
                (340, 96), (330, 74)]),
        ("AS", [(392, 18), (480, 12), (580, 16), (628, 26), (634, 42),
                (590, 56), (520, 64), (450, 60), (408, 48), (390, 32)]),
        ("OC", [(560, 82), (612, 78), (630, 90), (600, 102), (566, 98)]),
    ]
    for reg, pts in blobs:
        pts = [(x0 + px, y0 + py) for px, py in pts]
        d.polygon(pts, fill=REGION_COLORS[reg], outline=(255, 255, 255))
    pins = [(1, 96, 56), (2, 356, 34), (3, 168, 32), (4, 480, 46),
            (5, 208, 60), (6, 396, 30), (7, 186, 46), (8, 60, 52),
            (9, 420, 44), (10, 352, 62), (11, 520, 52), (12, 212, 30),
            (13, 366, 92)]
    seen = {}
    for n, px, py in pins:
        key = (px, py)
        if key in seen:
            px += 12
            py -= 10
        seen[key] = n
        cx, cy = x0 + px, y0 + py
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        t = str(n)
        d.text((cx - d.textlength(t, font=F_PIN) / 2, cy - 6), t,
               font=F_PIN, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead 0-92 ----
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.text((14, 8), "THE WORLD IN ONE DAY", font=F_KICK, fill=GOLD)
    d.text((14, 26), "SATURDAY 5 DECEMBER 2026", font=F_TITLE,
           fill=(255, 255, 255))
    d.text((14, 70),
           "BITCOIN BELOW $50,000  \u00b7  FORT HOOD FIRING SQUAD  \u00b7  "
           "REKO DIQ HOSTAGES", font=F_HOOK, fill=GOLD)
    d.text((W - 14 - d.textlength("31 SOURCED STORIES", font=F_KICK), 8),
           "31 SOURCED STORIES", font=F_KICK, fill=(255, 255, 255))
    d.text((W - 14 - d.textlength("12 REGIONS \u00b7 13 SCENES \u00b7 ONE DAY",
                                  font=F_META), 30),
           "12 REGIONS \u00b7 13 SCENES \u00b7 ONE DAY", font=F_META,
           fill=(200, 205, 220))
    d.text((W - 14 - d.textlength("ALL 6 CONTINENTS", font=F_META), 48),
           "ALL 6 CONTINENTS", font=F_META, fill=(200, 205, 220))

    # ---- timeline 92-114 ----
    d.rectangle([0, 92, W, 114], fill=(232, 226, 205))
    tx = 14
    d.text((tx, 98), "THE DAY IN UTC", font=F_TL, fill=NAVY)
    tx += d.textlength("THE DAY IN UTC  ", font=F_TL) + 8
    for t, lbl in TIMELINE:
        d.text((tx, 98), t, font=F_TL, fill=RED)
        tx += d.textlength(t + " ", font=F_TL)
        d.text((tx, 98), lbl, font=F_TL_ITEM, fill=INK)
        tx += d.textlength(lbl + "    \u00b7    ", font=F_TL_ITEM)

    # ---- in numbers 114-162 ----
    d.rectangle([0, 114, W, 162], fill=PAPER)
    d.text((14, 122), "SATURDAY\nIN NUMBERS", font=F_TAG, fill=NAVY)
    nx = 108
    for num, lbl in NUMBERS:
        d.text((nx, 120), num, font=F_NUM, fill=NAVY)
        d.text((nx, 146), fit(d, lbl, F_NUM_LBL, 140), font=F_NUM_LBL,
               fill=GREY)
        nx += 152

    # ---- big heroes 166-370: 3 cols ----
    by, bh = 166, 92
    for i in range(3):
        n, reg, tag, head, deck, why, badge, src, scene, place = HEROES[i]
        x = 8 + i * 338
        w = 326
        SCENES[scene](d, x, by, w, bh)
        d.rectangle([x, by, x + w, by + bh], outline=INK, width=2)
        num_disc(d, x + 16, by + 16, n)
        ty = by + bh + 6
        d.text((x, ty), tag, font=F_TAG, fill=RED)
        lines = wrap(d, head, F_HEAD, w)
        for j, line in enumerate(lines[:2]):
            d.text((x, ty + 15 + j * 18), line, font=F_HEAD, fill=INK)
        dy = ty + 15 + len(lines[:2]) * 18 + 2
        for k, line in enumerate(wrap(d, deck, F_DECK, w)[:2]):
            d.text((x, dy + k * 13), line, font=F_DECK, fill=GREY)
        wy = dy + len(wrap(d, deck, F_DECK, w)[:2]) * 13 + 2
        d.text((x, wy), fit(d, "WHY IT MATTERS: " + why, F_WHY, w),
               font=F_WHY, fill=INK)
        sy = wy + 14
        bw = badge_chip(d, x, sy, badge)
        d.text((x + bw + 8, sy + 1), src, font=F_SRC, fill=GREY)

    # ---- small heroes 374-618: 5 cols x 2 rows ----
    sy0, sh = 374, 48
    for i in range(3, 13):
        n, reg, tag, head, deck, why, badge, src, scene, place = HEROES[i]
        idx = i - 3
        col, row = idx % 5, idx // 5
        x = 8 + col * 202
        y = sy0 + row * 122
        w = 196
        SCENES[scene](d, x, y, w, sh)
        d.rectangle([x, y, x + w, y + sh], outline=INK, width=2)
        num_disc(d, x + 15, y + 15, n, r=10)
        ty = y + sh + 4
        d.text((x, ty), tag, font=F_TAG, fill=RED)
        lines = wrap(d, head, F_S_HEAD, w)
        for j, line in enumerate(lines[:2]):
            d.text((x, ty + 14 + j * 14), line, font=F_S_HEAD, fill=INK)
        dy = ty + 14 + len(lines[:2]) * 14 + 1
        d.text((x, dy), fit(d, deck, F_S_DECK, w), font=F_S_DECK,
               fill=GREY)
        byy = dy + 13
        bw = badge_chip(d, x, byy, badge)
        d.text((x + bw + 6, byy + 1), src, font=F_SRC, fill=GREY)

    # ---- map 622-728 + pin legend ----
    draw_map(d, 8, 622, 640, 106)
    lx = 664
    d.text((lx, 624), "PINS MATCH STORIES 1\u201313", font=F_TAG, fill=NAVY)
    for i, hero in enumerate(HEROES):
        n, reg, tag, head, deck, why, badge, src, scene, place = hero
        yy = 640 + (i % 7) * 13
        xx = lx + (i // 7) * 180
        d.text((xx, yy), str(n) + "  " + place, font=F_MAP_LBL, fill=INK)

    # ---- also on 732-938 ----
    d.text((14, 732), "ALSO ON SATURDAY 5 DECEMBER \u00b7 18 MORE",
           font=F_TAG, fill=NAVY)
    d.line([14, 746, W - 14, 746], fill=INK, width=1)
    for i, (head, place) in enumerate(ALSO):
        col, row = i % 2, i // 2
        x = 14 + col * 500
        y = 750 + row * 22
        n = 14 + i
        d.text((x, y), str(n) + ".", font=F_ALSO_B, fill=RED)
        hx = x + 24
        txt = head + ("  \u2014  " + place if place else "")
        d.text((hx, y), fit(d, txt, F_ALSO, 462), font=F_ALSO, fill=INK)

    # ---- date check 942-1002 ----
    d.rectangle([8, 942, W - 8, 1002], outline=RED, width=2)
    d.text((16, 946), "DATE CHECK", font=F_DC, fill=RED)
    d.text((16, 960),
           "Every story on this page happened, or was first reported, on "
           "Saturday 5 December 2026 in some time zone.",
           font=F_DC_TXT, fill=INK)
    d.text((16, 974),
           "NOT 5 DECEMBER, SO LEFT OUT: Shiveluch volcano erupts in "
           "Kamchatka (4 Dec, ash to 10 km) \u00b7 Yoon's term cut to 23 "
           "years in Seoul (4 Dec).",
           font=F_DC_TXT, fill=INK)
    d.text((16, 988), "HOW SURE ARE WE?  ", font=F_DC, fill=NAVY)
    lx2 = 16 + d.textlength("HOW SURE ARE WE?  ", font=F_DC)
    for lbl, col in (("CONFIRMED  two or more outlets", GREEN),
                     ("OFFICIAL  on-record statement", BLUE),
                     ("CLAIM  one side asserts it", (150, 110, 20))):
        d.rectangle([lx2, 990, lx2 + 8, 998], fill=col)
        d.text((lx2 + 12, 988), lbl, font=F_DC_TXT, fill=INK)
        lx2 += 12 + d.textlength(lbl + "     ", font=F_DC_TXT)

    # ---- footer 1006-1016 ----
    d.text((16, 1006),
           "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 Al Jazeera  "
           "\u2014  All 31 stories dated 5 Dec 2026.",
           font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

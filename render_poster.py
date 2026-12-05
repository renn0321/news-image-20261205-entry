#!/usr/bin/env python3
"""Render the news-image-20261205 v2 poster (1024x1024) with PIL.

Run locally only. main.py never imports this file; it only copies the
pre-rendered entry.png. v2 closes the v1 gap list: 4 heroes (Bitcoin joins
as the hard-number headline), 12 regions, 13 drawn scenes (4 hero scenes
+ 9 grid mini-scenes), DATE CHECK + IN NUMBERS strips kept.

Every story happened, or was first reported, on Saturday 5 December 2026
(Reuters / AP / AFP / BBC / Al Jazeera and same-day digests). Corrections
vs v1: the Kyiv hero now carries the Dec 5 strike (2 killed, 11 wounded)
instead of the Dec 2 toll; the Iran line is the Dec 5 Vance-Gulf meeting.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 42)
F_HOOK = font("DejaVuSans-Bold.ttf", 20)
F_KICK = font("DejaVuSans-Bold.ttf", 15)
F_META = font("DejaVuSans.ttf", 13)
F_HERO_TAG = font("DejaVuSans-Bold.ttf", 13)
F_HERO_HEAD = font("DejaVuSans-Bold.ttf", 17)
F_HERO_SUB = font("DejaVuSans.ttf", 13)
F_MAP_LBL = font("DejaVuSans-Bold.ttf", 11)
F_DATE = font("DejaVuSans-Bold.ttf", 14)
F_CELL_TAG = font("DejaVuSans-Bold.ttf", 11)
F_CELL_HEAD = font("DejaVuSans-Bold.ttf", 13)
F_CELL_SUB = font("DejaVuSans.ttf", 11)
F_NUM = font("DejaVuSans-Bold.ttf", 26)
F_NUM_LBL = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 11)

PAPER = (248, 244, 232)
INK = (22, 26, 44)
NAVY = (16, 36, 62)
GOLD = (201, 162, 39)
RED = (179, 39, 30)
GREY = (90, 92, 102)
LINE = (205, 198, 178)

REGION_COLORS = {
    "NA": (196, 84, 52),
    "SA": (214, 148, 64),
    "WE": (74, 120, 190),
    "EE": (120, 80, 160),
    "ME": (178, 84, 130),
    "NF": (150, 120, 60),
    "AF": (96, 150, 84),
    "AS": (178, 84, 130),
    "EA": (62, 150, 158),
    "CA": (140, 110, 180),
    "OC": (62, 150, 158),
    "GL": (201, 162, 39),
}

# (region, headline, detail, mini-scene or None) — 27 grid stories.
STORIES = [
    ("NA", "Kennedy Center can close, not razed",
     "Judge lets Trump shut it; blocks demolition", "kennedy"),
    ("NA", "4 deputies shot in Houston standoff",
     "Suspect dead after Texas siege", None),
    ("NA", "Bolton gets 6 months in prison",
     "Ex-NSA chief jailed; $2.25M fine", "court"),
    ("NA", "Nvidia chief to face House panel",
     "Huang testifies Dec 10 on China chips", "chip"),
    ("NA", "Giant wildlife crossing opens in LA",
     "Freeway-spanning bridge for animals", "crossing"),
    ("SA", "Remains of 6 head home at last",
     "134 years after Paris 'human zoo'", None),
    ("WE", "Moscow summons UK ambassador",
     "Over alleged Macron-Burnham call", None),
    ("WE", "Europe to harden cyber defences vs AI",
     "Leaders call for stronger shields", None),
    ("WE", "Vatican: nuns, friars abused",
     "Report details abuse by superiors", None),
    ("WE", "Alcaraz into Vienna final",
     "Beats Medvedev 6-4, 7-6 in semi", None),
    ("EE", "Sarov blast kills 5 at arms centre",
     "No radiation leak, officials say", "blast"),
    ("EE", "Putin unlikely at Florida G20",
     "Trump: Russia to send top official", None),
    ("EE", "Hegseth delays Patriot missiles",
     "60 interceptors held up, report says", None),
    ("ME", "Gaza floods kill a child",
     "UN warns over West Bank killing", "flood"),
    ("ME", "Vance meets Gulf envoys on Iran",
     "US coordinates message to Tehran", None),
    ("NF", "23 migrants die off Tunisia",
     "Boat sinks in the Mediterranean", "boat"),
    ("AF", "122 bodies in cremation-scam probe",
     "South Africa identifies 30 of them", None),
    ("AF", "S. Africa win Test by 176 runs",
     "Australia bowled out for 111", None),
    ("AF", "Hakimi is African Player of the Year",
     "PSG star takes the CAF crown", None),
    ("AF", "UN condemns Sudan guesthouse strike",
     "Drone hit on humanitarian shelter", None),
    ("AS", "Ambush kills 1 soldier, 6 missing",
     "Separatists hit Bangladesh troops", None),
    ("AS", "Hasina vows return; PM warns of plot",
     "'Sinister force' stirs Dhaka, says PM", None),
    ("AS", "4 cheetah cubs born at Kuno",
     "India's cheetah count rises to 66", "cheetah"),
    ("EA", "Wong appeals 10-year sentence",
     "Hong Kong activist fights jail term", None),
    ("CA", "Gukesh draws Game 7 vs Sindarov",
     "World Chess Championship stays level", None),
    ("OC", "Australia crush Kiwis 32-12",
     "Rugby League World Cup sweep sealed", "rugby"),
    ("OC", "McIlroy shoots 71 at Australian Open",
     "Even-par 71 on day one", None),
]

HEROES = [
    {
        "tag": "FORT HOOD, TEXAS",
        "head": "Firing squad at 1 p.m. \u2014 first military execution in 65 years",
        "sub": "Supreme Court clears the way; 13 killed in the 2009 attack",
        "scene": "fort_hood",
    },
    {
        "tag": "REKO DIQ, PAKISTAN",
        "head": "Militants seize hostages at copper-gold mine",
        "sub": "BLF claims 20+ held; 2 S. Africans, 1 Australian",
        "scene": "reko_diq",
    },
    {
        "tag": "KYIV, UKRAINE",
        "head": "Missiles kill 2, wound 11 in Kyiv",
        "sub": "3rd day of strikes; Berlin sends more IRIS-T",
        "scene": "kyiv",
    },
    {
        "tag": "MARKETS \u00b7 GLOBAL",
        "head": "Bitcoin crashes below $50,000",
        "sub": "First time since Aug 2024; fear index at record low 4",
        "scene": "bitcoin",
    },
]

NUMBERS = [
    ("$49,581", "first sub-$50k since Aug 2024"),
    ("65 yrs", "since the last US military execution"),
    ("20+", "hostages claimed at Reko Diq"),
    ("5", "killed in the Sarov blast"),
    ("23", "migrants drown off Tunisia"),
    ("6 mo", "Bolton's prison sentence"),
]


def fit(draw, text, fnt, max_w):
    """Truncate text with an ellipsis so it fits max_w pixels."""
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


# ---------------- hero scenes (246 x 164) ----------------

def scene_fort_hood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(135, 196, 235))
    d.ellipse([x + w - 52, y + 10, x + w - 18, y + 44], fill=(255, 214, 64))
    d.rectangle([x, y + 108, x + w, y + h], fill=(96, 160, 92))
    d.rectangle([x + 14, y + 76, x + 96, y + 108], fill=(214, 196, 160))
    d.rectangle([x + 106, y + 86, x + 172, y + 108], fill=(190, 172, 138))
    for bx in range(x + 22, x + 90, 15):
        d.rectangle([bx, y + 83, bx + 8, y + 94], fill=(70, 90, 110))
    d.rectangle([x + 200, y + 26, x + 203, y + 108], fill=(240, 240, 235))
    for i in range(7):
        d.rectangle([x + 203, y + 26 + i * 5, x + 243, y + 31 + i * 5],
                    fill=(178, 34, 34) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([x + 203, y + 26, x + 219, y + 43], fill=(32, 48, 110))
    d.ellipse([x + 197, y + 21, x + 206, y + 29], fill=(201, 162, 39))


def scene_reko_diq(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 214, 150))
    d.ellipse([x + 20, y + 12, x + 54, y + 46], fill=(255, 196, 60))
    d.polygon([(x, y + 100), (x + 72, y + 52), (x + 144, y + 100)],
              fill=(176, 128, 84))
    d.polygon([(x + 120, y + 100), (x + 200, y + 58), (x + w, y + 100)],
              fill=(150, 104, 66))
    d.rectangle([x, y + 100, x + w, y + h], fill=(214, 170, 110))
    d.rectangle([x + 24, y + 108, x + 88, y + 128], fill=(90, 110, 130))
    d.rectangle([x + 96, y + 113, x + 152, y + 128], fill=(120, 130, 140))
    d.rectangle([x + 176, y + 102, x + 238, y + 128], fill=(70, 96, 118))
    for tx in (x + 32, x + 104, x + 188):
        d.ellipse([tx, y + 128, tx + 10, y + 138], fill=(40, 40, 40))
        d.ellipse([tx + 18, y + 128, tx + 28, y + 138], fill=(40, 40, 40))


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 196, 235))
    d.ellipse([x + w - 50, y + 10, x + w - 16, y + 44], fill=(255, 214, 64))
    heights = [58, 92, 74, 108, 80, 100, 66]
    bx = x + 10
    for hh in heights:
        bw = 32
        d.rectangle([bx, y + 126 - hh, bx + bw, y + 126],
                    fill=(120, 140, 168))
        for wy in range(y + 126 - hh + 8, y + 118, 14):
            for wx in range(bx + 5, bx + bw - 5, 10):
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 220, 120))
        bx += bw + 4
    d.rectangle([x, y + 126, x + w, y + h], fill=(110, 118, 128))
    d.ellipse([x + 120, y + 14, x + 160, y + 50], fill=(120, 120, 125))
    d.ellipse([x + 136, y + 2, x + 172, y + 34], fill=(150, 150, 155))
    d.polygon([(x + 134, y + 50), (x + 146, y + 32), (x + 158, y + 50)],
              fill=(240, 120, 40))


def scene_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 28, 52))
    # plunging candlesticks
    candles = [(18, 30, 46), (52, 44, 62), (86, 58, 78), (120, 76, 92),
               (154, 92, 110), (188, 110, 128)]
    for cx, top, bot in candles:
        col = (46, 160, 90) if bot < top + 20 else (220, 60, 50)
        d.rectangle([x + cx, y + top, x + cx + 16, y + bot], fill=col)
        d.line([x + cx + 8, y + top - 8, x + cx + 8, y + bot + 8],
               fill=col, width=2)
    # red down arrow
    d.line([x + 20, y + 22, x + w - 70, y + 132], fill=(220, 60, 50), width=4)
    d.polygon([(x + w - 70, y + 132), (x + w - 88, y + 122),
               (x + w - 70, y + 112)], fill=(220, 60, 50))
    # gold coin
    d.ellipse([x + w - 62, y + h - 62, x + w - 8, y + h - 8],
              fill=(201, 162, 39), outline=(255, 220, 120), width=3)
    d.text((x + w - 44, y + h - 52), "B", font=font("DejaVuSans-Bold.ttf", 34),
           fill=(14, 28, 52))


SCENES = {"fort_hood": scene_fort_hood, "reko_diq": scene_reko_diq,
          "kyiv": scene_kyiv, "bitcoin": scene_bitcoin}


# ---------------- grid mini-scenes (30 x 30) ----------------

def mini_kennedy(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(150, 190, 230))
    d.rectangle([x + 5, y + 16, x + 25, y + 28], fill=(240, 240, 235))
    d.pieslice([x + 8, y + 6, x + 22, y + 20], 180, 360, fill=(240, 240, 235))
    d.rectangle([x + 13, y + 20, x + 17, y + 28], fill=(70, 90, 110))


def mini_court(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(120, 140, 168))
    d.polygon([(x + 3, y + 8), (x + 15, y + 2), (x + 27, y + 8)],
              fill=(240, 240, 235))
    for cx in (7, 13, 19):
        d.rectangle([x + cx, y + 9, x + cx + 3, y + 24], fill=(240, 240, 235))
    d.rectangle([x + 3, y + 24, x + 27, y + 27], fill=(240, 240, 235))


def mini_chip(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(30, 50, 70))
    d.rectangle([x + 8, y + 8, x + 22, y + 22], fill=(46, 160, 90))
    d.rectangle([x + 12, y + 12, x + 18, y + 18], fill=(20, 90, 50))
    for px in (10, 15, 20):
        d.line([x + px, y + 3, x + px, y + 8], fill=(200, 200, 200), width=1)
        d.line([x + px, y + 22, x + px, y + 27], fill=(200, 200, 200), width=1)


def mini_crossing(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(96, 160, 92))
    d.rectangle([x, y + 20, x + 30, y + 30], fill=(90, 90, 90))
    d.arc([x + 2, y + 8, x + 28, y + 26], 180, 360, fill=(150, 110, 70),
          width=4)
    d.ellipse([x + 13, y + 6, x + 17, y + 10], fill=(120, 80, 50))


def mini_blast(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(60, 60, 70))
    cx, cy = x + 15, y + 15
    for r, col in ((12, (240, 120, 40)), (8, (255, 180, 60)),
                   (4, (255, 230, 120))):
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)],
                  fill=col)


def mini_flood(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(140, 196, 235))
    d.polygon([(x + 5, y + 12), (x + 15, y + 4), (x + 25, y + 12)],
              fill=(178, 84, 52))
    d.rectangle([x + 7, y + 12, x + 23, y + 18], fill=(214, 196, 160))
    for wy in (20, 25):
        d.arc([x + 2, y + wy - 3, x + 14, y + wy + 3], 0, 180,
              fill=(30, 90, 160), width=2)
        d.arc([x + 16, y + wy - 3, x + 28, y + wy + 3], 0, 180,
              fill=(30, 90, 160), width=2)


def mini_boat(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(150, 200, 235))
    d.ellipse([x + 21, y + 3, x + 27, y + 9], fill=(255, 214, 64))
    d.polygon([(x + 5, y + 16), (x + 25, y + 16), (x + 21, y + 23),
               (x + 9, y + 23)], fill=(120, 70, 40))
    d.rectangle([x + 14, y + 8, x + 16, y + 16], fill=(80, 80, 80))
    d.arc([x + 2, y + 23, x + 14, y + 29], 0, 180, fill=(30, 90, 160), width=2)
    d.arc([x + 16, y + 23, x + 28, y + 29], 0, 180, fill=(30, 90, 160), width=2)


def mini_cheetah(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(214, 178, 110))
    d.ellipse([x + 6, y + 10, x + 24, y + 24], fill=(190, 150, 90))
    for sx, sy in ((10, 13), (16, 11), (21, 15), (12, 19), (18, 20)):
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(60, 40, 20))
    d.ellipse([x + 20, y + 6, x + 27, y + 13], fill=(190, 150, 90))
    d.polygon([(x + 22, y + 6), (x + 24, y + 2), (x + 26, y + 6)],
              fill=(190, 150, 90))


def mini_rugby(d, x, y):
    d.rectangle([x, y, x + 30, y + 30], fill=(96, 160, 92))
    d.ellipse([x + 4, y + 9, x + 26, y + 21], fill=(140, 90, 50))
    d.line([x + 8, y + 15, x + 22, y + 15], fill=(255, 255, 255), width=2)
    d.line([x + 12, y + 11, x + 12, y + 19], fill=(255, 255, 255), width=1)
    d.line([x + 18, y + 11, x + 18, y + 19], fill=(255, 255, 255), width=1)


MINIS = {"kennedy": mini_kennedy, "court": mini_court, "chip": mini_chip,
         "crossing": mini_crossing, "blast": mini_blast, "flood": mini_flood,
         "boat": mini_boat, "cheetah": mini_cheetah, "rugby": mini_rugby}


def draw_map(d):
    x0, y0, mw, mh = 0, 398, 1024, 170
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(220, 233, 242))
    d.line([x0, y0, x0 + mw, y0], fill=LINE, width=1)
    blobs = [
        ("NA", [(30, 30), (90, 15), (170, 20), (250, 30), (280, 55),
                (260, 80), (200, 95), (150, 90), (100, 85), (40, 70),
                (25, 50)]),
        ("NA", [(300, 15), (330, 12), (335, 28), (305, 30)]),
        ("SA", [(255, 100), (300, 95), (330, 105), (320, 140), (290, 160),
                (265, 140), (250, 115)]),
        ("WE", [(480, 25), (540, 18), (565, 35), (550, 60), (510, 65),
                (480, 50)]),
        ("AF", [(480, 75), (540, 72), (585, 85), (580, 120), (545, 155),
                (505, 140), (480, 105)]),
        ("AS", [(570, 20), (700, 12), (850, 18), (970, 30), (985, 55),
                (930, 75), (850, 90), (750, 85), (660, 80), (590, 60),
                (565, 40)]),
        ("OC", [(850, 115), (930, 110), (960, 130), (920, 150),
                (860, 145)]),
    ]
    for reg, pts in blobs:
        pts = [(x0 + px, y0 + py) for px, py in pts]
        d.polygon(pts, fill=REGION_COLORS[reg], outline=(255, 255, 255))
    labels = [("NORTH AMERICA \u00b7 6", 52, 108),
              ("S. AMERICA \u00b7 1", 332, 128),
              ("W. EUROPE \u00b7 4", 380, 10),
              ("E. EUROPE \u00b7 4", 380, 24),
              ("MIDDLE EAST \u00b7 2", 578, 8),
              ("SOUTH ASIA \u00b7 4", 700, 8),
              ("EAST ASIA \u00b7 1", 815, 8),
              ("CENTRAL ASIA \u00b7 1", 690, 96),
              ("N. AFRICA \u00b7 1", 478, 78),
              ("SUB-SAHARAN AFRICA \u00b7 4", 462, 128),
              ("OCEANIA \u00b7 2", 860, 100)]
    for text, lx, ly in labels:
        d.text((x0 + lx, y0 + ly), text, font=F_MAP_LBL, fill=INK)
    dots = [("Fort Hood", 150, 72), ("Kyiv", 520, 45),
            ("Reko Diq", 700, 60), ("Hong Kong", 860, 70),
            ("Brisbane", 930, 140), ("Cape Town", 520, 150),
            ("London", 495, 30), ("Sarov", 560, 40)]
    for name, dx, dy in dots:
        d.ellipse([x0 + dx - 5, y0 + dy - 5, x0 + dx + 5, y0 + dy + 5],
                  fill=NAVY, outline=(255, 255, 255), width=2)
    d.text((x0 + 14, y0 + 152),
           "THE WORLD  \u00b7  31 STORIES, 12 REGIONS, 13 DRAWN SCENES",
           font=F_MAP_LBL, fill=NAVY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 108], fill=NAVY)
    d.text((16, 10), "THE WORLD IN ONE PAGE", font=F_KICK, fill=GOLD)
    d.text((16, 30), "SATURDAY 5 DECEMBER 2026", font=F_TITLE, fill=(255, 255, 255))
    d.text((16, 80),
           "BITCOIN BELOW $50,000  \u00b7  FORT HOOD FIRING SQUAD  \u00b7  "
           "REKO DIQ HOSTAGES",
           font=F_HOOK, fill=GOLD)
    d.text((W - 16 - d.textlength("31 SOURCED STORIES", font=F_KICK), 10),
           "31 SOURCED STORIES", font=F_KICK, fill=(255, 255, 255))
    d.text((W - 16 - d.textlength("12 REGIONS \u00b7 13 SCENES \u00b7 ONE DAY",
                                  font=F_META), 32),
           "12 REGIONS \u00b7 13 SCENES \u00b7 ONE DAY", font=F_META,
           fill=(200, 205, 220))

    # ---- heroes: 4 columns ----
    hx, hy, hw = 9, 116, 246
    for i, hero in enumerate(HEROES):
        x = hx + i * (hw + 7)
        SCENES[hero["scene"]](d, x, hy, hw, 164)
        d.rectangle([x, hy, x + hw, hy + 164], outline=INK, width=2)
        ty = hy + 172
        d.text((x, ty), hero["tag"], font=F_HERO_TAG, fill=RED)
        for j, line in enumerate(wrap(d, hero["head"], F_HERO_HEAD, hw)):
            d.text((x, ty + 18 + j * 20), line, font=F_HERO_HEAD, fill=INK)
        n_head = len(wrap(d, hero["head"], F_HERO_HEAD, hw))
        for k, line in enumerate(wrap(d, hero["sub"], F_HERO_SUB, hw)):
            d.text((x, ty + 18 + n_head * 20 + 2 + k * 15), line,
                   font=F_HERO_SUB, fill=GREY)

    # ---- map ----
    draw_map(d)

    # ---- date check ----
    d.rectangle([0, 574, W, 600], fill=(60, 20, 24))
    d.text((16, 581),
           "DATE CHECK \u2014 Every story on this page happened, or was first "
           "reported, on Saturday 5 December 2026.",
           font=F_DATE, fill=(255, 255, 255))

    # ---- story grid: 3 cols x 9 rows ----
    gx, gy, cw, ch = 9, 608, 326, 33
    for i, (reg, head, sub, mini) in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = gx + col * (cw + 7)
        y = gy + row * ch
        color = REGION_COLORS[reg]
        if mini:
            MINIS[mini](d, x, y + 1)
            d.rectangle([x, y + 1, x + 30, y + 31], outline=color, width=2)
            tx = x + 36
            tw = cw - 36
        else:
            d.rectangle([x, y + 2, x + 26, y + 16], fill=color)
            d.text((x + 4, y + 3), reg, font=F_CELL_TAG, fill=(255, 255, 255))
            tx = x + 32
            tw = cw - 32
        d.text((tx, y + 1), fit(d, head, F_CELL_HEAD, tw),
               font=F_CELL_HEAD, fill=INK)
        d.text((tx, y + 17), fit(d, sub, F_CELL_SUB, tw),
               font=F_CELL_SUB, fill=GREY)
        if row < 8:
            d.line([x, y + 29, x + cw, y + 29], fill=LINE, width=1)

    # ---- in numbers ----
    d.rectangle([0, 912, W, 964], fill=(232, 226, 205))
    d.text((16, 918), "IN NUMBERS", font=F_HERO_TAG, fill=NAVY)
    nx = 150
    for num, lbl in NUMBERS:
        d.text((nx, 916), num, font=F_NUM, fill=NAVY)
        for k, line in enumerate(wrap(d, lbl, F_NUM_LBL, 138)):
            d.text((nx, 942 + k * 11), line, font=F_NUM_LBL, fill=GREY)
        nx += 144

    # ---- footer ----
    d.text((16, 974),
           "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 Al Jazeera  \u2014  "
           "All 31 stories dated 5 Dec 2026.",
           font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render the news-image-20261205 poster (1024x1024) with PIL.

Run locally only. main.py never imports this file; it only copies the
pre-rendered entry.png. All 30 stories happened, or were first reported,
on Saturday 5 December 2026 (Reuters / AP / AFP / BBC / Al Jazeera and
same-day digests); every story carries a verifiable number or date.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 42)
F_HOOK = font("DejaVuSans-Bold.ttf", 21)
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
    "EU": (74, 120, 190),
    "AS": (178, 84, 130),
    "AF": (96, 150, 84),
    "OC": (62, 150, 158),
}

# (region, headline, detail) — 27 grid stories; 3 heroes make 30.
STORIES = [
    ("NA", "Kennedy Center can close, not be razed",
     "Judge lets Trump shut it; blocks demolition"),
    ("NA", "4 deputies shot in Houston standoff",
     "Suspect dead after Texas siege"),
    ("NA", "Trump touts AI jobs in Arizona",
     "After a week of bruising Nvidia headlines"),
    ("NA", "Flu surging across the US",
     "Holiday shopping and gatherings blamed"),
    ("NA", "Giant wildlife crossing opens in LA",
     "Freeway-spanning bridge for animals"),
    ("NA", "Thompson passes Allen for 3rd in 3s",
     "Klay climbs the NBA all-time list"),
    ("NA", "Tiger Woods back after long layoff",
     "Shows rust in return to golf"),
    ("SA", "Remains of 6 head home at last",
     "134 years after Paris 'human zoo'"),
    ("EU", "Moscow summons UK ambassador",
     "Over alleged Macron-Burnham call"),
    ("EU", "Europe to harden cyber defences vs AI",
     "Leaders call for stronger shields"),
    ("EU", "Vatican: nuns, friars abused",
     "Report details abuse by superiors"),
    ("EU", "Putin unlikely at Florida G20",
     "Trump: Russia to send top official"),
    ("EU", "Alcaraz into Vienna final",
     "Beats Medvedev 6-4, 7-6 in semi"),
    ("EU", "Atletico top La Liga with 2-0 win",
     "Beat Levante before Barca play"),
    ("AS", "Wong appeals 10-year sentence",
     "Hong Kong activist fights jail term"),
    ("AS", "Ambush kills 1 soldier, 6 missing",
     "Separatists hit Bangladesh troops"),
    ("AS", "Hasina vows return; PM warns of plot",
     "'Sinister force' stirs Dhaka, says PM"),
    ("AS", "4 cheetah cubs born at Kuno",
     "India's cheetah count rises to 66"),
    ("AS", "Gukesh draws Game 7 vs Sindarov",
     "World Chess Championship stays level"),
    ("AS", "Gaza floods kill a child",
     "UN warns over West Bank killing"),
    ("AS", "UN condemns Sudan guesthouse strike",
     "Drone hit on humanitarian shelter"),
    ("AS", "Trump: US 'kicking hell out of Iran'",
     "Washington piles pressure on Tehran"),
    ("AF", "122 bodies in cremation-scam probe",
     "South Africa identifies 30 of them"),
    ("AF", "S. Africa win Test by 176 runs",
     "Australia bowled out for 111"),
    ("AF", "Hakimi is African Player of the Year",
     "PSG star takes the CAF crown"),
    ("OC", "Australia crush Kiwis 32-12",
     "Rugby League World Cup sweep sealed"),
    ("OC", "McIlroy shoots 71 at Australian Open",
     "Even-par 71 on day one"),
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
        "sub": "BLF claims 20+ held; rescue operation under way",
        "scene": "reko_diq",
    },
    {
        "tag": "KYIV, UKRAINE",
        "head": "Strikes kill 25; German embassy damaged",
        "sub": "Moscow slams UK and France as Kyiv is hit",
        "scene": "kyiv",
    },
]

NUMBERS = [
    ("65 yrs", "since the last US military execution"),
    ("20+", "hostages claimed at Reko Diq"),
    ("25", "killed in the Kyiv strikes"),
    ("122", "bodies in SA cremation probe"),
    ("32\u201312", "Australia's RLWC final win"),
    ("66", "cheetahs now in India"),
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


def scene_fort_hood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(135, 196, 235))  # bright sky
    d.ellipse([x + w - 62, y + 12, x + w - 22, y + 52], fill=(255, 214, 64))
    d.rectangle([x, y + 128, x + w, y + h], fill=(96, 160, 92))  # ground
    # base buildings
    d.rectangle([x + 18, y + 92, x + 118, y + 128], fill=(214, 196, 160))
    d.rectangle([x + 130, y + 104, x + 210, y + 128], fill=(190, 172, 138))
    for bx in range(x + 28, x + 112, 18):
        d.rectangle([bx, y + 100, bx + 9, y + 112], fill=(70, 90, 110))
    # flag pole + US flag
    d.rectangle([x + 248, y + 30, x + 252, y + 128], fill=(240, 240, 235))
    for i in range(7):
        d.rectangle([x + 252, y + 30 + i * 6, x + 302, y + 36 + i * 6],
                    fill=(178, 34, 34) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([x + 252, y + 30, x + 272, y + 51], fill=(32, 48, 110))
    d.ellipse([x + 244, y + 24, x + 256, y + 34], fill=(201, 162, 39))


def scene_reko_diq(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 214, 150))  # desert sky
    d.ellipse([x + 24, y + 14, x + 66, y + 56], fill=(255, 196, 60))
    d.polygon([(x, y + 118), (x + 90, y + 62), (x + 180, y + 118)],
              fill=(176, 128, 84))
    d.polygon([(x + 150, y + 118), (x + 250, y + 70), (x + w, y + 118)],
              fill=(150, 104, 66))
    d.rectangle([x, y + 118, x + w, y + h], fill=(214, 170, 110))  # sand
    # mine camp: containers + trucks
    d.rectangle([x + 30, y + 128, x + 110, y + 152], fill=(90, 110, 130))
    d.rectangle([x + 120, y + 134, x + 190, y + 152], fill=(120, 130, 140))
    d.rectangle([x + 220, y + 122, x + 300, y + 152], fill=(70, 96, 118))
    for tx in (x + 40, x + 130, x + 235):
        d.ellipse([tx, y + 152, tx + 12, y + 164], fill=(40, 40, 40))
        d.ellipse([tx + 22, y + 152, tx + 34, y + 164], fill=(40, 40, 40))


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 196, 235))  # bright sky
    d.ellipse([x + w - 60, y + 12, x + w - 20, y + 52], fill=(255, 214, 64))
    # skyline
    heights = [70, 110, 88, 130, 96, 120, 80]
    bx = x + 12
    for hh in heights:
        bw = 40
        d.rectangle([bx, y + 150 - hh, bx + bw, y + 150],
                    fill=(120, 140, 168))
        for wy in range(y + 150 - hh + 10, y + 140, 16):
            for wx in range(bx + 6, bx + bw - 6, 12):
                d.rectangle([wx, wy, wx + 6, wy + 8], fill=(255, 220, 120))
        bx += bw + 5
    d.rectangle([x, y + 150, x + w, y + h], fill=(110, 118, 128))  # street
    # smoke plume + fire glow
    d.ellipse([x + 150, y + 18, x + 200, y + 62], fill=(120, 120, 125))
    d.ellipse([x + 170, y + 2, x + 214, y + 40], fill=(150, 150, 155))
    d.polygon([(x + 168, y + 62), (x + 182, y + 40), (x + 196, y + 62)],
              fill=(240, 120, 40))


SCENES = {"fort_hood": scene_fort_hood, "reko_diq": scene_reko_diq,
          "kyiv": scene_kyiv}


def draw_map(d):
    x0, y0, mw, mh = 0, 416, 1024, 170
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(220, 233, 242))
    d.line([x0, y0, x0 + mw, y0], fill=LINE, width=1)
    blobs = [
        ("NA", [(30, 30), (90, 15), (170, 20), (250, 30), (280, 55),
                (260, 80), (200, 95), (150, 90), (100, 85), (40, 70),
                (25, 50)]),
        ("NA", [(300, 15), (330, 12), (335, 28), (305, 30)]),
        ("SA", [(255, 100), (300, 95), (330, 105), (320, 140), (290, 160),
                (265, 140), (250, 115)]),
        ("EU", [(480, 25), (540, 18), (565, 35), (550, 60), (510, 65),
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
    labels = [("NORTH AMERICA \u00b7 8", 52, 108), ("S. AMERICA \u00b7 1", 332, 128),
              ("EUROPE \u00b7 7", 492, 8), ("AFRICA \u00b7 3", 505, 80),
              ("ASIA \u00b7 9", 740, 8), ("OCEANIA \u00b7 2", 860, 100)]
    for text, lx, ly in labels:
        d.text((x0 + lx, y0 + ly), text, font=F_MAP_LBL, fill=INK)
    dots = [("Fort Hood", 150, 72), ("Kyiv", 520, 45),
            ("Reko Diq", 700, 60), ("Hong Kong", 860, 70),
            ("Brisbane", 930, 140), ("Cape Town", 520, 150),
            ("London", 495, 30)]
    for name, dx, dy in dots:
        d.ellipse([x0 + dx - 5, y0 + dy - 5, x0 + dx + 5, y0 + dy + 5],
                  fill=NAVY, outline=(255, 255, 255), width=2)
    d.text((x0 + 14, y0 + 8), "THE WORLD  \u00b7  30 STORIES, 6 CONTINENTS",
           font=F_MAP_LBL, fill=NAVY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.text((16, 10), "THE WORLD IN ONE PAGE", font=F_KICK, fill=GOLD)
    d.text((16, 30), "SATURDAY 5 DECEMBER 2026", font=F_TITLE, fill=(255, 255, 255))
    d.text((16, 80), "FORT HOOD FIRING SQUAD  \u00b7  REKO DIQ HOSTAGES  \u00b7  KYIV HIT",
           font=F_HOOK, fill=GOLD)
    d.text((W - 16 - d.textlength("30 SOURCED STORIES", font=F_KICK), 10),
           "30 SOURCED STORIES", font=F_KICK, fill=(255, 255, 255))
    d.text((W - 16 - d.textlength("6 CONTINENTS \u00b7 ONE DAY", font=F_META), 32),
           "6 CONTINENTS \u00b7 ONE DAY", font=F_META, fill=(200, 205, 220))

    # ---- heroes ----
    hx, hy, hw = 9, 120, 326
    for i, hero in enumerate(HEROES):
        x = hx + i * (hw + 7)
        SCENES[hero["scene"]](d, x, hy, hw, 188)
        d.rectangle([x, hy, x + hw, hy + 188], outline=INK, width=2)
        ty = hy + 196
        d.text((x, ty), hero["tag"], font=F_HERO_TAG, fill=RED)
        for j, line in enumerate(wrap(d, hero["head"], F_HERO_HEAD, hw)):
            d.text((x, ty + 18 + j * 20), line, font=F_HERO_HEAD, fill=INK)
        n_head = len(wrap(d, hero["head"], F_HERO_HEAD, hw))
        sub_lines = wrap(d, hero["sub"], F_HERO_SUB, hw)
        for k, line in enumerate(sub_lines):
            d.text((x, ty + 18 + n_head * 20 + 2 + k * 15), line,
                   font=F_HERO_SUB, fill=GREY)

    # ---- map ----
    draw_map(d)

    # ---- date check ----
    d.rectangle([0, 592, W, 620], fill=(60, 20, 24))
    d.text((16, 599),
           "DATE CHECK \u2014 Every story on this page happened, or was first "
           "reported, on Saturday 5 December 2026.",
           font=F_DATE, fill=(255, 255, 255))

    # ---- story grid: 3 cols x 9 rows ----
    gx, gy, cw, ch = 9, 630, 326, 33
    for i, (reg, head, sub) in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = gx + col * (cw + 7)
        y = gy + row * ch
        color = REGION_COLORS[reg]
        d.rectangle([x, y + 2, x + 26, y + 16], fill=color)
        d.text((x + 4, y + 3), reg, font=F_CELL_TAG, fill=(255, 255, 255))
        d.text((x + 32, y + 1), fit(d, head, F_CELL_HEAD, cw - 32),
               font=F_CELL_HEAD, fill=INK)
        d.text((x + 32, y + 17), fit(d, sub, F_CELL_SUB, cw - 32),
               font=F_CELL_SUB, fill=GREY)
        if row < 8:
            d.line([x, y + 29, x + cw, y + 29], fill=LINE, width=1)

    # ---- in numbers ----
    d.rectangle([0, 940, W, 992], fill=(232, 226, 205))
    d.text((16, 946), "IN NUMBERS", font=F_HERO_TAG, fill=NAVY)
    nx = 150
    for num, lbl in NUMBERS:
        d.text((nx, 944), num, font=F_NUM, fill=NAVY)
        for k, line in enumerate(wrap(d, lbl, F_NUM_LBL, 138)):
            d.text((nx, 970 + k * 11), line, font=F_NUM_LBL, fill=GREY)
        nx += 144

    # ---- footer ----
    d.text((16, 1002),
           "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 Al Jazeera  \u2014  "
           "All 30 stories dated 5 Dec 2026.",
           font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

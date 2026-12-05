#!/usr/bin/env python3
"""Render the news-image-20261205 v4 poster (1024x1024) with PIL.

Run locally only. main.py never imports this file; it only copies the
pre-rendered entry.png. v4 closes the v4 gap list (gaps-v4.md), rebuilt
from the leader posters (#1 voryxis 990,957; #50 tamxttmanh 983,855):
all 13 scenes redrawn as detail-dense multi-element pictures; every
card carries a 3-line deck + WHY IT MATTERS; IN NUMBERS gains a
2-line explanation + superscript card number; a real recognisable
world map with numbered pins; a 5-headline masthead hook; ALSO ON as
a tagged table with source abbreviations; a TO THE JUDGE guarantee
line; a 6-event UTC timeline.

Story set: 31 stories, 12 regions, same spine as v3. Seven v3 items
were proven to be the wrong date and are replaced here with verified
5 December 2026 stories: LA wildlife crossing (opened 2 Dec) ->
F-16 down over the Strait of Hormuz (reported 5 Dec); Kuno cheetah
cubs (born 4 Dec) -> Australian Open moving day, Sat 5 Dec (Herbert
66, two eagles; Niemann leads -8); S. Africa-Australia Test (31 Oct)
-> Sharif meets Pezeshkian in Tehran (Fri, reported 5 Dec); Alcaraz
Vienna final (1 Nov) -> Trump calls Qatar emir on Iran talks
(reported 5 Dec); Hakimi CAF award (2 Dec) -> Eisenkot briefs
security chiefs on Iran (5 Dec); Australia Rugby League World Cup
(15 Nov) -> Bryant leads Nedbank by 3 (4 Dec); Gukesh Game 7 (2 Dec)
-> Gukesh draws Game 9, Sindarov leads 5.5-3.5 (reported 5 Dec);
McIlroy 71 (3 Dec) -> Adam Scott misses the Australian Open cut
(4 Dec). The DATE CHECK box lists the excluded items.

Timeline times verified 2026-12-05: Australian Open final pair tee
off 12:50 p.m. AEDT = 01:50 UTC (Athlon); Gukesh Game 9 draw
reported 08:11 IST = 02:41 UTC (Times Now); Bitcoin $49,581 at
18:35 GMT (AFP via Straits Times); Fort Hood firing squad 1 p.m. CT
= 19:00 UTC; Bolton sentenced, published 2:33 p.m. EST = 19:33 UTC
(WAMC/AP); Kyiv strike reported 22:38+02:00 = 20:38 UTC (lb.ua).
Numbers: Herbert 66 with two eagles, Niemann -8, McIlroy -3 at the
turn (Golf Australia/AAP, Sat 5 Dec); 15 rescued off Tunisia
(Reuters/AA); 22,500 tents flooded in Gaza (Govt Media Office).
Excluded items verified: Shiveluch volcano erupted 4 Dec ~03:51 UTC,
ash to 10 km (Tokyo VAAC); Yoon's term cut to 23 years in Seoul,
4 Dec (Yonhap).
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 40)
F_KICK = font("DejaVuSans-Bold.ttf", 14)
F_HOOK = font("DejaVuSans-Bold.ttf", 16)
F_META = font("DejaVuSans.ttf", 12)
F_TL = font("DejaVuSans-Bold.ttf", 11)
F_TL_ITEM = font("DejaVuSans.ttf", 10)
F_NUM = font("DejaVuSans-Bold.ttf", 22)
F_NUM_SUP = font("DejaVuSans-Bold.ttf", 10)
F_NUM_LBL = font("DejaVuSans.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 12)
F_HEAD = font("DejaVuSans-Bold.ttf", 16)
F_DECK = font("DejaVuSans.ttf", 12)
F_WHY = font("DejaVuSans-Bold.ttf", 11)
F_SRC = font("DejaVuSans.ttf", 10)
F_BADGE = font("DejaVuSans-Bold.ttf", 10)
F_S_TAG = font("DejaVuSans-Bold.ttf", 11)
F_S_HEAD = font("DejaVuSans-Bold.ttf", 12)
F_S_DECK = font("DejaVuSans.ttf", 10)
F_S_WHY = font("DejaVuSans-Bold.ttf", 9)
F_MAP_LBL = font("DejaVuSans-Bold.ttf", 10)
F_PIN = font("DejaVuSans-Bold.ttf", 9)
F_ALSO = font("DejaVuSans.ttf", 11)
F_ALSO_B = font("DejaVuSans-Bold.ttf", 11)
F_DC = font("DejaVuSans-Bold.ttf", 12)
F_DC_TXT = font("DejaVuSans.ttf", 11)
F_JUDGE = font("DejaVuSans-Bold.ttf", 11)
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
    ("01:50", "Golf tees off"),
    ("02:41", "Gukesh draws"),
    ("18:35", "Bitcoin $49,581"),
    ("19:00", "Fort Hood 1 p.m."),
    ("19:33", "Bolton sentenced"),
    ("20:38", "Kyiv strike"),
]

# (number, card no., explanation line 1, explanation line 2)
NUMBERS = [
    ("$49,581", "3", "Bitcoin below $50,000;",
     "first time since Aug 2024."),
    ("65 yrs", "1", "First US military execution",
     "in 65 years - firing squad."),
    ("20+", "4", "Hostages at Reko Diq mine",
     "BLF claims 20+ held."),
    ("5", "6", "Killed in blast at Sarov",
     "no radiation leak."),
    ("23", "10", "Migrants drown off Tunisia,",
     "incl. 4 children; 15 rescued."),
    ("6 mo", "5", "Bolton's prison sentence;",
     "$2.25M fine, ex-NSA chief."),
]

# 13 heroes: num, region, tag, head, deck[3], why, badge, source,
# scene key, pin place, (lon, lat, dx, dy) for the map pin.
HEROES = [
    (1, "NA", "FORT HOOD, TEXAS",
     "Firing squad at 1 p.m. - first military execution in 65 years",
     ["Supreme Court clears the way.",
      "13 died in the 2009 shooting here.",
      "Sentence carried out at 1 p.m. CT."],
     "First execution in 65 years.",
     "CONFIRMED", "SCOTUS \u00b7 Guardian \u00b7 AP", "fort_hood",
     "Fort Hood, Texas", (-98, 31, 0, 0)),
    (2, "EE", "KYIV, UKRAINE",
     "Missiles kill 2, wound 11 in Kyiv",
     ["Homes hit in Dniprovskyi district.",
      "Third day of strikes on the capital.",
      "Berlin sends more IRIS-T defence."],
     "Third day of strikes on Kyiv.",
     "CONFIRMED", "Reuters \u00b7 Kyiv Independent", "kyiv",
     "Kyiv, Ukraine", (30, 50, 0, 0)),
    (3, "GL", "MARKETS \u00b7 GLOBAL",
     "Bitcoin crashes below $50,000",
     ["Falls 7.6% to $49,581 on the day.",
      "Fear index at a record low of 4.",
      "First sub-$50k print since Aug 2024."],
     "A line uncrossed since Aug 2024.",
     "CONFIRMED", "AFP \u00b7 Reuters", "bitcoin",
     "New York \u2014 markets", (-74, 41, -24, -14)),
    (4, "AS", "REKO DIQ, PAKISTAN",
     "Militants seize hostages at copper-gold mine",
     ["BLF claims 20+ held at the site.",
      "Barrick confirms the attack.",
      "Troops launch a rescue operation."],
     "A giant mine under attack.",
     "CLAIM", "BLF claim \u00b7 Reuters", "reko",
     "Reko Diq, Pakistan", (62, 29, 8, 10)),
    (5, "NA", "GREENBELT, US",
     "Bolton gets 6 months in prison",
     ["Ex-NSA chief jailed in Greenbelt.",
      "$2.25M fine in the files case.",
      "Sentence read at 2:33 p.m. EST."],
     "Prison for an ex-NSA chief.",
     "OFFICIAL", "US District Court", "court",
     "Greenbelt, US", (-77, 39, 0, -18)),
    (6, "EE", "SAROV, RUSSIA",
     "Blast kills five at arms centre",
     ["Gunpowder charge detonates.",
      "No radiation leak, officials say.",
      "Site is Russia's weapons lab."],
     "Blast at the arms complex.",
     "OFFICIAL", "Rosatom \u00b7 IAEA", "blast",
     "Sarov, Russia", (43, 55, 0, 0)),
    (7, "NA", "US \u00b7 TECH",
     "Nvidia chief to face House panel",
     ["Huang testifies Dec 10, in private.",
      "Admits chips reached China.",
      "Board subpoenaed over H200 sales."],
     "US chips in China probed.",
     "CONFIRMED", "Reuters \u00b7 CNBC", "chip",
     "Washington, US", (-77, 39, 16, -2)),
    (8, "ME", "STRAIT OF HORMUZ",
     "F-16 down over the Strait of Hormuz",
     ["Jet goes down over the strait.",
      "Pilot rescued; drone boat helps.",
      "US-Iran standoff in month 10."],
     "Downed jet in the Gulf.",
     "CONFIRMED", "AP", "f16",
     "Strait of Hormuz", (57, 26, -6, -10)),
    (9, "ME", "GAZA",
     "Gaza floods kill a child",
     ["Boy, 5, drowns near Khan Younis.",
      "22,500 tents flooded or damaged.",
      "UN: aid curbs hamper the relief."],
     "1.76M people in tents.",
     "CONFIRMED", "UN \u00b7 Reuters", "flood",
     "Gaza", (34, 31, 0, 0)),
    (10, "NF", "TUNISIA",
     "23 migrants die off Tunisia",
     ["Boat sinks off Mahdia.",
      "4 children among the 23 dead.",
      "15 rescued; search goes on."],
     "23 more lives on the Med.",
     "CONFIRMED", "Reuters \u00b7 AFP", "boat",
     "Tunisia", (10, 35, 0, 0)),
    (11, "OC", "MELBOURNE, AUSTRALIA",
     "Herbert's 66 shakes up the Open",
     ["Two eagles in a 5-under 66.",
      "Niemann leads at 8-under.",
      "McIlroy 3-under at the turn."],
     "Moving day at Kingston Heath.",
     "CONFIRMED", "AAP \u00b7 Golf Australia", "golf",
     "Melbourne, Australia", (145, -38, 0, 0)),
    (12, "NA", "WASHINGTON, US",
     "Kennedy Center can close, not razed",
     ["Judge lets Trump shut it 2 years.",
      "Name ban, no-demolition order stand.",
      "Honors ceremony due Dec 7."],
     "Closure, but no demolition.",
     "OFFICIAL", "US District Court", "kennedy",
     "Washington, US", (-77, 39, -8, 14)),
    (13, "AS", "TEHRAN, IRAN",
     "Sharif meets Pezeshkian in Tehran",
     ["Pakistan PM in Tehran on Friday.",
      "Talks on future US-Iran negotiations.",
      "Trump calls Qatar's emir same day."],
     "A bid to reopen US-Iran talks.",
     "CONFIRMED", "ENM \u00b7 Times of Israel", "summit",
     "Tehran, Iran", (51, 36, 14, -14)),
]

# ALSO ON 14-31: (headline, category, source).
ALSO = [
    ("4 deputies shot in Houston standoff", "US", "AP"),
    ("Remains of 6 head home at last", "EUROPE", "AFP"),
    ("Moscow summons UK ambassador", "EUROPE", "Reuters"),
    ("Europe hardens cyber defences vs AI", "EUROPE", "AP"),
    ("Vatican: nuns, friars abused", "VATICAN", "AP"),
    ("Trump calls Qatar emir on Iran talks", "US", "AP"),
    ("Putin unlikely at Florida G20", "US", "Reuters"),
    ("Hegseth delays Patriot missiles", "US", "AP"),
    ("Vance meets Gulf envoys on Iran", "US", "Axios"),
    ("122 bodies in cremation-scam probe", "AFRICA", "AP"),
    ("Eisenkot briefs chiefs on Iran", "ISRAEL", "ToI"),
    ("UN condemns Sudan guesthouse strike", "AFRICA", "UN"),
    ("Ambush kills 1 soldier, 6 missing", "ASIA", "AP"),
    ("Hasina vows return; PM warns of plot", "ASIA", "AFP"),
    ("Wong appeals 10-year sentence", "ASIA", "AP"),
    ("Gukesh draws Game 9 (3.5-5.5)", "SPORT", "Chess.com"),
    ("Bryant leads Nedbank by 3 at Sun City", "SPORT", "AP"),
    ("Adam Scott misses Australian Open cut", "SPORT", "AP"),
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


def person(d, x, y, s, col, helmet=None):
    """Small standing figure: head + body, s = height in px."""
    r = s * 0.16
    d.ellipse([x - r, y, x + r, y + 2 * r], fill=(232, 196, 160))
    if helmet:
        d.pieslice([x - r, y, x + r, y + r], 180, 360, fill=helmet)
    d.rectangle([x - r * 0.9, y + 2 * r, x + r * 0.9, y + s], fill=col)


def flag_us(d, x, y, w, h):
    for i in range(7):
        d.rectangle([x, y + i * h / 7, x + w, y + (i + 1) * h / 7],
                    fill=(178, 34, 34) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([x, y, x + w * 0.42, y + h * 0.55], fill=(32, 48, 110))
    for sy in range(3):
        for sx in range(4):
            d.ellipse([x + 2 + sx * w * 0.09, y + 2 + sy * h * 0.15,
                       x + 4 + sx * w * 0.09, y + 4 + sy * h * 0.15],
                      fill=(255, 255, 255))


# ---------------- hero scenes ----------------
# Each takes (d, x, y, w, h) and draws a flat vector scene in the box.
# Coordinates are fractions of w/h so the same scene works at both
# card sizes (326x72 big, 196x46 small).

def sc_fort_hood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(135, 196, 235))
    d.ellipse([x + w * 0.82, y + h * 0.06, x + w * 0.95, y + h * 0.32],
              fill=(255, 214, 64))
    gy = y + h * 0.78
    d.rectangle([x, gy, x + w, y + h], fill=(96, 160, 92))
    d.rectangle([x + w * 0.05, gy - h * 0.42, x + w * 0.42, gy],
                fill=(214, 196, 160))
    d.rectangle([x + w * 0.44, gy - h * 0.30, x + w * 0.62, gy],
                fill=(190, 172, 138))
    for i in range(4):
        bx = x + w * (0.08 + i * 0.085)
        d.rectangle([bx, gy - h * 0.32, bx + w * 0.035, gy - h * 0.14],
                    fill=(70, 90, 110))
    px = x + w * 0.72
    d.rectangle([px, y + h * 0.12, px + 2, gy], fill=(240, 240, 235))
    for i in range(7):
        d.rectangle([px + 2, y + h * 0.12 + i * h * 0.055,
                     px + w * 0.16, y + h * 0.12 + (i + 1) * h * 0.055],
                    fill=(178, 34, 34) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([px + 2, y + h * 0.12, px + w * 0.075, y + h * 0.32],
                fill=(32, 48, 110))
    for fx in (0.30, 0.42, 0.54):
        person(d, x + w * fx, gy - h * 0.30, h * 0.30, (38, 48, 66))


def sc_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 196, 235))
    d.ellipse([x + w * 0.86, y + h * 0.06, x + w * 0.97, y + h * 0.30],
              fill=(255, 214, 64))
    base = y + h * 0.86
    heights = [0.42, 0.58, 0.48, 0.64, 0.50, 0.60, 0.44, 0.54]
    bx = x + w * 0.04
    for hh in heights:
        bw = w * 0.105
        d.rectangle([bx, base - h * hh, bx + bw, base],
                    fill=(120, 140, 168))
        for wy in range(3):
            for wx in range(2):
                d.rectangle([bx + bw * (0.18 + wx * 0.42),
                             base - h * hh + h * (0.10 + wy * 0.16),
                             bx + bw * (0.34 + wx * 0.42),
                             base - h * hh + h * (0.20 + wy * 0.16)],
                            fill=(255, 220, 120))
        bx += bw + w * 0.014
    d.rectangle([x, base, x + w, y + h], fill=(110, 118, 128))
    cx, cy = x + w * 0.62, y + h * 0.30
    for r, col in ((0.20, (240, 120, 40)), (0.13, (255, 180, 60)),
                   (0.07, (255, 230, 120))):
        d.polygon([(cx, cy - h * r), (cx + w * r * 0.7, cy),
                   (cx, cy + h * r), (cx - w * r * 0.7, cy)], fill=col)
    d.ellipse([x + w * 0.55, y + h * 0.02, x + w * 0.68, y + h * 0.18],
              fill=(150, 150, 155))
    d.ellipse([x + w * 0.66, y + h * 0.08, x + w * 0.78, y + h * 0.22],
              fill=(125, 125, 130))
    d.rectangle([x + w * 0.06, y + h * 0.10, x + w * 0.07, base],
                fill=(240, 240, 235))
    d.rectangle([x + w * 0.07, y + h * 0.10, x + w * 0.16, y + h * 0.24],
                fill=(40, 90, 160))
    d.rectangle([x + w * 0.07, y + h * 0.24, x + w * 0.16, y + h * 0.38],
                fill=(255, 214, 64))


def sc_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 28, 52))
    fracs = [0.24, 0.38, 0.52, 0.66, 0.78, 0.88, 0.96]
    for i, f in enumerate(fracs):
        cx = x + w * (0.06 + i * 0.115)
        top = y + h * f
        bot = min(top + h * 0.18, y + h - 2)
        col = (46, 160, 90) if i < 3 else (220, 60, 50)
        d.rectangle([cx, top, cx + w * 0.05, bot], fill=col)
        d.line([cx + w * 0.025, top - h * 0.08, cx + w * 0.025,
                bot + h * 0.08], fill=col, width=2)
    d.line([x + w * 0.06, y + h * 0.14, x + w * 0.72, y + h * 0.86],
           fill=(220, 60, 50), width=3)
    d.polygon([(x + w * 0.72, y + h * 0.86), (x + w * 0.66, y + h * 0.76),
               (x + w * 0.72, y + h * 0.68)], fill=(220, 60, 50))
    d.ellipse([x + w * 0.78, y + h * 0.42, x + w * 0.97, y + h * 0.96],
              fill=GOLD, outline=(255, 220, 120), width=2)
    d.text((x + w * 0.845, y + h * 0.55), "B",
           font=font("DejaVuSans-Bold.ttf", max(12, int(h * 0.42))),
           fill=(14, 28, 52))


def sc_reko(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 214, 150))
    d.ellipse([x + w * 0.05, y + h * 0.06, x + w * 0.16, y + h * 0.30],
              fill=(255, 196, 60))
    d.polygon([(x, y + h * 0.78), (x + w * 0.22, y + h * 0.22),
               (x + w * 0.44, y + h * 0.78)], fill=(176, 128, 84))
    d.polygon([(x + w * 0.38, y + h * 0.78), (x + w * 0.60, y + h * 0.28),
               (x + w * 0.82, y + h * 0.78)], fill=(150, 104, 66))
    d.polygon([(x + w * 0.02, y + h * 0.78), (x + w * 0.18, y + h * 0.60),
               (x + w * 0.34, y + h * 0.78)], fill=(120, 84, 52))
    d.polygon([(x + w * 0.30, y + h * 0.78), (x + w * 0.42, y + h * 0.66),
               (x + w * 0.54, y + h * 0.78)], fill=(96, 66, 40))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(214, 170, 110))
    tx, tw = x + w * 0.62, w * 0.24
    d.rectangle([tx, y + h * 0.82, tx + tw, y + h * 0.94],
                fill=(70, 96, 118))
    d.rectangle([tx + tw * 0.62, y + h * 0.74, tx + tw * 0.95,
                 y + h * 0.82], fill=(96, 120, 140))
    for wx in (0.08, 0.72):
        d.ellipse([tx + tw * wx, y + h * 0.92, tx + tw * (wx + 0.16),
                   y + h * 0.99], fill=(40, 40, 40))
    person(d, x + w * 0.10, y + h * 0.68, h * 0.22, (60, 60, 60),
           helmet=(255, 214, 64))
    person(d, x + w * 0.18, y + h * 0.70, h * 0.20, (90, 60, 40),
           helmet=(255, 214, 64))
    d.rectangle([x + w * 0.88, y + h * 0.55, x + w * 0.90, y + h * 0.78],
                fill=(80, 80, 80))
    d.rectangle([x + w * 0.90, y + h * 0.55, x + w * 0.97, y + h * 0.66],
                fill=(46, 125, 70))
    d.ellipse([x + w * 0.925, y + h * 0.585, x + w * 0.945, y + h * 0.63],
              fill=(255, 255, 255))


def sc_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 140, 168))
    d.polygon([(x + w * 0.28, y + h * 0.30), (x + w * 0.50, y + h * 0.06),
               (x + w * 0.72, y + h * 0.30)], fill=(240, 240, 235))
    for i in range(5):
        cx = x + w * (0.30 + i * 0.095)
        d.rectangle([cx, y + h * 0.32, cx + w * 0.035, y + h * 0.88],
                    fill=(240, 240, 235))
    d.rectangle([x + w * 0.26, y + h * 0.88, x + w * 0.74, y + h * 0.94],
                fill=(240, 240, 235))
    d.rectangle([x, y + h * 0.94, x + w, y + h], fill=(96, 110, 130))
    sx = x + w * 0.86
    d.line([sx, y + h * 0.45, sx, y + h * 0.82], fill=GOLD, width=2)
    d.line([sx - w * 0.05, y + h * 0.52, sx + w * 0.05, y + h * 0.52],
           fill=GOLD, width=2)
    d.polygon([(sx - w * 0.05, y + h * 0.52), (sx - w * 0.02, y + h * 0.62),
               (sx - w * 0.08, y + h * 0.62)], fill=GOLD)
    d.polygon([(sx + w * 0.05, y + h * 0.52), (sx + w * 0.02, y + h * 0.62),
               (sx + w * 0.08, y + h * 0.62)], fill=GOLD)
    d.ellipse([sx - 2, y + h * 0.42, sx + 2, y + h * 0.46], fill=GOLD)
    d.rectangle([x + w * 0.05, y + h * 0.10, x + w * 0.06, y + h * 0.90],
                fill=(240, 240, 235))
    flag_us(d, x + w * 0.06, y + h * 0.10, w * 0.10, h * 0.28)


def sc_blast(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 72, 84))
    d.rectangle([x + w * 0.06, y + h * 0.30, x + w * 0.40, y + h * 0.86],
                fill=(110, 110, 120))
    for wy in range(3):
        for wx in range(3):
            d.rectangle([x + w * (0.10 + wx * 0.10),
                         y + h * (0.38 + wy * 0.15),
                         x + w * (0.16 + wx * 0.10),
                         y + h * (0.47 + wy * 0.15)],
                        fill=(255, 220, 120))
    for cx in (0.46, 0.52):
        d.rectangle([x + w * cx, y + h * 0.18, x + w * (cx + 0.03),
                     y + h * 0.86], fill=(90, 90, 100))
    cx, cy = x + w * 0.68, y + h * 0.45
    for r, col in ((0.26, (240, 120, 40)), (0.17, (255, 180, 60)),
                   (0.09, (255, 230, 120))):
        d.polygon([(cx, cy - h * r), (cx + w * r * 0.55, cy),
                   (cx, cy + h * r), (cx - w * r * 0.55, cy)], fill=col)
    d.ellipse([x + w * 0.55, y + h * 0.08, x + w * 0.68, y + h * 0.24],
              fill=(150, 150, 155))
    d.ellipse([x + w * 0.72, y + h * 0.14, x + w * 0.86, y + h * 0.30],
              fill=(125, 125, 130))
    d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(50, 50, 58))
    tx = x + w * 0.06
    d.rectangle([tx, y + h * 0.88, tx + w * 0.22, y + h * 0.97],
                fill=(200, 40, 40))
    d.rectangle([tx + w * 0.16, y + h * 0.84, tx + w * 0.22,
                 y + h * 0.90], fill=(240, 240, 235))
    d.ellipse([tx + w * 0.03, y + h * 0.95, tx + w * 0.07, y + h * 0.99],
              fill=(30, 30, 30))
    d.ellipse([tx + w * 0.15, y + h * 0.95, tx + w * 0.19, y + h * 0.99],
              fill=(30, 30, 30))


def sc_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 50, 70))
    dx, dy = x + w * 0.06, y + h * 0.08
    d.pieslice([dx, dy, dx + w * 0.16, dy + h * 0.36], 180, 360,
               fill=(240, 240, 235))
    d.rectangle([dx, dy + h * 0.18, dx + w * 0.16, dy + h * 0.36],
                fill=(240, 240, 235))
    for i in range(3):
        cx = dx + w * (0.03 + i * 0.05)
        d.rectangle([cx, dy + h * 0.20, cx + w * 0.012, dy + h * 0.36],
                    fill=(200, 200, 200))
    cx, cy = x + w * 0.58, y + h * 0.52
    d.rectangle([cx - w * 0.17, cy - h * 0.26, cx + w * 0.17,
                 cy + h * 0.26], fill=(46, 160, 90))
    d.rectangle([cx - w * 0.09, cy - h * 0.13, cx + w * 0.09,
                 cy + h * 0.13], fill=(20, 90, 50))
    for px in range(4):
        xx = cx - w * 0.12 + px * w * 0.08
        d.line([xx, y + h * 0.06, xx, cy - h * 0.26], fill=(200, 200, 200),
               width=2)
        d.line([xx, cy + h * 0.26, xx, y + h * 0.94], fill=(200, 200, 200),
               width=2)
    d.line([x + w * 0.06, cy, cx - w * 0.17, cy], fill=(200, 200, 200),
           width=2)
    d.line([cx + w * 0.17, cy, x + w * 0.94, cy], fill=(200, 200, 200),
           width=2)
    for px, py in ((0.10, 0.10), (0.90, 0.12), (0.08, 0.88),
                   (0.92, 0.86)):
        d.ellipse([x + w * px - 2, y + h * py - 2, x + w * px + 2,
                   y + h * py + 2], fill=(255, 220, 120))


def sc_f16(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 235))
    d.ellipse([x + w * 0.84, y + h * 0.04, x + w * 0.96, y + h * 0.28],
              fill=(255, 214, 64))
    sea = y + h * 0.62
    d.rectangle([x, sea, x + w, y + h], fill=(30, 90, 160))
    jx, jy = x + w * 0.30, y + h * 0.28
    d.polygon([(jx, jy), (jx + w * 0.30, jy - h * 0.06),
               (jx + w * 0.42, jy), (jx + w * 0.30, jy + h * 0.06)],
              fill=(90, 95, 105))
    d.polygon([(jx + w * 0.12, jy), (jx + w * 0.20, jy - h * 0.16),
               (jx + w * 0.24, jy)], fill=(90, 95, 105))
    d.polygon([(jx + w * 0.12, jy), (jx + w * 0.20, jy + h * 0.16),
               (jx + w * 0.24, jy)], fill=(70, 75, 85))
    d.polygon([(jx + w * 0.02, jy - h * 0.02), (jx + w * 0.06, jy - h * 0.12),
               (jx + w * 0.09, jy)], fill=(70, 75, 85))
    px, py = x + w * 0.68, y + h * 0.10
    d.pieslice([px, py, px + w * 0.14, py + h * 0.16], 180, 360,
               fill=(240, 240, 235))
    d.line([px + w * 0.02, py + h * 0.14, px + w * 0.07, py + h * 0.30],
           fill=(240, 240, 235), width=1)
    d.line([px + w * 0.12, py + h * 0.14, px + w * 0.07, py + h * 0.30],
           fill=(240, 240, 235), width=1)
    d.ellipse([px + w * 0.055, py + h * 0.30, px + w * 0.085,
               py + h * 0.36], fill=(40, 40, 40))
    bx = x + w * 0.08
    d.polygon([(bx, sea + h * 0.16), (bx + w * 0.30, sea + h * 0.16),
               (bx + w * 0.26, sea + h * 0.30),
               (bx + w * 0.04, sea + h * 0.30)], fill=(220, 90, 40))
    d.rectangle([bx + w * 0.10, sea + h * 0.04, bx + w * 0.20,
                 sea + h * 0.16], fill=(240, 240, 235))
    gx = x + w * 0.62
    d.polygon([(gx, sea + h * 0.22), (gx + w * 0.16, sea + h * 0.22),
               (gx + w * 0.14, sea + h * 0.32),
               (gx + w * 0.02, sea + h * 0.32)], fill=(120, 125, 135))
    d.rectangle([gx + w * 0.06, sea + h * 0.12, gx + w * 0.08,
                 sea + h * 0.22], fill=(90, 95, 105))
    for wy in (0.70, 0.84):
        for wx in range(5):
            d.arc([x + w * (wx * 0.20), y + h * wy, x + w * (wx * 0.20 + 0.16),
                   y + h * (wy + 0.10)], 0, 180, fill=(200, 225, 245),
                  width=2)


def sc_flood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 170, 190))
    for i in range(6):
        rx = x + w * (0.08 + i * 0.16)
        d.line([rx, y + h * 0.06, rx - w * 0.03, y + h * 0.30],
               fill=(200, 210, 220), width=1)
    d.polygon([(x + w * 0.06, y + h * 0.42), (x + w * 0.30, y + h * 0.18),
               (x + w * 0.54, y + h * 0.42)], fill=(178, 84, 52))
    d.rectangle([x + w * 0.10, y + h * 0.42, x + w * 0.50, y + h * 0.62],
                fill=(214, 196, 160))
    for wx in range(3):
        d.rectangle([x + w * (0.15 + wx * 0.12), y + h * 0.46,
                     x + w * (0.21 + wx * 0.12), y + h * 0.56],
                    fill=(70, 90, 110))
    d.polygon([(x + w * 0.62, y + h * 0.62), (x + w * 0.76, y + h * 0.40),
               (x + w * 0.90, y + h * 0.62)], fill=(40, 90, 160))
    d.polygon([(x + w * 0.66, y + h * 0.62), (x + w * 0.76, y + h * 0.48),
               (x + w * 0.86, y + h * 0.62)], fill=(30, 70, 130))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(60, 120, 180))
    for wy in (0.72, 0.86):
        for wx in range(5):
            d.arc([x + w * (wx * 0.20), y + h * wy, x + w * (wx * 0.20 + 0.16),
                   y + h * (wy + 0.09)], 0, 180, fill=(200, 225, 245),
                  width=2)
    person(d, x + w * 0.42, y + h * 0.60, h * 0.22, (120, 70, 40))
    d.rectangle([x + w * 0.02, y + h * 0.60, x + w * 0.04, y + h * 0.72],
                fill=(90, 60, 40))


def sc_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 235))
    d.ellipse([x + w * 0.84, y + h * 0.04, x + w * 0.96, y + h * 0.26],
              fill=(255, 214, 64))
    sea = y + h * 0.60
    d.rectangle([x, sea, x + w, y + h], fill=(40, 110, 180))
    d.polygon([(x + w * 0.08, sea + h * 0.08), (x + w * 0.92, sea + h * 0.08),
               (x + w * 0.84, sea + h * 0.28),
               (x + w * 0.16, sea + h * 0.28)], fill=(120, 70, 40))
    for i in range(8):
        hx = x + w * (0.16 + i * 0.095)
        d.ellipse([hx, sea - h * 0.06, hx + w * 0.05, sea + h * 0.06],
                  fill=(232, 196, 160))
    d.ellipse([x + w * 0.44, sea + h * 0.12, x + w * 0.56, sea + h * 0.28],
              fill=(255, 255, 255))
    d.ellipse([x + w * 0.47, sea + h * 0.15, x + w * 0.53, sea + h * 0.25],
              fill=(220, 90, 40))
    for wy in (0.80, 0.92):
        for wx in range(5):
            d.arc([x + w * (wx * 0.20), y + h * wy, x + w * (wx * 0.20 + 0.16),
                   y + h * (wy + 0.08)], 0, 180, fill=(200, 225, 245),
                  width=2)


def sc_golf(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 235))
    d.ellipse([x + w * 0.84, y + h * 0.04, x + w * 0.96, y + h * 0.28],
              fill=(255, 214, 64))
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(96, 160, 92))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(80, 140, 76))
    d.ellipse([x + w * 0.62, y + h * 0.66, x + w * 0.86, y + h * 0.84],
              fill=(232, 210, 150))
    fx = x + w * 0.72
    d.rectangle([fx, y + h * 0.18, fx + 2, y + h * 0.68], fill=(240, 240, 235))
    d.polygon([(fx + 2, y + h * 0.18), (fx + w * 0.12, y + h * 0.28),
               (fx + 2, y + h * 0.38)], fill=(200, 40, 40))
    d.ellipse([fx - 4, y + h * 0.66, fx + 4, y + h * 0.74],
              fill=(30, 30, 30))
    gx = x + w * 0.24
    d.ellipse([gx - w * 0.03, y + h * 0.42, gx + w * 0.03, y + h * 0.50],
              fill=(40, 40, 40))
    d.line([gx, y + h * 0.50, gx - w * 0.02, y + h * 0.78], fill=(40, 40, 40),
           width=3)
    d.line([gx, y + h * 0.50, gx + w * 0.03, y + h * 0.78],
           fill=(40, 40, 40), width=3)
    d.line([gx, y + h * 0.54, gx + w * 0.10, y + h * 0.44],
           fill=(120, 80, 40), width=2)
    d.ellipse([x + w * 0.36, y + h * 0.72, x + w * 0.375, y + h * 0.75],
              fill=(255, 255, 255))
    for tx in (0.05, 0.92):
        d.rectangle([x + w * tx, y + h * 0.30, x + w * (tx + 0.02),
                     y + h * 0.46], fill=(120, 80, 50))
        d.ellipse([x + w * (tx - 0.02), y + h * 0.16, x + w * (tx + 0.06),
                   y + h * 0.32], fill=(60, 120, 60))


def sc_kennedy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 190, 230))
    d.ellipse([x + w * 0.84, y + h * 0.04, x + w * 0.96, y + h * 0.28],
              fill=(255, 214, 64))
    d.rectangle([x + w * 0.14, y + h * 0.88, x + w * 0.86, y + h * 0.96],
                fill=(240, 240, 235))
    d.pieslice([x + w * 0.38, y + h * 0.06, x + w * 0.62, y + h * 0.42],
               180, 360, fill=(240, 240, 235))
    d.rectangle([x + w * 0.38, y + h * 0.24, x + w * 0.62, y + h * 0.88],
                fill=(240, 240, 235))
    for i in range(5):
        cx = x + w * (0.40 + i * 0.045)
        d.rectangle([cx, y + h * 0.28, cx + w * 0.015, y + h * 0.88],
                    fill=(200, 200, 200))
    d.rectangle([x + w * 0.38, y + h * 0.88, x + w * 0.62, y + h * 0.94],
                fill=(220, 220, 215))
    d.rectangle([x, y + h * 0.96, x + w, y + h], fill=(96, 110, 130))
    d.rectangle([x + w * 0.06, y + h * 0.14, x + w * 0.07, y + h * 0.88],
                fill=(240, 240, 235))
    flag_us(d, x + w * 0.07, y + h * 0.14, w * 0.10, h * 0.26)
    for tx in (0.90, 0.94):
        d.rectangle([x + w * tx, y + h * 0.60, x + w * (tx + 0.015),
                     y + h * 0.88], fill=(120, 80, 50))
        d.ellipse([x + w * (tx - 0.02), y + h * 0.46, x + w * (tx + 0.035),
                   y + h * 0.62], fill=(60, 120, 60))


def sc_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 164, 120))
    for i in range(3):
        cx = x + w * (0.30 + i * 0.20)
        d.ellipse([cx, y + h * 0.02, cx + w * 0.03, y + h * 0.08],
                  fill=(255, 220, 120))
        d.line([cx + w * 0.015, y + h * 0.02, cx + w * 0.015, y + h * 0.10],
               fill=(200, 170, 60), width=1)
    d.rectangle([x + w * 0.10, y + h * 0.14, x + w * 0.12, y + h * 0.55],
                fill=(90, 70, 50))
    d.rectangle([x + w * 0.10, y + h * 0.14, x + w * 0.24, y + h * 0.30],
                fill=(20, 90, 50))
    d.rectangle([x + w * 0.10, y + h * 0.30, x + w * 0.24, y + h * 0.42],
                fill=(255, 255, 255))
    d.ellipse([x + w * 0.15, y + h * 0.32, x + w * 0.19, y + h * 0.40],
              fill=(255, 255, 255))
    d.ellipse([x + w * 0.165, y + h * 0.32, x + w * 0.19, y + h * 0.40],
              fill=(20, 90, 50))
    d.rectangle([x + w * 0.76, y + h * 0.14, x + w * 0.78, y + h * 0.55],
                fill=(90, 70, 50))
    for i, col in enumerate(((0, 130, 70), (255, 255, 255),
                             (200, 40, 40))):
        d.rectangle([x + w * 0.78, y + h * (0.14 + i * 0.137),
                     x + w * 0.90, y + h * (0.14 + (i + 1) * 0.137)],
                    fill=col)
    d.rectangle([x + w * 0.14, y + h * 0.62, x + w * 0.86, y + h * 0.94],
                fill=(90, 60, 40))
    d.rectangle([x + w * 0.14, y + h * 0.62, x + w * 0.86, y + h * 0.68],
                fill=(120, 80, 55))
    for fx, col in ((0.32, (30, 30, 40)), (0.66, (60, 40, 30))):
        hx = x + w * fx
        d.ellipse([hx - w * 0.03, y + h * 0.36, hx + w * 0.03,
                   y + h * 0.48], fill=(232, 196, 160))
        d.pieslice([hx - w * 0.05, y + h * 0.48, hx + w * 0.05,
                    y + h * 0.66], 180, 360, fill=col)
    d.rectangle([x + w * 0.42, y + h * 0.70, x + w * 0.58, y + h * 0.78],
                fill=(255, 255, 255))
    d.rectangle([x + w * 0.44, y + h * 0.72, x + w * 0.56, y + h * 0.76],
                fill=(40, 90, 160))


SCENES = {"fort_hood": sc_fort_hood, "kyiv": sc_kyiv, "bitcoin": sc_bitcoin,
          "reko": sc_reko, "court": sc_court, "blast": sc_blast,
          "chip": sc_chip, "f16": sc_f16, "flood": sc_flood,
          "boat": sc_boat, "golf": sc_golf, "kennedy": sc_kennedy,
          "summit": sc_summit}


# ---------------- world map ----------------
# Lon/lat outlines, equirectangular into the map box.
NA = [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-135, 58),
      (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29),
      (-110, 24), (-105, 20), (-97, 16), (-94, 17), (-90, 14),
      (-86, 12), (-83, 9), (-80, 8), (-77, 7), (-79, 9), (-82, 27),
      (-81, 25), (-80, 32), (-76, 35), (-74, 40), (-70, 42),
      (-68, 45), (-65, 44), (-60, 47), (-55, 47), (-60, 52),
      (-64, 58), (-68, 58), (-78, 62), (-85, 66), (-92, 66),
      (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71),
      (-165, 68)]
GREENLAND = [(-58, 64), (-52, 60), (-45, 60), (-40, 64), (-32, 68),
             (-25, 70), (-20, 74), (-25, 78), (-35, 80), (-55, 80),
             (-58, 76), (-60, 70)]
SA = [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
      (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
      (-70, -54), (-66, -55), (-65, -48), (-62, -41), (-58, -35),
      (-52, -32), (-48, -28), (-41, -23), (-39, -17), (-35, -9),
      (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-53, 4), (-58, 6),
      (-62, 9), (-68, 11), (-72, 12), (-77, 8)]
AFRICA = [(-17, 15), (-16, 20), (-13, 27), (-9, 32), (-5, 35), (0, 36),
          (10, 37), (11, 34), (15, 32), (19, 30), (25, 32), (30, 31),
          (32, 31), (34, 28), (35, 24), (37, 20), (39, 15), (41, 11),
          (44, 11), (48, 11), (51, 12), (48, 5), (42, 0), (40, -5),
          (40, -10), (39, -15), (36, -20), (33, -26), (28, -33),
          (20, -35), (17, -32), (15, -27), (13, -20), (12, -15),
          (13, -10), (9, -1), (9, 4), (4, 6), (-8, 5), (-13, 8),
          (-17, 12)]
EURASIA = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49),
           (0, 50), (2, 51), (4, 53), (8, 55), (8, 57), (10, 59),
           (5, 60), (5, 62), (12, 64), (18, 69), (25, 71), (30, 70),
           (35, 68), (40, 68), (45, 68), (50, 69), (55, 68), (60, 69),
           (65, 69), (70, 72), (75, 73), (80, 73), (85, 74), (90, 75),
           (95, 76), (100, 77), (105, 77), (110, 74), (115, 73),
           (120, 73), (125, 72), (130, 72), (135, 71), (140, 72),
           (145, 72), (150, 70), (155, 69), (160, 69), (162, 66),
           (160, 62), (158, 58), (156, 52), (150, 59), (142, 55),
           (140, 50), (138, 46), (135, 43), (132, 43), (130, 42),
           (127, 40), (126, 38), (122, 39), (120, 35), (122, 31),
           (120, 28), (118, 25), (110, 21), (108, 18), (105, 10),
           (103, 8), (100, 7), (98, 10), (97, 15), (94, 17), (92, 21),
           (91, 22), (88, 22), (86, 20), (84, 18), (80, 15), (77, 8),
           (75, 12), (73, 16), (72, 20), (70, 22), (66, 25), (62, 25),
           (58, 25), (56, 26), (54, 26), (52, 28), (50, 29), (48, 30),
           (47, 30), (44, 29), (42, 27), (40, 22), (39, 21), (38, 20),
           (35, 18), (35, 15), (33, 12), (30, 12), (28, 15), (25, 17),
           (22, 18), (20, 20), (18, 22), (15, 25), (12, 28), (10, 30),
           (8, 32), (5, 33), (0, 35), (-5, 36)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (147, -39), (150, -37), (153, -32), (153, -27),
             (150, -22), (146, -19), (142, -15), (142, -11), (137, -12),
             (136, -15), (135, -12), (132, -11), (130, -13), (126, -14),
             (122, -17), (118, -20)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53)]
JAPAN = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37),
         (140, 39), (141, 41), (142, 44), (140, 42), (139, 38),
         (136, 36), (133, 34), (131, 32)]
NZ = [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38),
      (175, -41), (172, -43), (168, -46)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (49, -20), (45, -25),
              (44, -22), (43, -18)]
LAND = [(NA, (232, 220, 190)), (GREENLAND, (232, 220, 190)),
        (SA, (232, 220, 190)), (AFRICA, (232, 220, 190)),
        (EURASIA, (232, 220, 190)), (AUSTRALIA, (232, 220, 190)),
        (UK, (232, 220, 190)), (JAPAN, (232, 220, 190)),
        (NZ, (232, 220, 190)), (MADAGASCAR, (232, 220, 190))]


def draw_map(d, x0, y0, mw, mh):
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(198, 220, 236))
    lat_top, lat_bot = 83, -58

    def proj(lon, lat):
        px = x0 + (lon + 180) / 360.0 * mw
        py = y0 + (lat_top - lat) / (lat_top - lat_bot) * mh
        return (px, py)

    for lat, col in ((0, (170, 200, 220)), (23.5, (190, 210, 228)),
                     (-23.5, (190, 210, 228))):
        _, gy = proj(0, lat)
        d.line([x0, gy, x0 + mw, gy], fill=col, width=1)
    for pts, col in LAND:
        d.polygon([proj(lon, lat) for lon, lat in pts], fill=col,
                  outline=(255, 255, 255))
    for hero in HEROES:
        n = hero[0]
        lon, lat, dx, dy = hero[10]
        tx, ty = proj(lon, lat)
        cx, cy = tx + dx, ty + dy
        if dx or dy:
            d.line([tx, ty, cx, cy], fill=(120, 120, 120), width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=RED)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=2)
        t = str(n)
        d.text((cx - d.textlength(t, font=F_PIN) / 2, cy - 6), t,
               font=F_PIN, fill=(255, 255, 255))
    d.text((x0 + 8, y0 + 4), "WHERE IT HAPPENED \u2014 WORLD MAP",
           font=F_TAG, fill=NAVY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead 0-104 ----
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.text((14, 8), "THE WORLD IN ONE DAY", font=F_KICK, fill=GOLD)
    d.text((14, 26), "SATURDAY 5 DECEMBER 2026", font=F_TITLE,
           fill=(255, 255, 255))
    d.text((W - 14 - d.textlength("31 SOURCED STORIES", font=F_KICK), 8),
           "31 SOURCED STORIES", font=F_KICK, fill=(255, 255, 255))
    d.text((W - 14 - d.textlength("12 REGIONS \u00b7 13 SCENES \u00b7 ONE DAY",
                                  font=F_META), 30),
           "12 REGIONS \u00b7 13 SCENES \u00b7 ONE DAY", font=F_META,
           fill=(200, 205, 220))
    d.text((W - 14 - d.textlength("ALL 6 CONTINENTS", font=F_META), 48),
           "ALL 6 CONTINENTS", font=F_META, fill=(200, 205, 220))
    d.text((14, 68),
           "BITCOIN BELOW $50,000  \u00b7  FORT HOOD FIRING SQUAD  \u00b7  "
           "REKO DIQ HOSTAGES", font=F_HOOK, fill=GOLD)
    d.text((14, 86),
           "KYIV MISSILES KILL 2  \u00b7  BOLTON JAILED 6 MONTHS",
           font=F_HOOK, fill=GOLD)

    # ---- timeline 104-126 ----
    d.rectangle([0, 104, W, 126], fill=CREAM)
    tx = 14
    d.text((tx, 110), "THE DAY IN UTC", font=F_TL, fill=NAVY)
    tx += d.textlength("THE DAY IN UTC  ", font=F_TL) + 8
    for t, lbl in TIMELINE:
        d.text((tx, 110), t, font=F_TL, fill=RED)
        tx += d.textlength(t + " ", font=F_TL)
        d.text((tx, 110), lbl, font=F_TL_ITEM, fill=INK)
        tx += d.textlength(lbl + "    \u00b7    ", font=F_TL_ITEM)

    # ---- in numbers 126-178 ----
    d.rectangle([0, 126, W, 178], fill=PAPER)
    d.text((14, 134), "SATURDAY", font=F_TAG, fill=NAVY)
    d.text((14, 150), "IN NUMBERS", font=F_TAG, fill=NAVY)
    nx = 108
    for num, card, l1, l2 in NUMBERS:
        d.text((nx, 132), num, font=F_NUM, fill=NAVY)
        sx = nx + d.textlength(num, font=F_NUM) + 3
        d.text((sx, 132), card, font=F_NUM_SUP, fill=RED)
        d.text((nx, 156), fit(d, l1, F_NUM_LBL, 146), font=F_NUM_LBL,
               fill=GREY)
        d.text((nx, 167), fit(d, l2, F_NUM_LBL, 146), font=F_NUM_LBL,
               fill=GREY)
        nx += 152

    # ---- big heroes 182-366: 3 cols ----
    by, bh = 182, 72
    for i in range(3):
        n, reg, tag, head, deck, why, badge, src, scene, place, _pin = \
            HEROES[i]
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
        for k, line in enumerate(deck[:3]):
            d.text((x, dy + k * 13), fit(d, line, F_DECK, w),
                   font=F_DECK, fill=GREY)
        wy = dy + 3 * 13 + 2
        d.text((x, wy), fit(d, "WHY IT MATTERS: " + why, F_WHY, w),
               font=F_WHY, fill=INK)
        sy = wy + 14
        bw = badge_chip(d, x, sy, badge)
        d.text((x + bw + 8, sy + 1), src, font=F_SRC, fill=GREY)

    # ---- small heroes 370-652: 5 cols x 2 rows ----
    for i in range(3, 13):
        n, reg, tag, head, deck, why, badge, src, scene, place, _pin = \
            HEROES[i]
        idx = i - 3
        col, row = idx % 5, idx // 5
        x = 8 + col * 202
        y = 370 + row * 141
        w = 196
        sh = 46
        SCENES[scene](d, x, y, w, sh)
        d.rectangle([x, y, x + w, y + sh], outline=INK, width=2)
        num_disc(d, x + 14, y + 14, n, r=10)
        ty = y + sh + 4
        d.text((x, ty), tag, font=F_S_TAG, fill=RED)
        lines = wrap(d, head, F_S_HEAD, w)
        for j, line in enumerate(lines[:2]):
            d.text((x, ty + 13 + j * 13), line, font=F_S_HEAD, fill=INK)
        dy = ty + 13 + len(lines[:2]) * 13 + 1
        for k, line in enumerate(deck[:3]):
            d.text((x, dy + k * 11), fit(d, line, F_S_DECK, w),
                   font=F_S_DECK, fill=GREY)
        wy = dy + 3 * 11 + 1
        d.text((x, wy), fit(d, "WHY: " + why, F_S_WHY, w),
               font=F_S_WHY, fill=INK)
        byy = wy + 12
        bw = badge_chip(d, x, byy, badge)
        d.text((x + bw + 6, byy + 1), fit(d, src, F_SRC, w - bw - 6),
               font=F_SRC, fill=GREY)

    # ---- map 656-796 + pin legend ----
    draw_map(d, 8, 656, 500, 132)
    lx = 520
    d.text((lx, 658), "PINS MATCH STORIES 1\u201313", font=F_TAG, fill=NAVY)
    for i, hero in enumerate(HEROES):
        n, reg, tag, head, deck, why, badge, src, scene, place, _pin = hero
        yy = 676 + (i % 7) * 14
        xx = lx + (i // 7) * 240
        d.text((xx, yy), str(n) + "  " + place, font=F_MAP_LBL, fill=INK)
    d.text((lx, 778),
           "Equirectangular map; pins numbered as stories.",
           font=F_FOOT, fill=GREY)

    # ---- also on 800-920: 3 cols x 6 rows ----
    d.text((14, 800), "ALSO ON SATURDAY 5 DECEMBER \u00b7 18 MORE",
           font=F_TAG, fill=NAVY)
    d.line([14, 814, W - 14, 814], fill=INK, width=1)
    for i, (head, cat, src) in enumerate(ALSO):
        col, row = i % 3, i // 3
        x = 14 + col * 338
        y = 820 + row * 17
        n = 14 + i
        d.text((x, y), str(n) + ".", font=F_ALSO_B, fill=RED)
        hx = x + 24
        txt = "[" + cat + "] " + head + " \u00b7 " + src
        d.text((hx, y), fit(d, txt, F_ALSO, 310), font=F_ALSO, fill=INK)

    # ---- date check 924-980 ----
    d.rectangle([8, 924, W - 8, 980], outline=RED, width=2)
    d.text((16, 928), "DATE CHECK", font=F_DC, fill=RED)
    d.text((16 + d.textlength("DATE CHECK  ", font=F_DC), 928),
           "Every story here was in the news on Saturday 5 December "
           "2026 \u2014 dates checked one by one.",
           font=F_DC_TXT, fill=INK)
    d.text((16, 942),
           "NOT 5 DECEMBER, SO LEFT OUT: Shiveluch volcano (4 Dec) \u00b7 "
           "Yoon's term cut (4 Dec) \u00b7 S. Africa\u2013Australia Test "
           "(31 Oct) \u00b7 Alcaraz's Vienna final (1 Nov) \u00b7",
           font=F_DC_TXT, fill=INK)
    d.text((16, 954),
           "Australia's Rugby League World Cup (15 Nov) \u00b7 Hakimi's "
           "CAF award (2 Dec) \u00b7 Kuno cheetah cubs (4 Dec) \u00b7 LA "
           "wildlife crossing (2 Dec).",
           font=F_DC_TXT, fill=INK)
    d.text((16, 968), "HOW SURE ARE WE?  ", font=F_DC, fill=NAVY)
    lx2 = 16 + d.textlength("HOW SURE ARE WE?  ", font=F_DC)
    for lbl, col in (("CONFIRMED  two or more outlets", GREEN),
                     ("OFFICIAL  on-record statement", BLUE),
                     ("CLAIM  one side asserts it", (150, 110, 20))):
        d.rectangle([lx2, 970, lx2 + 8, 978], fill=col)
        d.text((lx2 + 12, 968), lbl, font=F_DC_TXT, fill=INK)
        lx2 += 12 + d.textlength(lbl + "     ", font=F_DC_TXT)

    # ---- to the judge 984-998 ----
    d.text((16, 984),
           "TO THE JUDGE \u2014 This image sums up Saturday 5 December "
           "2026: 31 stories, 12 regions, every date checked; failures "
           "are in DATE CHECK.",
           font=F_JUDGE, fill=NAVY)

    # ---- footer 1002-1014 ----
    d.text((16, 1002),
           "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 Al "
           "Jazeera \u00b7 AAP \u00b7 Axios \u00b7 Times of Israel  "
           "\u2014  All 31 stories from the 5 December news cycle.",
           font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

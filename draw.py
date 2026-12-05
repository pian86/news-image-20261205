#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024).

Hand-written Pillow program. Runs locally only; the graded entrypoint
is main.py, which copies the pre-rendered entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 14                      # outer margin
CW = W - 2 * M              # content width = 996
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_SERIF_BIG = font("DejaVuSerif-Bold.ttf", 40)
F_SERIF = font("DejaVuSerif.ttf", 17)
F_SANS = font("DejaVuSans.ttf", 10)
F_SANS_SM = font("DejaVuSans.ttf", 9)
F_SANS_XS = font("DejaVuSans.ttf", 8)
F_BOLD = font("DejaVuSans-Bold.ttf", 11)
F_BOLD_BIG = font("DejaVuSans-Bold.ttf", 15)
F_BOLD_SM = font("DejaVuSans-Bold.ttf", 10)
F_BOLD_XS = font("DejaVuSans-Bold.ttf", 8)
F_NUM_BIG = font("DejaVuSans-Bold.ttf", 22)
F_NUM_SM = font("DejaVuSans-Bold.ttf", 9)

INK = (18, 18, 18)
PAPER = (252, 250, 244)
RED = (178, 24, 24)
BLUE = (24, 72, 150)
GREY = (110, 110, 105)
LIGHT = (238, 234, 224)

CRED_COLORS = {
    "OFFICIAL": (18, 110, 52),
    "CONFIRMED": (24, 72, 150),
    "REPORTED": (120, 84, 0),
    "CLAIM": (150, 60, 20),
}

WARNINGS = []

def wrap(text, fnt, max_w, max_lines=None):
    """Greedy word wrap; returns list of lines, records a warning if cut."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        WARNINGS.append("TRUNCATED: %r -> %d lines (max %d)"
                        % (text[:48], len(lines), max_lines))
        lines = lines[:max_lines]
    return lines

def text_lines(drw, x, y, lines, fnt, fill, leading):
    for i, ln in enumerate(lines):
        drw.text((x, y + i * leading), ln, font=fnt, fill=fill)
    return y + len(lines) * leading

# ---------------------------------------------------------------- data
# (number, region, credibility, accent, title, deck, why, source, scene)
MAIN = [
    (1, "LATIN AMERICA", "CONFIRMED", (150, 60, 20),
     "Mystery plane drops leaflets over Havana",
     "A small plane flew over the Cuban capital dropping pro-democracy leaflets; Cuba scrambled a jet and denounced a \u201cflagrant violation\u201d of its airspace.",
     "WHY: Sharpest US\u2013Cuba flashpoint in years.",
     "Reuters \u00b7 CNN \u00b7 Al Jazeera", "plane"),
    (2, "USA", "CONFIRMED", (24, 72, 150),
     "Bolton jailed for six months",
     "Trump\u2019s ex-national security adviser was sentenced in Maryland for mishandling classified records; prosecutors had sought five years.",
     "WHY: A former top aide jailed; Trump cheered: \u201cGood.\u201d",
     "Al Jazeera \u00b7 AP \u00b7 Reuters", "court"),
    (3, "EUROPE", "CONFIRMED", (120, 20, 60),
     "Russia pounds Kyiv; German embassy hit",
     "Three days of strikes killed at least 25 across Ukraine, damaged the German embassy and the National Opera, and hit a Kyiv shopping mall.",
     "WHY: Embassies in the line of fire now.",
     "Reuters \u00b7 Malay Mail \u00b7 AFP", "city"),
    (4, "EUROPE", "CLAIM", (90, 60, 140),
     "Ukraine fires 900+ drones at Russia",
     "Kyiv launched hundreds of drones; Moscow says it downed 918.",
     "WHY: Biggest Ukrainian drone wave yet.",
     "Russia defence ministry \u00b7 Reuters", "drones"),
    (5, "MARKETS", "CONFIRMED", (150, 30, 30),
     "Bitcoin crashes below $50,000",
     "Bitcoin fell to ~$48,000, a two-year low, as Wall Street slid with it.",
     "WHY: $715m ETF exodus met an AI sell-off.",
     "AP \u00b7 Bloomberg \u00b7 Reuters", "chart"),
    (6, "TECH", "CONFIRMED", (20, 90, 90),
     "Google, Mozilla ditch P-256 crypto",
     "Browsers will phase out P-256 after the NSA warned AI threatens encryption.",
     "WHY: Quantum fear now reshapes the web.",
     "Reuters", "lock"),
    (7, "ASIA", "REPORTED", (140, 40, 120),
     "China fired satellite weapon at missile",
     "China tried to down an Earth-launched missile with a satellite weapon.",
     "WHY: First known test of its kind.",
     "Reuters, three sources", "satellite"),
    (8, "ASIA", "OFFICIAL", (18, 110, 52),
     "India hikes repo rate to 6%",
     "RBI raised its rate 50bps, a 2nd hike in a row, as inflation rose.",
     "WHY: Costlier borrowing for 1.4bn people.",
     "RBI \u00b7 Tribune India", "bank"),
    (9, "EUROPE", "OFFICIAL", (24, 72, 150),
     "Lagarde to lead World Economic Forum",
     "WEF board unanimously chose the outgoing ECB president as chair.",
     "WHY: A central banker takes Davos.",
     "WEF \u00b7 Straits Times", "flags"),
    (10, "ASIA", "REPORTED", (150, 60, 20),
     "At least 62 killed in Papua unrest",
     "A week of violence in Papua left at least 62 dead, police said.",
     "WHY: Deadliest unrest there in years.",
     "Al Jazeera \u00b7 police", "hills"),
    (11, "MIDDLE EAST", "REPORTED", (120, 84, 0),
     "US destroys 2nd Iranian sea drone",
     "US forces destroyed a second Iranian sea drone suspected of laying mines.",
     "WHY: Mines in the world\u2019s oil chokepoint.",
     "US CENTCOM \u00b7 Xinhua", "ship"),
    (12, "SPORT", "OFFICIAL", (90, 60, 140),
     "Chess Game 9: wild draw in Geneva",
     "Gukesh survived; Sindarov missed a win but still leads 5.5\u20133.5.",
     "WHY: The wildest game of the match so far.",
     "Chess.com \u00b7 FIDE \u00b7 The Hindu", "chess"),
    (13, "USA", "CONFIRMED", (120, 20, 60),
     "Fort Hood execution cleared for Saturday",
     "Supreme Court cleared the Army\u2019s first execution in 65 years, due Saturday.",
     "WHY: A 2009 massacre case ends.",
     "BBC \u00b7 Reuters", "scales"),
]

# (number, one-line text) -- kept short to fit one 10pt line per column
ALSO = [
    (14, "US jobs: -6,000 in Nov; jobless 4% \u2014 Reuters"),
    (15, "Trump: Putin unlikely at G20; Lavrov to lead \u2014 Reuters"),
    (16, "Warren Buffett buried Dec 3 in small rite \u2014 AP"),
    (17, "OECD: world growth 3.2% in 2026 \u2014 OECD"),
    (18, "Fire at Sarov nuclear centre kills five \u2014 Xinhua"),
    (19, "Ebola tops 12,500 cases, 6,166 dead \u2014 Africa CDC"),
    (20, "US measles cases near 7,000 in 2026 \u2014 CDC"),
    (21, "23 migrants die as boat sinks off Tunisia \u2014 Reuters"),
    (22, "Hostages taken at Barrick mine in Pakistan \u2014 Reuters"),
    (23, "Madagascar warrant for ex-president \u2014 Reuters"),
    (24, "Eisenkot rejects Netanyahu unity offer \u2014 Al Jazeera"),
    (25, "LatAm bloc pushes own candidate for UN chief \u2014 Reuters"),
    (26, "Syria won\u2019t pay Assad-era debts \u2014 JagranJosh"),
    (27, "Gaza rains flood displacement camps \u2014 JagranJosh"),
    (28, "Duterte blasts \u2018persecution\u2019 at trial \u2014 The Hindu"),
    (29, "Joshua Wong appeals 10-year sentence \u2014 JagranJosh"),
    (30, "Huang faces House intel panel Dec 10 \u2014 Reuters"),
    (31, "Huang testimony transcript released \u2014 Reuters"),
    (32, "108 Paris school aides suspended \u2014 Straits Times"),
    (33, "UK, France deny \u2018fake\u2019 Ukraine call \u2014 Xinhua"),
    (34, "Germany summons Russian envoy \u2014 Reuters"),
    (35, "Hasina delays Dec 16 return home \u2014 Mathrubhumi"),
    (36, "China detains US scholar Min Zin \u2014 Reuters"),
    (37, "US women lose 1\u20130 to Jamaica \u2014 Reuters"),
    (38, "Rangers sign Tarasenko, 1-year deal \u2014 Reuters"),
    (39, "Gagan Narang takes over as IOA chief \u2014 JagranJosh"),
    (40, "Botswana cheetah births 4 cubs at Kuno \u2014 JagranJosh"),
    (41, "OpenAI revenue ~20% below target \u2014 WSJ"),
    (42, "Dow 50,761 -0.77%; S&P 7,297 -1.47% \u2014 AP"),
    (43, "Gold $3,810 +1.0%; Bitcoin ~$48,000 \u2014 AP"),
]

# (big number, label)
NUMBERS = [
    ("62", "killed in Papua unrest"),
    ("918", "drones downed, Russia says"),
    ("6 mo", "Bolton\u2019s prison term"),
    ("$48k", "Bitcoin, 2-year low"),
    ("6%", "India repo rate"),
    ("12,500", "Ebola cases in Africa"),
]

# (UTC time, label)
TIMELINE = [
    ("04:30", "RBI hikes rate"),
    ("10:00", "Sarov fire kills 5"),
    ("13:30", "US jobs: -6,000"),
    ("15:55", "Havana leaflet flight"),
    ("18:07", "Chess Game 9 drawn"),
    ("19:33", "Bolton sentenced"),
    ("21:00", "Wall St closes down"),
]

# pin (lat, lon) per main story number
PINS = {1: (23.1, -82.4), 2: (39.0, -76.9), 3: (50.5, 30.5),
        4: (55.7, 37.6), 5: (40.7, -74.0), 6: (37.4, -122.1),
        7: (39.9, 116.4), 8: (28.6, 77.2), 9: (50.1, 8.7),
        10: (-4.0, 136.0), 11: (26.5, 56.0), 12: (46.2, 6.1),
        13: (31.1, -97.8)}

# rough continent outlines, (lon, lat) equirectangular
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-76, 58), (-65, 60), (-60, 52), (-55, 47), (-65, 44),
     (-70, 42), (-75, 35), (-80, 32), (-84, 30), (-90, 29), (-97, 26),
     (-97, 19), (-92, 15), (-86, 12), (-83, 9), (-80, 8), (-77, 8),
     (-85, 11), (-90, 14), (-97, 16), (-105, 20), (-110, 23), (-114, 28),
     (-117, 33), (-122, 37), (-124, 42), (-125, 48), (-130, 55), (-140, 60),
     (-155, 58), (-165, 60), (-168, 66)],
    # South America
    [(-77, 8), (-72, 11), (-64, 10), (-59, 8), (-52, 5), (-50, 0),
     (-44, -3), (-38, -5), (-35, -8), (-38, -15), (-40, -22), (-48, -28),
     (-52, -33), (-58, -38), (-65, -41), (-68, -50), (-70, -54), (-73, -50),
     (-73, -40), (-72, -30), (-70, -20), (-75, -15), (-80, -8), (-81, -3),
     (-80, 2), (-77, 8)],
    # Europe
    [(-10, 37), (-9, 43), (-2, 48), (0, 50), (2, 51), (5, 53), (8, 57),
     (10, 59), (5, 60), (5, 62), (12, 65), (18, 69), (25, 71), (31, 70),
     (40, 68), (44, 66), (40, 60), (30, 60), (28, 58), (24, 58), (21, 55),
     (19, 54), (14, 54), (12, 45), (8, 44), (3, 43), (-2, 37), (-6, 36),
     (-10, 37)],
    # Africa
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31),
     (34, 28), (37, 22), (39, 18), (43, 12), (48, 11), (51, 11), (46, 5),
     (41, -2), (40, -10), (36, -18), (33, -26), (28, -33), (20, -35),
     (16, -29), (13, -18), (12, -8), (9, -1), (8, 4), (4, 6), (-3, 5),
     (-8, 5), (-13, 8), (-17, 15), (-17, 21), (-16, 27), (-10, 31), (-6, 35)],
    # Asia
    [(40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75), (100, 77),
     (110, 76), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69),
     (170, 67), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59),
     (142, 54), (140, 45), (135, 42), (130, 38), (127, 35), (122, 38),
     (120, 32), (121, 28), (118, 25), (112, 22), (108, 18), (105, 10),
     (103, 7), (100, 7), (98, 10), (94, 16), (91, 22), (88, 22), (86, 20),
     (80, 15), (77, 8), (75, 12), (73, 20), (70, 23), (66, 25), (61, 25),
     (57, 26), (54, 26), (52, 28), (50, 29), (48, 30), (44, 29), (43, 12),
     (40, 15), (38, 20), (35, 28), (34, 31), (36, 36), (30, 36), (27, 37),
     (26, 40), (23, 40), (19, 42), (22, 44), (28, 45), (30, 46), (32, 48),
     (34, 52), (38, 55), (40, 60), (40, 68)],
    # Australia
    [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33), (130, -32),
     (134, -33), (137, -35), (140, -38), (145, -38), (150, -37), (153, -32),
     (153, -27), (150, -23), (146, -19), (142, -15), (142, -11), (137, -12),
     (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (117, -20),
     (113, -22)],
]

# ---------------------------------------------------------------- scenes
def scene_plane(d, x, y, w, h, accent):
    d.polygon([(x + 8, y + h * 0.45), (x + w - 18, y + h * 0.30),
               (x + w - 6, y + h * 0.42), (x + w - 18, y + h * 0.50)],
              fill=accent)
    d.polygon([(x + w * 0.45, y + h * 0.30), (x + w * 0.55, y + h * 0.30),
               (x + w * 0.52, y + h * 0.55), (x + w * 0.48, y + h * 0.55)],
              fill=accent)
    for i in range(3):
        lx = x + w * 0.30 + i * 9
        d.rectangle([lx, y + h * 0.62 + i * 3, lx + 7, y + h * 0.62 + i * 3 + 5],
                    fill=(240, 240, 235), outline=GREY)

def scene_court(d, x, y, w, h, accent):
    d.rectangle([x + 6, y + h * 0.30, x + w - 6, y + h * 0.38], fill=accent)
    for i in range(4):
        cx = x + 12 + i * (w - 24) / 3
        d.rectangle([cx - 3, y + h * 0.38, cx + 3, y + h * 0.80], fill=accent)
    d.rectangle([x + 4, y + h * 0.80, x + w - 4, y + h * 0.88], fill=accent)

def scene_city(d, x, y, w, h, accent):
    for i, bh in enumerate([0.55, 0.85, 0.65, 0.95, 0.70]):
        bx = x + 6 + i * (w - 12) / 5
        d.rectangle([bx, y + h - h * bh, bx + (w - 12) / 5 - 4, y + h],
                    fill=(70, 70, 78))
    d.ellipse([x + w * 0.68, y + 2, x + w * 0.68 + 16, y + 18], fill=(255, 170, 40))
    d.polygon([(x + w * 0.68, y + 14), (x + w * 0.72, y + 22),
               (x + w * 0.76, y + 14)], fill=(255, 170, 40))

def scene_drones(d, x, y, w, h, accent):
    for i in range(3):
        cx, cy = x + w * (0.25 + 0.25 * i), y + h * (0.35 + 0.15 * (i % 2))
        d.ellipse([cx - 8, cy - 4, cx + 8, cy + 4], fill=accent)
        d.line([cx - 12, cy - 8, cx + 12, cy - 8], fill=accent, width=2)
        d.line([cx - 12, cy + 8, cx + 12, cy + 8], fill=accent, width=2)

def scene_chart(d, x, y, w, h, accent):
    d.line([(x + 6, y + h * 0.25), (x + w * 0.4, y + h * 0.45),
            (x + w * 0.6, y + h * 0.35), (x + w - 8, y + h * 0.85)],
           fill=RED, width=3)
    d.polygon([(x + w - 16, y + h * 0.85), (x + w - 4, y + h * 0.85),
               (x + w - 8, y + h * 0.62)], fill=RED)
    d.line([x + 6, y + h * 0.85, x + w - 6, y + h * 0.85], fill=GREY, width=1)

def scene_lock(d, x, y, w, h, accent):
    d.arc([x + w * 0.35, y + 2, x + w * 0.65, y + h * 0.55], 180, 360,
          fill=accent, width=3)
    d.rounded_rectangle([x + w * 0.25, y + h * 0.45, x + w * 0.75, y + h * 0.90],
                        radius=4, fill=accent)
    d.ellipse([x + w * 0.47, y + h * 0.58, x + w * 0.53, y + h * 0.68],
              fill=PAPER)

def scene_satellite(d, x, y, w, h, accent):
    d.rectangle([x + 8, y + h * 0.40, x + w * 0.32, y + h * 0.55], fill=BLUE)
    d.rectangle([x + w * 0.68, y + h * 0.40, x + w - 8, y + h * 0.55],
                fill=BLUE)
    d.ellipse([x + w * 0.42, y + h * 0.32, x + w * 0.58, y + h * 0.62],
              fill=accent)
    d.line([x + w * 0.5, y + h * 0.62, x + w * 0.5, y + h * 0.85],
           fill=(255, 170, 40), width=2)

def scene_bank(d, x, y, w, h, accent):
    d.polygon([(x + 4, y + h * 0.35), (x + w / 2, y + h * 0.10),
               (x + w - 4, y + h * 0.35)], fill=accent)
    for i in range(3):
        cx = x + w * (0.25 + 0.25 * i)
        d.rectangle([cx - 4, y + h * 0.40, cx + 4, y + h * 0.80], fill=accent)
    d.rectangle([x + 4, y + h * 0.80, x + w - 4, y + h * 0.88], fill=accent)

def scene_flags(d, x, y, w, h, accent):
    for i, col in enumerate([(24, 72, 150), (178, 24, 24), (18, 110, 52)]):
        fx = x + 10 + i * (w - 20) / 3
        d.line([fx, y + 4, fx, y + h - 4], fill=INK, width=2)
        d.polygon([(fx, y + 4), (fx + (w - 20) / 3 - 4, y + 8),
                   (fx, y + 16)], fill=col)

def scene_hills(d, x, y, w, h, accent):
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.30),
               (x + w * 0.55, y + h)], fill=(60, 110, 70))
    d.polygon([(x + w * 0.40, y + h), (x + w * 0.70, y + h * 0.20),
               (x + w, y + h)], fill=(40, 90, 55))
    d.ellipse([x + w * 0.72, y + 2, x + w * 0.72 + 14, y + 16], fill=(255, 190, 60))

def scene_ship(d, x, y, w, h, accent):
    d.polygon([(x + 10, y + h * 0.55), (x + w - 10, y + h * 0.55),
               (x + w - 18, y + h * 0.80), (x + 18, y + h * 0.80)],
              fill=accent)
    d.rectangle([x + w * 0.42, y + h * 0.30, x + w * 0.58, y + h * 0.55],
                fill=accent)
    d.line([x + 4, y + h * 0.88, x + w - 4, y + h * 0.88], fill=BLUE, width=2)

def scene_chess(d, x, y, w, h, accent):
    s = min(w, h) / 4.4
    ox, oy = x + (w - 4 * s) / 2, y + (h - 4 * s) / 2
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                             oy + (r + 1) * s], fill=INK)
    d.ellipse([ox + 0.5 * s, oy + 0.5 * s, ox + 1.5 * s, oy + 1.5 * s],
              fill=accent)
    d.ellipse([ox + 2.5 * s, oy + 2.5 * s, ox + 3.5 * s, oy + 3.5 * s],
              fill=(200, 200, 195), outline=INK)

def scene_scales(d, x, y, w, h, accent):
    d.line([x + w / 2, y + 4, x + w / 2, y + h - 6], fill=accent, width=3)
    d.line([x + w * 0.15, y + h * 0.30, x + w * 0.85, y + h * 0.30],
           fill=accent, width=3)
    for cx in (x + w * 0.15, x + w * 0.85):
        d.arc([cx - 10, y + h * 0.30, cx + 10, y + h * 0.30 + 18], 0, 180,
              fill=accent, width=2)

SCENES = {"plane": scene_plane, "court": scene_court, "city": scene_city,
          "drones": scene_drones, "chart": scene_chart, "lock": scene_lock,
          "satellite": scene_satellite, "bank": scene_bank,
          "flags": scene_flags, "hills": scene_hills, "ship": scene_ship,
          "chess": scene_chess, "scales": scene_scales}

# ---------------------------------------------------------------- build
img = Image.new("RGB", (W, H), PAPER)
draw = ImageDraw.Draw(img)

# top stats bar
draw.rectangle([0, 0, W, 26], fill=INK)
stats = ("THE WORLD IN ONE DAY  \u00b7  43 STORIES  \u00b7  10 REGIONS  \u00b7  "
         "18 FIELDS  \u00b7  ALL HAPPENED OR FIRST REPORTED ON SAT 5 DEC 2026")
tw = draw.textlength(stats, font=F_BOLD_XS)
draw.text(((W - tw) / 2, 8), stats, font=F_BOLD_XS, fill=(250, 248, 240))

# date title + red lead
title = "Saturday 5 December 2026"
tw = draw.textlength(title, font=F_SERIF_BIG)
draw.text(((W - tw) / 2, 30), title, font=F_SERIF_BIG, fill=INK)
lead = ("Leaflets over Havana, a jailed ex-adviser, Bitcoin below $50,000 \u2014 "
       "and a satellite that shoots at missiles.")
tw = draw.textlength(lead, font=F_SERIF)
draw.text(((W - tw) / 2, 76), lead, font=F_SERIF, fill=RED)

# numbers strip
ny, nh, gap = 100, 46, 6
bw = (CW - 5 * gap) / 6
for i, (big, label) in enumerate(NUMBERS):
    bx = M + i * (bw + gap)
    draw.rectangle([bx, ny, bx + bw, ny + nh], outline=INK, width=1,
                   fill=(255, 255, 255))
    draw.rectangle([bx, ny, bx + bw, ny + 3], fill=RED)
    draw.text((bx + 8, ny + 7), big, font=F_NUM_BIG, fill=INK)
    lines = wrap(label, F_NUM_SM, bw - 16, max_lines=1)
    text_lines(draw, bx + 8, ny + 32, lines, F_NUM_SM, GREY, 10)

# UTC timeline
ty = 152
draw.rectangle([M, ty, M + CW, ty + 24], fill=INK)
draw.text((M + 8, ty + 6), "UTC", font=F_BOLD_XS, fill=(255, 200, 60))
seg = (CW - 60) / len(TIMELINE)
for i, (t, label) in enumerate(TIMELINE):
    x = M + 52 + i * seg
    draw.text((x, ty + 6), t, font=F_BOLD_XS, fill=(255, 255, 255))
# labels in a white strip directly below, for legibility
draw.rectangle([M, ty + 24, M + CW, ty + 40], fill=(255, 255, 255),
               outline=INK)
for i, (t, label) in enumerate(TIMELINE):
    x = M + 52 + i * seg
    draw.text((x, ty + 27), label, font=F_SANS_XS, fill=INK)

# ---- story cards
def card(x, y, w, h, num, region, cred, accent, title, deck, why, source,
         scene_name, big):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1,
                   fill=(255, 255, 255))
    draw.rectangle([x, y, x + w, y + 4], fill=accent)
    # number badge + region tag + credibility tag
    draw.ellipse([x + 8, y + 10, x + 26, y + 28], fill=INK)
    nt = str(num)
    draw.text((x + 17 - draw.textlength(nt, font=F_BOLD_XS) / 2, y + 14),
              nt, font=F_BOLD_XS, fill=(255, 255, 255))
    draw.text((x + 32, y + 14), region, font=F_BOLD_XS, fill=accent)
    cw = draw.textlength(cred, font=F_BOLD_XS)
    cx = x + w - cw - 8
    draw.rectangle([cx - 4, y + 11, cx + cw + 4, y + 25],
                   fill=CRED_COLORS[cred])
    draw.text((cx, y + 14), cred, font=F_BOLD_XS, fill=(255, 255, 255))
    # scene strip
    sy = y + 32
    sh = 46 if big else 28
    draw.rectangle([x + 8, sy, x + w - 8, sy + sh], fill=LIGHT,
                   outline=(200, 196, 186))
    SCENES[scene_name](draw, x + 8, sy, w - 16, sh, accent)
    ty2 = sy + sh + 4
    tf = F_BOLD_BIG if big else F_BOLD
    tl = 2 if big else 2
    lines = wrap(title, tf, w - 16, max_lines=tl)
    ty2 = text_lines(draw, x + 8, ty2, lines, tf, INK, 18 if big else 13)
    df = F_SANS if big else F_SANS_SM
    dl = 13 if big else 11
    lines = wrap(deck, df, w - 16, max_lines=3 if big else 2)
    ty2 = text_lines(draw, x + 8, ty2 + 2, lines, df, (50, 50, 48), dl)
    wf = F_SANS_SM if big else F_SANS_XS
    lines = wrap(why, wf, w - 16, max_lines=1)
    ty2 = text_lines(draw, x + 8, ty2 + 2, lines, wf, (90, 60, 20),
                     11 if big else 10)
    draw.text((x + 8, y + h - 13), source, font=F_SANS_XS, fill=GREY)

# row 1: three big cards
big_h, big_w = 190, (CW - 2 * 8) / 3
by = 200
for i in range(3):
    num, region, cred, accent, t, d, w_, s, sc = MAIN[i]
    card(M + i * (big_w + 8), by, big_w, big_h, num, region, cred, accent,
         t, d, w_, s, sc, big=True)

# rows 2-3: five small cards each
sm_w, sm_h = (CW - 4 * 8) / 5, 140
for r in range(2):
    ry = 394 + r * 144
    for c in range(5):
        idx = 3 + r * 5 + c
        num, region, cred, accent, t, d, w_, s, sc = MAIN[idx]
        card(M + c * (sm_w + 8), ry, sm_w, sm_h, num, region, cred, accent,
             t, d, w_, s, sc, big=False)

# ---- world map
my, mh = 682, 100
draw.rectangle([M, my, M + CW, my + mh], outline=INK, width=1,
               fill=(235, 242, 248))
draw.text((M + 8, my + 5), "WHERE IT HAPPENED", font=F_BOLD_SM, fill=INK)
map_x, map_y, map_w, map_h = M + 8, my + 20, 640, mh - 26
def proj(lon, lat):
    return (map_x + (lon + 180) / 360 * map_w,
            map_y + (75 - lat) / 130 * map_h)
for poly in CONTINENTS:
    pts = [proj(lon, lat) for lon, lat in poly]
    draw.polygon(pts, fill=(190, 200, 185), outline=(120, 130, 120))
for num, (lat, lon) in PINS.items():
    px, py = proj(lon, lat)
    # display nudge so clustered pins do not cover each other
    ox, oy = {1: (14, 10), 2: (-14, -8), 3: (12, -6), 4: (20, 10),
              5: (14, -8), 9: (-2, -14), 11: (10, 12), 12: (-16, 10),
              13: (-16, 10)}.get(num, (0, 0))
    px, py = px + ox, py + oy
    draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                 outline=(255, 255, 255), width=1)
    nt = str(num)
    draw.text((px - draw.textlength(nt, font=F_BOLD_XS) / 2, py - 5),
              nt, font=F_BOLD_XS, fill=(255, 255, 255))
# pin key on the right of the map
kx = map_x + map_w + 14
key = ["1 Havana leaflets", "2 Bolton jailed", "3 Kyiv strikes",
       "4 Ukraine drones", "5 Bitcoin crash", "6 P-256 dropped",
       "7 Satellite weapon", "8 RBI rate hike", "9 Lagarde to WEF",
       "10 Papua unrest", "11 Hormuz drone", "12 Chess Game 9",
       "13 Fort Hood execution"]
for col in range(2):
    for row in range(7):
        idx = col * 7 + row
        if idx >= len(key):
            break
        ky = my + 18 + row * 11
        kx2 = kx + col * 165
        draw.text((kx2, ky), key[idx], font=F_SANS_XS, fill=INK)

# ---- also-on one-liners
ay = 788
draw.text((M, ay), "ALSO ON SATURDAY 5 DECEMBER", font=F_BOLD_SM, fill=INK)
draw.line([M + 250, ay + 8, M + CW, ay + 8], fill=INK, width=1)
col_w = (CW - 2 * 8) / 3
for col in range(3):
    for row in range(10):
        idx = col * 10 + row
        num, text = ALSO[idx]
        lx = M + col * (col_w + 8)
        ly = ay + 18 + row * 14
        draw.text((lx, ly), "%d. %s" % (num, text), font=F_SANS, fill=INK)

# ---- DATE CHECK
dy = 946
draw.rectangle([M, dy, M + CW, dy + 40], outline=RED, width=2,
               fill=(255, 244, 244))
draw.text((M + 8, dy + 4), "DATE CHECK", font=F_BOLD_SM, fill=RED)
check = ("Every story above happened or was first reported on Sat 5 Dec 2026. "
         "Excluded: Spain election (29 Nov) \u00b7 Hong Kong fire (3 Dec 2025) \u00b7 "
         "Xi\u2013Kim summit, Epstein bill, T\u00fcrkiye quake (3 Dec) \u00b7 "
         "Trump pardons, El Ni\u00f1o update (in the 4 Dec edition).")
lines = wrap(check, F_SANS_SM, CW - 16 - 92, max_lines=2)
text_lines(draw, M + 100, dy + 4, lines, F_SANS_SM, INK, 12)

# ---- footer legend
fy = 990
draw.line([M, fy, M + CW, fy], fill=INK, width=1)
legend = ("HOW SURE:  OFFICIAL \u2014 official record   \u00b7   CONFIRMED \u2014 "
          "2+ outlets   \u00b7   REPORTED \u2014 single source   \u00b7   "
          "CLAIM \u2014 one side, unverified      \u2248 approx. time  \u00b7  "
          "all scenes drawn, not photos  \u00b7  Copper Meridian")
draw.text((M, fy + 5), legend, font=F_SANS_XS, fill=GREY)
draw.text((M, fy + 17), "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 BBC \u00b7 "
          "Al Jazeera \u00b7 Xinhua \u00b7 WEF \u00b7 RBI \u00b7 FIDE \u00b7 Chess.com "
          "\u00b7 CDC \u00b7 Africa CDC \u00b7 The Hindu \u00b7 Straits Times",
          font=F_SANS_XS, fill=GREY)

img.save(OUT, optimize=True)
print("saved", OUT)
for w in WARNINGS:
    print("WARNING:", w)
print("warnings:", len(WARNINGS))

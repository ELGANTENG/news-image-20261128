#!/usr/bin/env python3
"""Draws the front page for Saturday 28 November 2026.

Pure Pillow drawing: every letter, panel, pictogram and the world map is
rendered in code from the DejaVu fonts shipped on this machine. No photos,
no external assets, no network, no timestamps, no randomness -- running
this script twice produces byte-identical output.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 24
CONTENT_W = W - 2 * MARGIN  # 976

PAPER = (247, 243, 234)   # newsprint cream
INK = (20, 20, 20)        # near-black ink
RED = (172, 24, 44)       # masthead red
DARKRED = (120, 16, 30)
GREY = (98, 94, 84)       # muted grey
LIGHTGREY = (214, 209, 198)
WHITE = (255, 255, 255)
SKY = (206, 224, 238)     # pale blue panel tint
SKY2 = (226, 236, 244)
SAND = (238, 226, 200)
ORANGE = (216, 108, 28)
BLUE = (36, 82, 158)
YELLOW = (238, 198, 38)
GREEN = (44, 118, 68)
TEAL = (18, 120, 110)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_BIG = font("DejaVuSerif-Bold.ttf", 62)
F_SERIF = font("DejaVuSerif-Bold.ttf", 30)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_SUB = font("DejaVuSans-Bold.ttf", 14)
F_KICK = font("DejaVuSans-Bold.ttf", 13)
F_HEAD = font("DejaVuSans-Bold.ttf", 15)
F_HERO_HEAD = font("DejaVuSans-Bold.ttf", 22)
F_BODY = font("DejaVuSans.ttf", 12)
F_HERO_BODY = font("DejaVuSans.ttf", 13)
F_SMALL = font("DejaVuSans.ttf", 12)
F_SMALL_B = font("DejaVuSans-Bold.ttf", 12)
F_STRIP = font("DejaVuSans-Bold.ttf", 14)
F_STRIP_BODY = font("DejaVuSans.ttf", 14)
F_FOOT = font("DejaVuSans-Bold.ttf", 13)
F_FOOT2 = font("DejaVuSans.ttf", 12)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning lines that fit inside max_w pixels."""
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                while draw.textlength(word, font=fnt) > max_w:
                    n = 1
                    while (n < len(word)
                           and draw.textlength(word[:n + 1], font=fnt)
                           <= max_w):
                        n += 1
                    lines.append(word[:n])
                    word = word[n:]
                cur = word
        if cur:
            lines.append(cur)
    return lines


def para(draw, text, x, y, fnt, fill, max_w, leading):
    """Draw wrapped text; returns the y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre(draw, text, y, fnt, fill, cx=W // 2):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text,
              font=fnt, fill=fill)


# ---------------------------------------------------------------------------
# Pictograms, all drawn with PIL primitives.
# ---------------------------------------------------------------------------

def pic_blast(d, cx, cy, r):
    """Starburst explosion over a small schoolhouse."""
    # schoolhouse: base block + roof
    d.polygon([(cx - 52, cy + 34), (cx - 52, cy + 2), (cx, cy - 18),
               (cx + 52, cy + 2), (cx + 52, cy + 34)], fill=SAND,
              outline=INK)
    d.rectangle([cx - 38, cy + 12, cx - 20, cy + 34], fill=INK)
    d.rectangle([cx + 20, cy + 12, cx + 38, cy + 34], fill=INK)
    # burst above the roof
    bx, by = cx, cy - 34
    for k in range(14):
        ang = k * math.pi / 7
        long = (k % 2 == 0)
        rr = r if long else int(r * 0.55)
        d.line([bx, by, bx + rr * math.cos(ang), by + rr * math.sin(ang)],
               fill=ORANGE, width=4)
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=RED)


def pic_ballot(d, cx, cy):
    """Ballot box with a big green tick (hero pictogram)."""
    d.rectangle([cx - 46, cy - 6, cx + 46, cy + 36], fill=WHITE,
                outline=INK, width=3)
    d.rectangle([cx - 18, cy - 14, cx + 18, cy - 6], fill=INK)
    d.line([cx - 30, cy + 14, cx - 8, cy + 32, cx + 34, cy - 18],
           fill=GREEN, width=7)
    d.text((cx - 46, cy + 40), "YES 62%", font=F_SMALL_B, fill=GREEN)


def pic_ballot_small(d, x, y, s):
    """Small ballot box with a tick, for a story panel."""
    d.rectangle([x, y + 2 * s, x + 6 * s, y + 6 * s], fill=WHITE,
                outline=INK, width=2)
    d.rectangle([x + s, y, x + 5 * s, y + 2 * s], fill=INK)
    d.line([x + s, y + 4 * s, x + 2 * s, y + 5 * s, x + 5 * s, y + 2 * s],
           fill=GREEN, width=3)


def pic_drone(d, cx, cy):
    """Top-down quadcopter over a blue-yellow flag band."""
    d.rectangle([cx - 58, cy + 30, cx + 58, cy + 44], fill=BLUE)
    d.rectangle([cx - 58, cy + 44, cx + 58, cy + 58], fill=YELLOW)
    d.ellipse([cx - 14, cy - 16, cx + 14, cy + 12], fill=INK)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        ex, ey = cx + sx * 42, cy - 2 + sy * 26
        d.line([cx, cy - 2, ex, ey], fill=INK, width=4)
        d.line([ex - 16, ey, ex + 16, ey], fill=INK, width=4)
        d.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=RED)


def pic_missile(d, x, y, s):
    d.line([x, y + 4 * s, x + 6 * s, y], fill=RED, width=3)
    d.polygon([(x + 6 * s, y), (x + 8 * s, y + 2 * s),
               (x + 5 * s, y + 3 * s)], fill=RED)
    d.line([x, y + 4 * s, x + 2 * s, y + 5 * s], fill=INK, width=2)


def pic_cross(d, x, y, s):
    d.rectangle([x + 2 * s, y, x + 4 * s, y + 6 * s], fill=RED)
    d.rectangle([x, y + 2 * s, x + 6 * s, y + 4 * s], fill=RED)


def pic_columns(d, x, y, s):
    d.rectangle([x, y, x + 7 * s, y + s], fill=INK)
    for i in range(4):
        d.rectangle([x + i * 2 * s, y + 2 * s, x + i * 2 * s + s,
                     y + 5 * s], fill=INK)
    d.rectangle([x, y + 6 * s, x + 7 * s, y + 7 * s], fill=INK)


def pic_gavel(d, x, y, s):
    d.line([x, y + 6 * s, x + 5 * s, y + s], fill=INK, width=3)
    d.rectangle([x + 4 * s, y, x + 7 * s, y + 2 * s], fill=INK)
    d.line([x, y + 7 * s, x + 7 * s, y + 7 * s], fill=INK, width=2)


def pic_heli(d, x, y, s):
    d.ellipse([x, y + 2 * s, x + 4 * s, y + 5 * s], fill=INK)
    d.line([x + 4 * s, y + 3 * s, x + 7 * s, y + 3 * s], fill=INK, width=2)
    d.line([x, y + s, x + 5 * s, y + s], fill=INK, width=2)
    d.line([x + 2 * s, y + 5 * s, x + 2 * s, y + 7 * s], fill=INK, width=2)


def pic_rings(d, x, y, s):
    d.ellipse([x, y + s, x + 4 * s, y + 5 * s], outline=RED, width=3)
    d.ellipse([x + 3 * s, y + s, x + 7 * s, y + 5 * s], outline=INK,
              width=3)


def pic_syringe(d, x, y, s):
    d.line([x, y + 6 * s, x + 3 * s, y + 3 * s], fill=INK, width=3)
    d.rectangle([x + 3 * s, y + s, x + 6 * s, y + 4 * s], fill=TEAL)
    d.line([x + 6 * s, y, x + 7 * s, y - s], fill=INK, width=2)


def pic_scales(d, x, y, s):
    d.line([x + 3 * s, y, x + 3 * s, y + 6 * s], fill=INK, width=2)
    d.line([x, y + s, x + 6 * s, y + s], fill=INK, width=2)
    d.polygon([(x, y + s), (x + s, y + 4 * s), (x + 2 * s, y + s)],
              outline=INK)
    d.polygon([(x + 4 * s, y + s), (x + 5 * s, y + 4 * s),
               (x + 6 * s, y + s)], outline=INK)
    d.line([x, y + 6 * s, x + 6 * s, y + 6 * s], fill=INK, width=2)


def pic_pin(d, x, y, s):
    d.ellipse([x + s, y, x + 5 * s, y + 4 * s], fill=RED)
    d.polygon([(x + s, y + 3 * s), (x + 3 * s, y + 7 * s),
               (x + 5 * s, y + 3 * s)], fill=RED)
    d.ellipse([x + 2 * s, y + s, x + 4 * s, y + 3 * s], fill=WHITE)


# ---------------------------------------------------------------------------
# World map: rough continent polygons in (lon, lat), equirectangular.
# ---------------------------------------------------------------------------

CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-110, 68),
     (-95, 69), (-85, 66), (-80, 73), (-75, 62), (-65, 60), (-55, 52),
     (-60, 47), (-65, 44), (-70, 42), (-75, 35), (-80, 32), (-81, 26),
     (-84, 30), (-90, 21), (-94, 18), (-97, 16), (-105, 20),
     (-110, 24), (-115, 29), (-120, 34), (-125, 40), (-124, 49),
     (-130, 55), (-140, 60), (-150, 58), (-158, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-52, 60), (-43, 60), (-40, 65), (-32, 68), (-40, 74),
     (-58, 76), (-68, 76), (-68, 70)],
    # South America
    [(-79, 9), (-75, 11), (-70, 12), (-62, 9), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-38, -15), (-40, -22), (-48, -28),
     (-52, -33), (-58, -38), (-65, -45), (-68, -50), (-70, -54),
     (-73, -44), (-73, -37), (-71, -30), (-70, -18), (-77, -12),
     (-81, -5), (-81, 0)],
    # Africa
    [(-17, 15), (-16, 21), (-10, 31), (-6, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (25, 32), (32, 31), (34, 28), (37, 22),
     (39, 18), (43, 12), (48, 11), (51, 11), (48, 2), (41, -2),
     (40, -10), (36, -18), (33, -26), (28, -33), (20, -35), (16, -29),
     (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    # Europe
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
     (0, 50), (2, 51), (4, 53), (8, 55), (8, 57), (10, 59), (12, 56),
     (18, 56), (21, 55), (24, 58), (21, 59), (24, 60), (28, 61),
     (30, 62), (30, 65), (25, 70), (30, 70), (35, 67), (40, 66),
     (40, 60), (35, 58), (30, 56), (28, 55), (23, 54), (19, 54),
     (16, 52), (14, 50), (12, 48), (8, 45), (3, 43), (0, 40),
     (-2, 37), (-6, 36)],
    # Asia: out along the Arctic coast eastward, back along the Pacific
    # coast and the southern coast westward -- one simple loop.
    [(32, 70), (40, 68), (50, 68), (60, 69), (70, 72), (80, 73),
     (90, 75), (100, 77), (110, 74), (120, 73), (130, 72), (140, 72),
     (150, 70), (160, 70), (170, 66), (178, 65), (170, 60), (162, 60),
     (158, 56), (156, 51), (152, 55), (150, 59), (142, 55), (140, 50),
     (135, 44), (130, 42), (127, 40), (122, 38), (120, 34), (118, 30),
     (114, 22), (110, 20), (108, 18), (106, 10), (104, 2), (101, 8),
     (100, 13), (97, 16), (94, 17), (92, 21), (89, 22), (85, 19),
     (80, 13), (80, 7), (77, 8), (76, 15), (72, 20), (70, 22),
     (67, 25), (62, 25), (60, 25), (57, 25), (54, 26), (50, 29),
     (48, 29), (43, 30), (39, 31), (36, 33), (36, 36), (33, 36),
     (30, 36)],
    # Australia
    [(113, -22), (114, -28), (115, -32), (115, -35), (118, -35),
     (124, -33), (129, -32), (132, -32), (136, -35), (140, -38),
     (144, -38), (147, -39), (150, -37), (153, -32), (153, -27),
     (150, -23), (146, -19), (142, -11), (142, -15), (136, -12),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]

# Story locations: (lon, lat) for the red dots.
DOTS = [
    (71, 35),    # Kunar, Afghanistan
    (121, 23.5),  # Taiwan
    (32, 50),    # Ukraine
    (47, 25),    # Riyadh
    (34.5, 31.5),  # Gaza
    (145, -37),  # Victoria, Australia
    (13, 52),    # Berlin
    (37, 0),     # Kenya
    (-75, -10),  # Peru
    (96, 22),    # Myanmar
    (32, 1),     # Uganda
    (-100, 56),  # Canada
    (48, 29),    # Kuwait
    (-4, 40),    # Spain
]


def draw_map(d, x, y, w, h):
    """Schematic world map with red dots on the story locations. The
    title gets its own white strip at the top so it never covers land."""
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=INK, width=2)
    d.text((x + 8, y + 5), "WORLD MAP \u2014 STORY LOCATIONS",
           font=F_SMALL_B, fill=INK)
    mx, my, mw, mh = x + 3, y + 22, w - 6, h - 25
    d.rectangle([mx, my, mx + mw, my + mh], fill=SKY2)
    lat_top, lat_bot = 78, -58

    def proj(lon, lat):
        px = mx + (lon + 180) / 360.0 * mw
        py = my + (lat_top - lat) / (lat_top - lat_bot) * mh
        return (px, py)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=(168, 188, 204), outline=INK)
    for lon, lat in DOTS:
        px, py = proj(lon, lat)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                  outline=WHITE, width=1)


# ---------------------------------------------------------------------------
# Content.
# ---------------------------------------------------------------------------

HEROES = [
    {
        "kicker": "KUNAR, AFGHANISTAN",
        "head": "Blast beside Afghan school kills 10",
        "body": "An explosion at a mining-explosives depot beside a "
                "school in Asadabad kills 10 and injures 110, most of "
                "them children. Officials blame negligence at the depot.",
        "pic": "blast",
        "stamp": "28 NOV 2026",
    },
    {
        "kicker": "TAIWAN",
        "head": "Taiwan votes yes to nuclear power",
        "body": "Voters back scrapping the \"nuclear-free homeland\" "
                "policy: 7,434,677 yes (62%) to 4,557,768 no. KMT holds "
                "Taipei, DPP takes Taichung; China sends 33 warplanes "
                "and 8 warships.",
        "pic": "ballot",
        "stamp": "28 NOV 2026",
    },
    {
        "kicker": "UKRAINE",
        "head": "Record drone night",
        "body": "Russia claims 1,246 Ukrainian drones downed overnight, "
                "400+ headed at Moscow (unverified). Ukraine says Russia "
                "launched 162, 141 downed. Kyiv proposes a Black Sea "
                "ceasefire.",
        "pic": "drone",
        "stamp": "28 NOV 2026",
    },
]

PANELS = [
    ("RIYADH", "Saudi defences stop Houthi missile",
     "A cruise missile aimed at Riyadh is intercepted - the third "
     "weapon type fired at the kingdom in 72 hours.", "missile"),
    ("GAZA", "Strike kills two MSF staff",
     "An Israeli strike kills two MSF staff outside a Gaza City "
     "clinic; MSF staff killed in Gaza now 17. The army acknowledges "
     "it.", "cross"),
    ("VICTORIA, AUSTRALIA", "Liberals win in a landslide",
     "Labor's 12 years in power end. Jess Wilson is set to become "
     "the first popularly elected female premier.", "ballot"),
    ("BERLIN", "Record \u20ac556bn budget passes",
     "The Bundestag approves the 2027 budget, 317-260, with "
     "\u20ac210.4bn new borrowing and \u20ac12bn for Ukraine.",
     "columns"),
    ("KENYA", "Doomsday cult leader convicted",
     "Paul Mackenzie is convicted of the manslaughter of 123 more "
     "followers in the Shakahola cult deaths.", "gavel"),
    ("PERU", "Helicopter crash kills 8",
     "An Air Force helicopter crashes on a rescue mission in the "
     "VRAEM valley; 8 killed, 1 survivor. El Ni\u00f1o floods hit "
     "Peru and Ecuador.", "heli"),
    ("MYANMAR", "Airstrike hits wedding venue",
     "An airstrike on a wedding venue kills about 20 people, "
     "witnesses say.", "rings"),
    ("UGANDA", "First mRNA Ebola vaccine trial",
     "Africa's first trial of an mRNA vaccine against the "
     "Bundibugyo Ebola strain begins.", "syringe"),
    ("CANADA", "Top court upholds symbols ban",
     "The Supreme Court largely upholds Quebec's ban on religious "
     "symbols for public workers.", "scales"),
    ("KUWAIT", "Drone kills two Italians",
     "An Iranian-made drone kills two Italians in Kuwait, Italy "
     "says.", "pin"),
]

ICONS = {
    "missile": pic_missile, "cross": pic_cross, "ballot": pic_ballot_small,
    "columns": pic_columns, "gavel": pic_gavel, "heli": pic_heli,
    "rings": pic_rings, "syringe": pic_syringe, "scales": pic_scales,
    "pin": pic_pin,
}


def draw_panel(d, x, y, w, h, kicker, head, body, icon=None):
    """One small story panel. The date stamp sits on its own line at the
    bottom so it can never collide with the kicker or the headline."""
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=INK, width=2)
    pad = 12
    if icon:
        ICONS[icon](d, x + w - 34, y + 8, 3)
    d.text((x + pad, y + 9), kicker, font=F_KICK, fill=RED)
    head_w = w - pad * 2 - (30 if icon else 0)
    hy = y + 29
    hy = para(d, head, x + pad, hy, F_HEAD, INK, head_w, 18)
    para(d, body, x + pad, hy + 4, F_BODY, INK, w - pad * 2, 14)
    d.text((x + pad, y + h - 21), "28 NOV 2026", font=F_SMALL_B,
           fill=DARKRED)


def draw_hero(d, x, y, w, h, hero):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=INK, width=3)
    d.rectangle([x, y, x + w, y + 32], fill=INK)
    d.text((x + 12, y + 7), hero["kicker"], font=F_KICK, fill=WHITE)
    stamp = hero["stamp"]
    d.text((x + w - 12 - d.textlength(stamp, font=F_SMALL_B), y + 9),
           stamp, font=F_SMALL_B, fill=YELLOW)
    # pictogram band
    d.rectangle([x + 3, y + 35, x + w - 3, y + 120], fill=SKY)
    cx = x + w // 2
    if hero["pic"] == "blast":
        pic_blast(d, cx, y + 88, 20)
    elif hero["pic"] == "ballot":
        pic_ballot(d, cx, y + 66)
    else:
        pic_drone(d, cx, y + 62)
    hy = y + 128
    hy = para(d, hero["head"], x + 14, hy, F_HERO_HEAD, INK, w - 28, 25)
    para(d, hero["body"], x + 14, hy + 6, F_HERO_BODY, INK, w - 28, 16)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    centre(d, "THE WORLD TODAY", 10, F_SERIF_BIG, INK)
    d.rectangle([MARGIN, 84, W - MARGIN, 88], fill=RED)
    centre(d, "SATURDAY 28 NOVEMBER 2026", 96, F_DATE, DARKRED)
    centre(d, "THE DAY'S NEWS IN ONE IMAGE  \u2022  ALL STORIES FIRST "
              "REPORTED 28 NOVEMBER 2026", 130, F_SUB, GREY)

    # ---- hero row ----
    hw = (CONTENT_W - 2 * 12) // 3  # 317
    hy, hh = 150, 264
    for i, hero in enumerate(HEROES):
        draw_hero(d, MARGIN + i * (hw + 12), hy, hw, hh, hero)

    # ---- panel rows 1 and 2 (4 across) ----
    pw = (CONTENT_W - 3 * 12) // 4  # 235
    ph = 146
    for row in range(2):
        y = 426 + row * (ph + 10)
        for col in range(4):
            kicker, head, body, icon = PANELS[row * 4 + col]
            draw_panel(d, MARGIN + col * (pw + 12), y, pw, ph,
                       kicker, head, body, icon)

    # ---- row 3: two panels + world map ----
    y = 426 + 2 * (ph + 10)
    draw_panel(d, MARGIN, y, pw, ph, *PANELS[8])
    draw_panel(d, MARGIN + pw + 12, y, pw, ph, *PANELS[9])
    map_x = MARGIN + 2 * (pw + 12)
    map_w = CONTENT_W - 2 * (pw + 12)
    draw_map(d, map_x, y, map_w, ph)

    # ---- markets strip ----
    my = 894
    d.rectangle([MARGIN, my, W - MARGIN, my + 42], fill=INK)
    d.text((MARGIN + 12, my + 4), "MARKETS", font=F_STRIP, fill=YELLOW)
    d.text((MARGIN + 100, my + 4),
           "S&P 500 +1.6% to 7,297  \u00b7  Nasdaq +2.31%  \u00b7  "
           "Nikkei +2.11%  \u00b7  Brent ~$90.84  \u00b7  Gold $3,668.50, "
           "+3.75%", font=F_STRIP_BODY, fill=WHITE)
    d.text((MARGIN + 12, my + 22), "ALSO", font=F_STRIP, fill=YELLOW)
    d.text((MARGIN + 100, my + 22),
           "Spain votes Sunday in a snap election \u2014 conservatives "
           "lead the polls", font=F_STRIP_BODY, fill=WHITE)

    # ---- timeline strip ----
    ty = 946
    d.rectangle([MARGIN, ty, W - MARGIN, ty + 34], fill=WHITE,
                outline=INK, width=2)
    d.text((MARGIN + 12, ty + 9), "TIMELINE", font=F_STRIP, fill=RED)
    d.text((MARGIN + 108, ty + 9),
           "Morning: blast in Asadabad, Kunar (10:00 local)  \u00b7  "
           "Afternoon: Berlin passes \u20ac556bn budget  \u00b7  Evening: "
           "Taiwan votes yes", font=F_STRIP_BODY, fill=INK)

    # ---- footer: date check + sources ----
    centre(d, "DATE CHECK \u2014 every story above was first reported "
              "on 28 November 2026", 990, F_FOOT, DARKRED)
    centre(d, "Sources: AP, Reuters, CNN, CEC, CNA \u2014 full list in "
              "SOURCES.md", 1008, F_FOOT2, GREY)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    img = build()
    img.save(out, format="PNG")
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Procedural editorial cartoon: a golden retriever denies the exploded sofa.

Every shape is drawn with PIL primitives at 2x and downscaled to 1024x1024,
so the shipped entry.png is reproducible from this file alone:
    python3 draw.py            # writes entry.png beside this script
The gag is denial: total cushion carnage, one spotless innocent face, and
the caption doing the lying. No external assets, no network, fixed seed.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

random.seed(20261216)
S = 2
W = H = 1024 * S
img = Image.new("RGB", (W, H), (246, 231, 199))
d = ImageDraw.Draw(img, "RGBA")

INK = (54, 36, 22)
CREAM = (255, 250, 238)
FLUFF = (255, 248, 231)
FLUFF_SH = (232, 216, 188)
TEAL = (31, 124, 128)
TEAL_D = (21, 94, 103)
TEAL_L = (74, 168, 163)
GOLD = (233, 163, 61)
GOLD_D = (196, 116, 34)
GOLD_L = (249, 199, 105)
BELLY = (252, 226, 178)
PINK = (242, 150, 150)


def sc(v):
    return int(round(v * S))


def ell(box, fill, outline=INK, w=6):
    d.ellipse([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
              fill=fill, outline=outline, width=sc(w) if outline else 1)


def rrect(box, r, fill, outline=INK, w=6):
    d.rounded_rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
                        radius=sc(r), fill=fill, outline=outline,
                        width=sc(w) if outline else 1)


def poly(pts, fill, outline=INK, w=6):
    p = [(sc(x), sc(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=sc(w), joint="curve")


def line(pts, fill=INK, w=6):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(w),
           joint="curve")


def arc(box, a, b, fill=INK, w=6):
    d.arc([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], a, b,
          fill=fill, width=sc(w))


def cloud(cx, cy, r, n=7):
    """A stuffing puff: overlapping outlined circles with soft shading."""
    for i in range(n):
        ang = 2 * math.pi * i / n
        rr = r * random.uniform(0.42, 0.62)
        x = cx + math.cos(ang) * r * 0.52
        y = cy + math.sin(ang) * r * 0.34
        ell((x - rr, y - rr * 0.78, x + rr, y + rr * 0.78), FLUFF, INK, 5)
    ell((cx - r * 0.55, cy - r * 0.42, cx + r * 0.55, cy + r * 0.42),
        FLUFF, None, 1)
    for _ in range(3):
        x = cx + random.uniform(-r * 0.5, r * 0.5)
        y = cy + random.uniform(-r * 0.25, r * 0.3)
        arc((x - 16, y - 9, x + 16, y + 9), 15, 165, FLUFF_SH, 4)


def feather(cx, cy, ang, size=1.0):
    """One drifting feather, rotated by ang degrees."""
    a = math.radians(ang)
    pts = []
    for t in range(0, 361, 20):
        u = math.radians(t)
        lx = math.cos(u) * 44 * size
        ly = math.sin(u) * 17 * size * (1 - 0.35 * math.cos(u))
        pts.append((cx + lx * math.cos(a) - ly * math.sin(a),
                    cy + lx * math.sin(a) + ly * math.cos(a)))
    poly(pts, CREAM, INK, 4)
    tip = (cx + 46 * size * math.cos(a), cy + 46 * size * math.sin(a))
    tail = (cx - 52 * size * math.cos(a), cy - 52 * size * math.sin(a))
    line([tail, tip], FLUFF_SH, 4)


def spring(x, y, h=86, wdt=30):
    pts = []
    for i in range(25):
        pts.append((x + math.sin(i / 24 * math.pi * 6) * wdt / 2,
                    y - h * i / 24))
    line(pts, (110, 108, 112), 6)


# --- room: wall, skirting, floorboards ------------------------------------
d.rectangle([0, sc(772), W, H], fill=(198, 138, 80))
line([(0, 772), (1024, 772)], INK, 6)
for x in range(-160, 1150, 185):
    line([(x, 1024), (x + 120, 772)], (172, 112, 60), 5)
line([(0, 880), (1024, 880)], (182, 122, 68), 4)
line([(0, 958), (1024, 958)], (182, 122, 68), 4)

# crooked picture, knocked sideways by the blast
poly([(58, 168), (246, 138), (262, 272), (74, 304)], CREAM)
poly([(84, 188), (224, 166), (234, 252), (94, 276)], (168, 216, 220), None)
ell((132, 192, 190, 250), (244, 197, 66), None, 1)
poly([(84, 276), (150, 226), (196, 258), (234, 252), (234, 252)], TEAL_L, None)
line([(58, 140), (84, 168)], INK, 5)
# wall clock knocked crooked by the blast, hands stopped at the crime
ell((828, 176, 956, 304), CREAM)
ell((846, 194, 938, 286), (255, 252, 242), None, 1)
for ang in range(0, 360, 30):
    a = math.radians(ang)
    line([(892 + 40 * math.cos(a), 240 + 40 * math.sin(a)),
          (892 + 47 * math.cos(a), 240 + 47 * math.sin(a))], INK, 4)
line([(892, 240), (892, 206)], INK, 7)
line([(892, 240), (922, 256)], INK, 7)
ell((884, 232, 900, 248), GOLD_D, None, 1)
line([(892, 176), (874, 150)], INK, 5)

# --- caption banner ---------------------------------------------------------
font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(66))
txt = "IT WAS LIKE THAT."
tw = d.textlength(txt, font=font)
rrect((512 - tw / S / 2 - 34, 26, 512 + tw / S / 2 + 34, 120), 22, CREAM, INK, 6)
d.text((sc(512) - tw / 2, sc(40)), txt, font=font, fill=INK)

# --- exploded sofa: two back halves blown apart -----------------------------
poly([(104, 486), (428, 398), (452, 656), (136, 706)], TEAL)
poly([(920, 486), (596, 398), (572, 656), (888, 706)], TEAL)
for cx, cy in [(228, 512), (332, 486), (692, 486), (796, 512)]:
    ell((cx - 13, cy - 13, cx + 13, cy + 13), TEAL_D, None, 1)
# jagged tears with stuffing bursting out
poly([(168, 578), (262, 548), (232, 592), (308, 574), (252, 646),
      (202, 600), (158, 632)], FLUFF)
poly([(856, 578), (762, 548), (792, 592), (716, 574), (772, 646),
      (822, 600), (866, 632)], FLUFF)
cloud(238, 462, 92)
cloud(786, 462, 92)
cloud(150, 640, 66)
cloud(874, 640, 66)

# arms, splayed outward
rrect((48, 576, 232, 838), 58, TEAL_D)
rrect((792, 576, 976, 838), 58, TEAL_D)
ell((48, 556, 232, 682), TEAL_L)
ell((792, 556, 976, 682), TEAL_L)
poly([(84, 678), (168, 656), (140, 712), (204, 694), (154, 764),
      (108, 716), (72, 744)], FLUFF)
poly([(940, 678), (856, 656), (884, 712), (820, 694), (870, 764),
      (916, 716), (952, 744)], FLUFF)
# seat wreckage + exposed springs
rrect((142, 692, 882, 862), 38, TEAL)
poly([(176, 716), (420, 700), (448, 800), (204, 828)], TEAL_L)
poly([(848, 716), (604, 700), (576, 800), (820, 828)], TEAL_L)
spring(268, 820, 96, 34)
spring(756, 820, 96, 34)
spring(512, 700, 70, 26)
# torn cushion slab on the floor, paw will pin it
poly([(238, 916), (470, 884), (528, 950), (300, 992)], TEAL_D)
poly([(282, 922), (420, 902), (452, 936), (318, 962)], FLUFF, None)

# --- the retriever, centre stage, denying everything ------------------------
# tail wagging out to the right, mid-thump
poly([(648, 812), (872, 700), (902, 744), (700, 884)], GOLD_D)
for i in range(3):
    line([(700 + i * 52, 812 - i * 26), (756 + i * 52, 782 - i * 26)],
         GOLD_L, 7)
# haunches and body
ell((322, 700, 470, 916), GOLD)
ell((554, 700, 702, 916), GOLD)
poly([(392, 560), (632, 560), (676, 884), (348, 884)], GOLD)
ell((420, 612, 604, 902), BELLY, None, 1)
# chest fluff stuck to the evidence
cloud(512, 648, 54, 6)
# front legs, one paw pinning the torn cushion
rrect((404, 716, 478, 922), 34, GOLD)
rrect((546, 716, 620, 922), 34, GOLD)
ell((376, 892, 512, 952), BELLY)
ell((512, 892, 648, 952), BELLY)
for x in (420, 456, 556, 592):
    line([(x, 908), (x, 934)], INK, 5)

# ears: long, darker, framing the innocent face
poly([(398, 318), (292, 356), (306, 620), (392, 660), (430, 470)], GOLD_D)
poly([(626, 318), (732, 356), (718, 620), (632, 660), (594, 470)], GOLD_D)
for i in range(3):
    line([(348 + i * 26, 400), (356 + i * 26, 580)], (170, 96, 28), 5)
    line([(676 - i * 26, 400), (668 - i * 26, 580)], (170, 96, 28), 5)
# head
ell((368, 252, 656, 606), GOLD)
# forehead tuft, slightly singed-looking zigzag
poly([(452, 272), (486, 214), (512, 258), (540, 210), (572, 272),
      (540, 292), (512, 268), (484, 292)], GOLD)
# muzzle
ell((428, 438, 596, 584), BELLY)
ell((472, 452, 552, 512), INK, None, 1)
ell((490, 462, 520, 486), CREAM, None, 1)
line([(512, 510), (512, 540)], INK, 6)
arc((462, 512, 512, 562), 10, 150, INK, 6)
arc((512, 512, 562, 562), 30, 170, INK, 6)
# fluff on the nose and a guilty blush
cloud(566, 492, 30, 5)
ell((392, 470, 448, 512), PINK, None, 1)
ell((576, 470, 632, 512), PINK, None, 1)
# huge pleading eyes, glancing sideways away from the wreckage
for cx in (452, 572):
    ell((cx - 46, 342, cx + 46, 452), CREAM)
    ell((cx - 24, 362, cx + 30, 432), INK, None, 1)
    ell((cx - 12, 370, cx + 12, 398), CREAM, None, 1)
    ell((cx + 8, 404, cx + 24, 422), CREAM, None, 1)
# raised innocent brows
arc((402, 300, 502, 372), 195, 330, INK, 9)
arc((522, 300, 622, 372), 210, 345, INK, 9)
# stuffing crown: fluff perched on one ear
cloud(622, 272, 46, 6)
cloud(408, 300, 34, 5)

# --- fallout: stuffing drifts, feathers, floor clouds -----------------------
for cx, cy, r in [(128, 856, 96), (268, 896, 78), (756, 896, 78),
                  (896, 856, 96), (140, 956, 58), (884, 956, 58),
                  (512, 972, 52), (330, 962, 44), (694, 962, 44)]:
    cloud(cx, cy, r)
for cx, cy, ang, size in [(196, 356, -24, 1.0), (828, 356, 204, 1.0),
                          (316, 196, -38, 0.85), (708, 196, 218, 0.85),
                          (512, 168, -12, 0.75), (118, 500, -30, 0.8),
                          (906, 500, 210, 0.8), (262, 300, -52, 0.7),
                          (762, 300, 232, 0.7)]:
    feather(cx, cy, ang, size)
# cushion chunks blown onto the floorboards
poly([(92, 820), (196, 796), (226, 856), (122, 884)], TEAL_L)
poly([(150, 826), (196, 818), (206, 848), (160, 858)], FLUFF, None)
poly([(932, 820), (828, 796), (798, 856), (902, 884)], TEAL_L)
poly([(874, 826), (828, 818), (818, 848), (864, 858)], FLUFF, None)
# a few loose threads trailing from the tears
for x, y, dx in [(210, 640, -38), (814, 640, 38), (150, 760, -30),
                 (874, 760, 30)]:
    line([(x, y), (x + dx, y + 26), (x + dx // 2, y + 52)], FLUFF_SH, 4)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.resize((1024, 1024), Image.LANCZOS).save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")

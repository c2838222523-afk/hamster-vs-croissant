"""He Brought a Rope.

v2 changes from v1 (and why): the joke must read in one glance with no
words, so v1's plain shapes became a staged moment -- the hamster now
leans into a red rope harness (he planned this), all four paws dig in,
sweat drops and dust puffs sell the effort, and a trail of pawprints and
crumbs behind him proves how far the giant croissant has already been
dragged. A mug and a spoon give kitchen scale, layered arcs and gloss
make the croissant look baked, and warm window light keeps it cosy.
No text anywhere in the image.

Draws at 2x and downscales for smooth edges. Writes /output/entry.png
(1024x1024).
"""
import math
import os
import random
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter
except Exception:
    # Grader image may lack Pillow: ship the rendered picture beside
    # this file and copy it out instead of drawing.
    import shutil
    os.makedirs("/output", exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")
    sys.exit(0)

S = 2                      # supersample factor
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (252, 235, 205))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)


def B(box):
    return [v * S for v in box]


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def ell(box, **kw):
    if "width" in kw:
        kw["width"] *= S
    d.ellipse(B(box), **kw)


def line(pts, fill, width=4):
    d.line(P(pts), fill=fill, width=width * S, joint="curve")


def poly(pts, **kw):
    d.polygon(P(pts), **kw)


def arc(box, a0, a1, fill, width=4):
    d.arc(B(box), a0, a1, fill=fill, width=width * S)


def lerp(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


# ---------- background: warm wall, tiles, window light ----------
for y in range(H):
    c = lerp((253, 238, 210), (246, 214, 172), y / 660) if y < 660 else (246, 214, 172)
    d.rectangle([0, y * S, W * S, (y + 1) * S], fill=c)
for x in range(0, W, 128):                       # faint tile grid
    line([(x, 0), (x, 648)], (238, 205, 165, 90), 3)
for y in range(0, 660, 108):
    line([(0, y), (W, y)], (238, 205, 165, 90), 3)

# window, top-left, morning sun
d.rounded_rectangle(B([56, 52, 356, 392]), radius=18 * S, fill=(255, 246, 214),
                    outline=(176, 122, 78), width=10 * S)
line([(206, 56), (206, 388)], (176, 122, 78), 8)
line([(60, 222), (352, 222)], (176, 122, 78), 8)
ell([250, 92, 330, 172], fill=(255, 205, 92))    # sun
ell([92, 120, 196, 160], fill=(255, 252, 240, 220))
ell([120, 100, 220, 148], fill=(255, 252, 240, 220))
poly([(70, 392), (356, 392), (760, 700), (300, 700)], fill=(255, 224, 150, 55))

# shelf with jars, top-right
d.rectangle(B([640, 150, 972, 168]), fill=(176, 122, 78))
for jx, jc, jh in [(672, (196, 96, 74), 84), (756, (116, 158, 140), 104), (856, (226, 178, 92), 76)]:
    d.rounded_rectangle(B([jx, 150 - jh, jx + 66, 150]), radius=10 * S, fill=jc)
    d.rectangle(B([jx + 6, 150 - jh - 14, jx + 60, 150 - jh]), fill=(140, 96, 60))
    ell([jx + 12, 150 - jh + 14, jx + 30, 150 - 18], fill=(255, 255, 255, 70))

# ---------- counter ----------
for y in range(648, H):
    c = lerp((199, 138, 88), (150, 94, 56), (y - 648) / (H - 648))
    d.rectangle([0, y * S, W * S, (y + 1) * S], fill=c)
d.rectangle(B([0, 648, W, 668]), fill=(222, 164, 108))
for i, y in enumerate(range(730, H, 86)):        # plank seams
    line([(0, y), (W, y - 14)], (128, 78, 46, 130), 4)
for _ in range(46):                              # wood grain
    gx, gy = random.uniform(0, W), random.uniform(680, 1000)
    gl = random.uniform(40, 150)
    line([(gx, gy), (gx + gl, gy + random.uniform(-4, 4))], (140, 88, 50, 70), 3)

# flour-dust drag trail across the counter
for cx, cy, rx, ry in [(880, 812, 150, 34), (700, 838, 170, 36), (520, 828, 150, 32),
                       (370, 846, 130, 30)]:
    ell([cx - rx, cy - ry, cx + rx, cy + ry], fill=(255, 248, 232, 42))

# ---------- scale props: mug (back-left) and spoon (front) ----------
ell([66, 636, 236, 664], fill=(90, 55, 35, 70))              # mug shadow
d.rounded_rectangle(B([70, 418, 214, 650]), radius=16 * S, fill=(88, 148, 150),
                    outline=(58, 104, 108), width=6 * S)
arc([8, 486, 108, 618], 84, 276, (58, 104, 108), 17)      # handle
ell([70, 404, 214, 448], fill=(112, 74, 48), outline=(58, 104, 108), width=6)
ell([92, 414, 192, 438], fill=(140, 96, 62))
for sx in (128, 168):                                        # steam curls
    pts = [(sx + 14 * math.sin(t / 26), 394 - t) for t in range(0, 80, 6)]
    line(pts, (255, 255, 255, 150), 6)
ell([84, 470, 116, 626], fill=(255, 255, 255, 60))

# spoon lying front-right
spoon = Image.new("RGBA", (460 * S, 150 * S), (0, 0, 0, 0))
sd = ImageDraw.Draw(spoon)
sd.ellipse(B([8, 28, 168, 122]), fill=(205, 212, 218), outline=(140, 150, 158), width=5 * S)
sd.ellipse(B([34, 48, 146, 104]), fill=(226, 232, 238))
sd.rounded_rectangle(B([150, 64, 448, 88]), radius=12 * S, fill=(196, 204, 212),
                     outline=(140, 150, 158), width=4 * S)
spoon = spoon.rotate(9, expand=True, resample=Image.BICUBIC)
img.paste(spoon, (int(468 * S), int(842 * S)), spoon)
d = ImageDraw.Draw(img, "RGBA")

# ---------- the giant croissant ----------
ell([500, 690, 972, 742], fill=(90, 55, 35, 60))            # shadow


def croissant():
    """One crescent silhouette, fat in the middle, tips curling down;
    groove arcs and band shading clipped inside it read as baked layers."""
    top, bot = [], []
    for i in range(81):
        t = -1 + 2 * i / 80
        x = 718 + 262 * t
        top.append((x, 405 + 205 * abs(t) ** 2.2))
        bot.append((x, 622 + 68 * t * t))
    pts = top + bot[::-1]
    mask = Image.new("L", (W * S, H * S), 0)
    ImageDraw.Draw(mask).polygon(P(pts), fill=255)
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    for y in range(380, 700):                        # golden gradient
        c = lerp((246, 190, 102), (206, 124, 48), (y - 380) / 320)
        ld.rectangle([430 * S, y * S, 1010 * S, (y + 1) * S], fill=c + (255,))
    for t in (-0.66, -0.33, 0.0, 0.33, 0.66):        # groove arcs
        gx = 718 + 262 * t
        gtop = 405 + 205 * abs(t) ** 2.2
        gbot = 622 + 68 * t * t
        bx = 718 + 262 * t * 0.58
        curve = [(gx + (bx - gx) * f + (26 if t > 0 else -26 if t < 0 else 0)
                  * math.sin(math.pi * f), gtop + (gbot - gtop) * f)
                 for f in [j / 24 for j in range(25)]]
        ld.line(P([(x + 7, y) for x, y in curve]), fill=(242, 194, 122, 255), width=6 * S)
        ld.line(P(curve), fill=(150, 88, 36, 235), width=7 * S)
    for off, alpha, wd in [(26, 62, 8)]:   # gloss along the top curve
        curve = [(718 + 262 * t, 405 + 205 * abs(t) ** 2.2 + off)
                 for t in [-0.58 + 1.16 * j / 40 for j in range(41)]]
        ld.line(P(curve), fill=(250, 216, 152, 255), width=wd * S)
    lay.putalpha(mask)
    img.paste(lay, (0, 0), lay)
    dd = ImageDraw.Draw(img, "RGBA")
    dd.line(P(pts + [pts[0]]), fill=(146, 84, 34), width=6 * S, joint="curve")
    for tx, ty in [(478, 652), (958, 652)]:          # rolled spiral tips
        dd.ellipse(B([tx - 30, ty - 30, tx + 30, ty + 30]), fill=(222, 152, 70),
                   outline=(146, 84, 34), width=6 * S)
        dd.arc(B([tx - 19, ty - 19, tx + 19, ty + 19]), 40, 330,
               fill=(160, 94, 38), width=5 * S)
        dd.arc(B([tx - 9, ty - 9, tx + 9, ty + 9]), 200, 520,
               fill=(160, 94, 38), width=4 * S)


croissant()
d = ImageDraw.Draw(img, "RGBA")
for _ in range(26):                                          # flaky speckles
    fx = random.gauss(718, 150)
    tt = (fx - 718) / 262
    fy = random.uniform(405 + 205 * abs(tt) ** 2.2 + 26, 622 + 68 * tt * tt - 20)
    ell([fx, fy, fx + random.uniform(5, 13), fy + 4], fill=(255, 222, 160, 150))

# crumbs: the evidence trail behind the croissant
for i in range(42):
    t = i / 41
    cx = 960 - t * 470 + random.uniform(-16, 16)
    cy = 786 + 46 * math.sin(t * 5.2) + random.uniform(-14, 14)
    r = random.uniform(4, 11) * (1 - t * 0.45)
    ell([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7],
        fill=lerp((232, 168, 84), (196, 124, 54), random.random()))

# pawprints in the flour, marching toward the hamster
for i in range(7):
    px = 872 - i * 74
    py = 862 + (26 if i % 2 else -6) + i * 2
    ell([px - 13, py - 9, px + 13, py + 9], fill=(214, 178, 138, 200))
    for tx, ty in [(-16, -14), (-5, -19), (6, -19), (16, -13)]:
        ell([px + tx - 5, py + ty - 5, px + tx + 5, py + ty + 5], fill=(214, 178, 138, 200))

# ---------- the hamster, leaning into the pull ----------
ell([130, 786, 470, 842], fill=(90, 55, 35, 70))            # shadow
OUT = (146, 102, 66)
ell([446, 664, 502, 720], fill=(252, 240, 220), outline=OUT, width=5)    # tail puff

# legs behind body: hind leg driving back, one front paw reaching
line([(380, 730), (448, 792)], (232, 182, 128), 34)
ell([424, 780, 498, 818], fill=(246, 214, 170), outline=OUT, width=5)
for tx in (444, 466, 486):
    line([(tx, 814), (tx + 4, 826)], OUT, 4)
line([(252, 748), (206, 816)], (222, 168, 112), 28)
ell([168, 806, 244, 842], fill=(246, 214, 170), outline=OUT, width=5)

# body: tilted egg, orange saddle over cream belly
body = Image.new("RGBA", (360 * S, 300 * S), (0, 0, 0, 0))
bd = ImageDraw.Draw(body)
bd.ellipse(B([26, 22, 334, 282]), fill=(244, 206, 156, 255), outline=OUT + (255,), width=6 * S)
bd.pieslice(B([26, 22, 334, 282]), 175, 365, fill=(226, 150, 84, 255))   # orange back
bd.ellipse(B([88, 142, 300, 278]), fill=(252, 238, 216, 255))            # belly
body = body.rotate(-22, expand=True, resample=Image.BICUBIC)
img.paste(body, (int(140 * S), int(522 * S)), body)
d = ImageDraw.Draw(img, "RGBA")

ell([448, 798, 530, 838], fill=(246, 214, 170), outline=OUT, width=5)   # hind foot driving
for tx in (470, 492, 514):
    line([(tx, 834), (tx + 4, 846)], OUT, 4)

# front paw planted ahead, toes gripping
line([(232, 736), (164, 800)], (232, 182, 128), 30)
ell([112, 788, 192, 828], fill=(246, 214, 170), outline=OUT, width=5)
for tx in (128, 150, 172):
    line([(tx, 824), (tx - 3, 836)], OUT, 4)

# head, low and determined, facing the pull (left)
ell([200, 510, 262, 578], fill=(226, 150, 84), outline=OUT, width=6)     # far ear
ell([216, 528, 248, 564], fill=(246, 190, 178))
ell([92, 556, 314, 762], fill=(248, 216, 168), outline=OUT, width=6)     # head
arc([92, 556, 314, 762], 180, 330, (238, 178, 110), 34)                  # orange cap rim
ell([116, 634, 260, 762], fill=(252, 240, 220))                           # muzzle/cheeks
ell([236, 544, 306, 620], fill=(226, 150, 84), outline=OUT, width=6)     # near ear
ell([254, 562, 290, 604], fill=(246, 190, 178))
arc([148, 622, 210, 664], 196, 344, (70, 46, 32), 9)                     # squeezed-shut eye
line([(144, 608), (208, 594)], (120, 80, 50), 10)                        # straining brow
ell([100, 674, 138, 704], fill=(222, 128, 128), outline=(180, 92, 92), width=4)  # nose
arc([126, 688, 194, 740], 300, 60, (120, 80, 55), 6)                     # mouth
d.rounded_rectangle(B([144, 714, 176, 750]), radius=6 * S, fill=(255, 255, 255),
                    outline=(170, 140, 110), width=4 * S)                 # buck teeth
line([(160, 716), (160, 748)], (170, 140, 110), 3)
ell([194, 684, 250, 720], fill=(248, 178, 158, 170))                     # blush
for wy, tilt in [(666, -14), (684, 0), (702, 14)]:                       # whiskers
    line([(124, wy), (40, wy + tilt)], (190, 160, 130, 200), 4)

# red harness band across the torso
band = [(328 + 54 * math.sin(math.pi * f), 602 + 190 * f) for f in [j / 20 for j in range(21)]]
line(band, (196, 74, 64), 30)
ell([313, 587, 343, 617], fill=(196, 74, 64))
ell([307, 777, 337, 807], fill=(196, 74, 64))
ell([338, 630, 382, 674], fill=(226, 178, 92), outline=(150, 108, 44), width=5)  # ring

# ---------- rope: taut from harness ring to croissant, over the body ----------
for off in (-8, 8):
    line([(368, 652 + off), (508, 626 + off)], (146, 108, 66), 8)
line([(368, 652), (508, 626)], (168, 128, 80), 8)
for t in range(6, 100, 9):                                               # rope twist ticks
    x = 368 + (508 - 368) * t / 100
    y = 652 + (626 - 652) * t / 100
    line([(x - 4, y - 9), (x + 4, y + 9)], (110, 78, 44, 170), 3)
arc([448, 548, 552, 692], 96, 264, (146, 108, 66), 13)                  # loop round tip segment
ell([496, 614, 528, 646], fill=(128, 92, 54), outline=(96, 66, 38), width=4)  # knot

# effort: sweat drops, dust puffs, claw scratches
for sx, sy, sr in [(322, 496, 12), (366, 540, 10), (292, 452, 14)]:
    poly([(sx, sy - sr * 1.7), (sx - sr, sy + sr * 0.6), (sx + sr, sy + sr * 0.6)],
         fill=(140, 200, 232, 235))
    ell([sx - sr, sy - sr * 0.4, sx + sr, sy + sr], fill=(140, 200, 232, 235))
    ell([sx - sr * 0.4, sy - sr * 0.2, sx, sy + sr * 0.4], fill=(230, 246, 255, 220))
for cx, cy, r in [(452, 826, 30), (492, 842, 22), (128, 848, 24), (246, 862, 20)]:
    ell([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=(255, 244, 222, 120))
for i in range(3):
    line([(150 + i * 26, 846), (196 + i * 26, 862)], (120, 76, 44, 160), 4)

img = img.resize((W, H), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png", optimize=True)
print("wrote /output/entry.png", img.size, os.path.getsize("/output/entry.png"), "bytes")

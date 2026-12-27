"""Paints the critters.
  fox_cub, weasel, firefly, cloud_sheep, mini_dragon, gingerbread_bear, marshmallow_bunny, moon_moth, candy_turtle, plush_kitten
                       -> hand-made models, see CritterModels.java (same boxes, same texOffs)
Each gets a normal texture and a *_creepy texture (same layout, drained colours, wrong eyes).
Usage: python3 tools/make_critter_textures.py src/main/resources   (needs Pillow)"""
import random
import sys

from PIL import Image

OUT = sys.argv[1] + "/assets/cutecritters/textures/entity/"


def clamp(v):
    return max(0, min(255, int(v)))


def box(u, v, w, h, d):
    """UV rectangles (x0, y0, x1, y1), end exclusive, of a vanilla box texOffs(u, v).addBox(w, h, d)."""
    return {
        "top": (u + d, v, u + d + w, v + d),
        "bottom": (u + d + w, v, u + d + 2 * w, v + d),
        "right": (u, v + d, u + d, v + d + h),
        "front": (u + d, v + d, u + d + w, v + d + h),
        "left": (u + d + w, v + d, u + 2 * d + w, v + d + h),
        "back": (u + 2 * d + w, v + d, u + 2 * d + 2 * w, v + d + h),
    }


def new(w=64, h=32):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def px(im, x, y, c):
    im.putpixel((x, y), tuple(c) + (255,))


def fill(im, rect, c, rnd=None, spread=4):
    for y in range(rect[1], rect[3]):
        for x in range(rect[0], rect[2]):
            d = rnd.randint(-spread, spread) if rnd else 0
            px(im, x, y, (clamp(c[0] + d), clamp(c[1] + d), clamp(c[2] + d)))


def paint_all(im, faces, c, rnd=None, spread=4):
    for rect in faces.values():
        fill(im, rect, c, rnd, spread)


def grade(im, sat, dark):
    p = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = p[x, y]
            if a == 0:
                continue
            lum = r * 0.3 + g * 0.59 + b * 0.11
            r, g, b = lum + (r - lum) * sat, lum + (g - lum) * sat, lum + (b - lum) * sat
            p[x, y] = (clamp(r * dark), clamp(g * dark), clamp(b * dark), a)


def eye(im, x, y, creepy, normal, wrong, h_normal=2, h_creepy=3):
    """A vertical eye. Normal: small and friendly. Wrong: taller and a different colour."""
    h = h_creepy if creepy else h_normal
    c = wrong if creepy else normal
    for i in range(h):
        px(im, x, y + i, c)


def save(im, name, creepy):
    im.save(OUT + name + ("_creepy" if creepy else "") + ".png")


# ------------------------------------------------------------------ fox cub, weasel, firefly (hand-made models, 64x32)

def shade(im, faces, top=14, bottom=-14, side=-3):
    """Volume: lighter tops, darker undersides, a soft gradient down the flanks."""
    for name, r in faces.items():
        for y in range(r[1], r[3]):
            for x in range(r[0], r[2]):
                p = im.getpixel((x, y))
                if p[3] == 0:
                    continue
                if name == "top":
                    d = top
                elif name == "bottom":
                    d = bottom
                else:
                    t = (y - r[1]) / max(1, r[3] - r[1] - 1)
                    d = side + int(8 * (0.5 - t))
                im.putpixel((x, y), (clamp(p[0] + d), clamp(p[1] + d), clamp(p[2] + d), 255))


def tip(im, part, rows, c, sides=("right", "front", "left", "back")):
    for side in sides:
        r = part[side]
        fill(im, (r[0], r[3] - rows, r[2], r[3]), c)


def fox(creepy):
    im, rnd = new(), random.Random(11)
    P = dict(body=box(0, 0, 5, 5, 8), head=box(26, 0, 6, 5, 5), snout=box(48, 0, 3, 2, 3), ear=box(0, 14, 2, 3, 1),
             leg=box(8, 14, 2, 4, 2), tail=box(18, 14, 4, 4, 5), tip=box(36, 14, 4, 4, 2))
    orange, deep, cream, dark = (238, 138, 62), (206, 110, 44), (255, 246, 230), (70, 40, 28)
    for k in ("body", "head", "ear", "leg", "tail"):
        paint_all(im, P[k], orange, rnd, 4)
    paint_all(im, P["snout"], cream, rnd, 3)
    paint_all(im, P["tip"], cream, rnd, 3)
    fill(im, P["body"]["top"], deep, rnd, 3)                         # saddle
    fill(im, P["tail"]["top"], deep, rnd, 3)
    fill(im, P["tail"]["bottom"], cream, rnd, 3)
    fill(im, P["body"]["bottom"], cream, rnd, 3)
    for side in ("right", "left"):                                    # pale belly line
        r = P["body"][side]
        fill(im, (r[0], r[3] - 2, r[2], r[3]), cream, rnd, 3)
    bf = P["body"]["front"]
    fill(im, (bf[0] + 1, bf[1] + 2, bf[2] - 1, bf[3]), cream, rnd, 3)  # chest bib
    for k in ("body", "head", "tail", "tip", "snout", "leg", "ear"):
        shade(im, P[k])
    tip(im, P["leg"], 2, dark)                                       # socks
    fill(im, P["leg"]["bottom"], dark)
    for side in ("right", "front", "left", "back"):                  # black-tipped ears, pink inside
        r = P["ear"][side]
        fill(im, (r[0], r[1], r[2], r[1] + 1), dark)
    fill(im, P["ear"]["top"], dark)
    ef = P["ear"]["front"]
    fill(im, (ef[0], ef[1] + 1, ef[2], ef[3]), (255, 176, 168))
    f = P["head"]["front"]
    fill(im, (f[0], f[1] + 3, f[0] + 2, f[3]), cream, rnd, 3)        # cheek fluff
    fill(im, (f[2] - 2, f[1] + 3, f[2], f[3]), cream, rnd, 3)
    for side in ("right", "left"):
        r = P["head"][side]
        fill(im, (r[0] + 1, r[1] + 3, r[2], r[3]), cream, rnd, 3)
    sf = P["snout"]["front"]
    px(im, sf[0] + 1, sf[1], (36, 22, 28))                           # nose
    px(im, sf[0] + 1, sf[1] + 1, (150, 80, 70))                      # mouth line
    if creepy:
        grade(im, 0.4, 0.55)
    eye(im, f[0] + 1, f[1] + 2, creepy, (40, 25, 40), (0, 0, 0), 2, 3)
    eye(im, f[0] + 4, f[1] + 2, creepy, (40, 25, 40), (0, 0, 0), 2, 3)
    if not creepy:
        px(im, f[0] + 1, f[1] + 2, (255, 255, 255))                  # sparkle
        px(im, f[0] + 4, f[1] + 2, (255, 255, 255))
    else:
        for x in range(sf[0], sf[2]):
            px(im, x, sf[3] - 1, (0, 0, 0))
        for x in range(f[0], f[2]):
            px(im, x, f[3] - 1, (0, 0, 0))                           # a mouth that is too wide
    return im


def weasel(creepy):
    im, rnd = new(), random.Random(12)
    P = dict(body=box(0, 0, 4, 4, 11), head=box(30, 0, 4, 4, 4), snout=box(46, 0, 2, 2, 2), ear=box(54, 0, 2, 2, 1),
             leg=box(0, 16, 2, 3, 2), tail=box(10, 16, 2, 2, 6), tip=box(26, 16, 2, 2, 2))
    tan, deep, cream, dark = (176, 128, 86), (138, 96, 62), (246, 232, 208), (50, 34, 28)
    for k in ("body", "head", "ear", "leg", "tail"):
        paint_all(im, P[k], tan, rnd, 4)
    paint_all(im, P["snout"], cream, rnd, 3)
    paint_all(im, P["tip"], dark, rnd, 2)
    fill(im, P["body"]["top"], deep, rnd, 3)
    fill(im, P["tail"]["top"], deep, rnd, 3)
    fill(im, P["body"]["bottom"], cream, rnd, 3)
    for side in ("right", "left"):
        r = P["body"][side]
        fill(im, (r[0], r[3] - 2, r[2], r[3]), cream, rnd, 3)      # white tummy line
    bf = P["body"]["front"]
    fill(im, (bf[0] + 1, bf[1] + 2, bf[2] - 1, bf[3]), cream, rnd, 3)
    for k in ("body", "head", "tail", "tip", "snout", "leg", "ear"):
        shade(im, P[k])
    tip(im, P["leg"], 1, cream)                                      # little white socks
    f = P["head"]["front"]
    fill(im, (f[0], f[1] + 2, f[2], f[3]), cream, rnd, 3)            # pale lower face
    for side in ("right", "left"):
        r = P["head"][side]
        fill(im, (r[0], r[1] + 2, r[2], r[3]), cream, rnd, 3)
    ef = P["ear"]["front"]
    fill(im, ef, (255, 196, 188))
    sf = P["snout"]["front"]
    px(im, sf[0], sf[1], (45, 28, 30))
    px(im, sf[0] + 1, sf[1], (45, 28, 30))
    if creepy:
        grade(im, 0.35, 0.55)
    eye(im, f[0], f[1] + 1, creepy, (25, 18, 14), (235, 235, 235), 2, 3)
    eye(im, f[0] + 3, f[1] + 1, creepy, (25, 18, 14), (235, 235, 235), 2, 3)
    if not creepy:
        px(im, f[0], f[1] + 1, (255, 255, 255))
        px(im, f[0] + 3, f[1] + 1, (255, 255, 255))
    return im


def firefly(creepy):
    im, rnd = new(), random.Random(15)
    P = dict(body=box(0, 0, 4, 3, 4), abdomen=box(16, 0, 5, 4, 6), head=box(38, 0, 3, 3, 3), ant=box(50, 0, 1, 3, 1),
             wing=box(0, 10, 3, 1, 7), leg=box(20, 10, 1, 3, 1), memb=box(24, 14, 4, 1, 7))
    shell, red, glow, pale = (66, 54, 42), (232, 104, 58), (236, 255, 110), (206, 224, 248)
    paint_all(im, P["body"], shell, rnd, 3)
    fill(im, P["body"]["top"], red, rnd, 3)                          # warm collar behind the head
    fill(im, P["body"]["front"], red, rnd, 3)
    px(im, P["body"]["top"][0] + 1, P["body"]["top"][1], shell)
    px(im, P["body"]["top"][0] + 2, P["body"]["top"][1], shell)
    paint_all(im, P["abdomen"], glow, rnd, 5)
    fill(im, P["abdomen"]["top"], shell, rnd, 3)
    for side in ("right", "front", "left", "back"):
        r = P["abdomen"][side]
        for x in range(r[0], r[2]):
            px(im, x, r[1], shell)                                   # dark upper rim
        for y in range(r[1] + 2, r[3], 2):
            for x in range(r[0], r[2]):
                c = im.getpixel((x, y))
                px(im, x, y, (clamp(c[0] - 38), clamp(c[1] - 30), clamp(c[2] - 20)))   # segment rings
    fill(im, P["abdomen"]["bottom"], (252, 255, 160), rnd, 3)        # the lantern
    paint_all(im, P["head"], (52, 46, 38), rnd, 3)
    paint_all(im, P["ant"], (46, 40, 34), rnd, 2)
    fill(im, (P["ant"]["top"][0], P["ant"]["top"][1], P["ant"]["top"][2], P["ant"]["top"][3]), (200, 190, 120))
    paint_all(im, P["leg"], (40, 34, 28), rnd, 2)
    paint_all(im, P["wing"], shell, rnd, 3)
    for side in ("top", "bottom"):                                   # cream edge on the hard wing covers
        r = P["wing"][side]
        for y in range(r[1], r[3]):
            px(im, r[2] - 1 if side == "top" else r[0], y, (214, 190, 120))
    paint_all(im, P["memb"], pale, rnd, 3)
    for side in ("top", "bottom"):
        r = P["memb"][side]
        for y in range(r[1], r[3], 2):                               # veins
            for x in range(r[0], r[2]):
                c = im.getpixel((x, y))
                px(im, x, y, (clamp(c[0] - 34), clamp(c[1] - 28), clamp(c[2] - 10)))
    for k in ("body", "head"):
        shade(im, P[k], 10, -10, -2)
    f = P["head"]["front"]
    if creepy:
        grade(im, 0.35, 0.45)
    for ex in (f[0], f[0] + 2):                                      # big compound eyes
        eye(im, ex, f[1] + 1, creepy, (10, 8, 14), (0, 0, 0), 2, 2)
        if creepy:
            px(im, ex, f[1] + 1, (230, 30, 30))
        else:
            px(im, ex, f[1] + 1, (150, 160, 200))
    return im


# ------------------------------------------------------------------ helpers for the hand-made models

def border(im, rect, c):
    for x in range(rect[0], rect[2]):
        px(im, x, rect[1], c)
        px(im, x, rect[3] - 1, c)
    for y in range(rect[1], rect[3]):
        px(im, rect[0], y, c)
        px(im, rect[2] - 1, y, c)


def scatter(im, rect, rnd, c, n, size=2):
    w, h = rect[2] - rect[0], rect[3] - rect[1]
    if w < size or h < size:
        return
    for _ in range(n):
        x, y = rect[0] + rnd.randint(0, w - size), rect[1] + rnd.randint(0, h - size)
        for dx in range(size):
            for dy in range(size):
                px(im, x + dx, y + dy, (clamp(c[0] + rnd.randint(-4, 4)), clamp(c[1] + rnd.randint(-4, 4)), clamp(c[2] + rnd.randint(-2, 2))))


def eyes_big(im, f, xs, y, creepy, normal, wrong, hn=2, hc=3):
    for x in xs:
        eye(im, x, y, creepy, normal, wrong, hn, hc)


# ------------------------------------------------------------------ cloud sheep (128x64)

def sheep(creepy):
    im, rnd = new(128, 64), random.Random(13)
    white, puff, blue, face, pink, gold = (241, 245, 255), (221, 232, 255), (170, 205, 250), (206, 226, 255), (255, 190, 208), (255, 226, 140)
    P = dict(body=box(0, 0, 10, 8, 12), top=box(0, 22, 8, 3, 8), rear=box(34, 22, 6, 4, 6), head=box(46, 0, 6, 6, 6),
             tuft=box(72, 0, 4, 2, 4), ear=box(90, 0, 1, 3, 2), horn=box(98, 0, 2, 2, 2), snout=box(0, 34, 4, 3, 2),
             leg=box(14, 34, 3, 6, 3), tail=box(28, 34, 3, 3, 3))
    for k in ("body", "top", "rear", "tuft", "tail"):
        paint_all(im, P[k], white, rnd, 5)
        for rect in P[k].values():
            scatter(im, rect, rnd, puff, max(2, (rect[2] - rect[0]) * (rect[3] - rect[1]) // 14))
    fill(im, P["body"]["bottom"], (214, 228, 252), rnd, 4)
    paint_all(im, P["head"], face, rnd, 3)
    f = P["head"]["front"]
    fill(im, (f[0], f[1], f[2], f[1] + 1), white, rnd, 4)
    fill(im, P["head"]["top"], white, rnd, 5)
    paint_all(im, P["horn"], gold, rnd, 3)
    paint_all(im, P["ear"], face, rnd, 3)
    for side in ("front", "back"):
        fill(im, P["ear"][side], (255, 200, 215))
    paint_all(im, P["snout"], pink, rnd, 3)
    sf = P["snout"]["front"]
    px(im, sf[0] + 1, sf[1], (190, 100, 130))
    px(im, sf[0] + 2, sf[1], (190, 100, 130))
    paint_all(im, P["leg"], blue, rnd, 4)
    for side in ("right", "front", "left", "back"):
        r = P["leg"][side]
        fill(im, (r[0], r[3] - 1, r[2], r[3]), (120, 150, 215))
    fill(im, P["leg"]["bottom"], (120, 150, 215))
    if not creepy:
        px(im, f[0], f[1] + 4, (255, 165, 195))
        px(im, f[0] + 5, f[1] + 4, (255, 165, 195))
        px(im, f[0] + 2, f[1] + 5, (150, 90, 110))
        px(im, f[0] + 3, f[1] + 5, (150, 90, 110))
    if creepy:
        grade(im, 0.3, 0.5)
    eyes_big(im, f, (f[0] + 1, f[0] + 4), f[1] + 2, creepy, (40, 30, 55), (0, 0, 0))
    if creepy:
        px(im, f[0] + 1, f[1] + 2, (255, 255, 255))
        px(im, f[0] + 4, f[1] + 2, (255, 255, 255))
        for x in range(f[0], f[0] + 6):
            px(im, x, f[1] + 5, (0, 0, 0))
    return im


# ------------------------------------------------------------------ mini dragon (64x64)

def dragon(creepy):
    im, rnd = new(64, 64), random.Random(14)
    P = dict(body=box(0, 0, 6, 5, 9), head=box(32, 0, 5, 5, 5), snout=box(0, 16, 3, 2, 3), horn=box(14, 16, 1, 2, 1),
             spike=box(20, 16, 1, 2, 1), leg=box(26, 16, 2, 4, 2), tail1=box(36, 16, 3, 3, 5), tail2=box(0, 26, 2, 2, 5),
             tail3=box(16, 26, 1, 1, 4), wing=box(28, 26, 5, 1, 5))
    purple, light, deep, orange, flame, yellow = (160, 70, 200), (176, 90, 214), (112, 46, 150), (255, 178, 60), (255, 96, 40), (255, 214, 80)
    for k in ("body", "tail1", "tail2"):
        paint_all(im, P[k], purple, rnd, 5)
    paint_all(im, P["head"], light, rnd, 4)
    paint_all(im, P["snout"], light, rnd, 4)
    fill(im, P["body"]["bottom"], orange, rnd, 4)
    for y in range(P["body"]["bottom"][1], P["body"]["bottom"][3], 2):
        fill(im, (P["body"]["bottom"][0], y, P["body"]["bottom"][2], y + 1), (255, 200, 100))
    for side in ("right", "front", "left", "back"):
        r = P["body"][side]
        fill(im, (r[0], r[3] - 1, r[2], r[3]), (205, 120, 235))
    paint_all(im, P["spike"], yellow, rnd, 3)
    paint_all(im, P["horn"], (255, 235, 200), rnd, 3)
    paint_all(im, P["leg"], purple, rnd, 4)
    for side in ("right", "front", "left", "back"):
        r = P["leg"][side]
        fill(im, (r[0], r[3] - 1, r[2], r[3]), orange)
    fill(im, P["leg"]["bottom"], orange)
    paint_all(im, P["tail3"], flame, rnd, 6)
    fill(im, P["tail3"]["back"], yellow)
    paint_all(im, P["wing"], deep, rnd, 4)
    for side in ("top", "bottom"):
        r = P["wing"][side]
        fill(im, (r[0] + 1, r[1] + 1, r[2], r[3]), (205, 125, 245), rnd, 5)
        for i in range(r[0] + 1, r[2]):
            px(im, i, r[1] + 2 + (i % 2), deep)
    f = P["head"]["front"]
    px(im, f[0], f[1] + 3, (255, 150, 190))
    px(im, f[0] + 4, f[1] + 3, (255, 150, 190))
    sf = P["snout"]["front"]
    px(im, sf[0], sf[1], (120, 50, 110))
    px(im, sf[0] + 2, sf[1], (120, 50, 110))
    if creepy:
        grade(im, 0.4, 0.5)
    eyes_big(im, f, (f[0] + 1, f[0] + 3), f[1] + 1, creepy, (30, 20, 40), (225, 25, 25))
    return im


# ------------------------------------------------------------------ gingerbread bear (64x32)

def bear(creepy):
    im, rnd = new(64, 32), random.Random(21)
    P = dict(body=box(0, 0, 8, 7, 10), head=box(38, 0, 6, 6, 5), snout=box(0, 18, 3, 2, 2), ear=box(12, 18, 2, 2, 1),
             leg=box(20, 18, 3, 4, 3), tail=box(34, 18, 2, 2, 2))
    ginger, dark, icing, cream = (172, 106, 56), (128, 76, 38), (250, 246, 236), (250, 235, 205)
    for k in ("body", "head", "leg", "tail", "ear"):
        paint_all(im, P[k], ginger, rnd, 6)
        for rect in P[k].values():
            if rect[2] - rect[0] > 2 and rect[3] - rect[1] > 2:
                border(im, rect, dark)
    for side in ("right", "left"):                                    # icing zigzag along the flanks
        r = P["body"][side]
        for x in range(r[0] + 1, r[2] - 1):
            px(im, x, r[1] + 2 + (x % 2) * 2, icing)
    top = P["body"]["top"]
    for i, y in enumerate(range(top[1] + 1, top[3] - 1, 3)):         # gumdrop buttons down the back
        c = (210, 60, 70) if i % 2 == 0 else (70, 170, 90)
        cx = (top[0] + top[2]) // 2
        px(im, cx, y, c)
        px(im, cx - 1, y, c)
    for side in ("right", "front", "left", "back"):                   # icing cuffs on the paws
        r = P["leg"][side]
        fill(im, (r[0], r[3] - 1, r[2], r[3]), icing)
    fill(im, P["leg"]["bottom"], icing)
    fill(im, P["ear"]["front"], (214, 70, 90))
    paint_all(im, P["snout"], cream, rnd, 3)
    sf = P["snout"]["front"]
    px(im, sf[0] + 1, sf[1], (70, 38, 24))
    f = P["head"]["front"]
    px(im, f[0] + 1, f[1] + 4, icing)
    px(im, f[0] + 2, f[1] + 5, icing)
    px(im, f[0] + 3, f[1] + 5, icing)
    px(im, f[0] + 4, f[1] + 4, icing)
    if creepy:
        grade(im, 0.35, 0.5)
    eyes_big(im, f, (f[0] + 1, f[0] + 4), f[1] + 1, creepy, (50, 28, 20), (0, 0, 0))
    if creepy:
        for x in range(f[0], f[0] + 6):
            px(im, x, f[1] + 5, (0, 0, 0))
    return im


# ------------------------------------------------------------------ marshmallow bunny (64x32)

def bunny(creepy):
    im, rnd = new(64, 32), random.Random(22)
    P = dict(body=box(0, 0, 5, 5, 7), head=box(26, 0, 5, 4, 5), ear=box(0, 14, 2, 6, 1), fleg=box(14, 14, 2, 3, 2),
             hleg=box(24, 14, 2, 3, 4), tail=box(38, 14, 3, 3, 3))
    base, light, pink = (255, 238, 244), (255, 250, 252), (255, 178, 205)
    for k in ("body", "head", "ear", "fleg", "hleg", "tail"):
        paint_all(im, P[k], base, rnd, 4)
    for rect in P["body"].values():                                    # soft marshmallow grid
        for x in range(rect[0], rect[2]):
            for y in range(rect[1], rect[3]):
                if (x - rect[0]) % 3 == 0 or (y - rect[1]) % 3 == 0:
                    px(im, x, y, (light[0], light[1], light[2]))
    paint_all(im, P["tail"], light, rnd, 3)
    er = P["ear"]["front"]
    fill(im, (er[0], er[1] + 1, er[2], er[3]), pink, rnd, 4)
    er = P["ear"]["back"]
    fill(im, (er[0], er[1] + 1, er[2], er[3]), pink, rnd, 4)
    for k in ("fleg", "hleg"):
        for side in ("right", "front", "left", "back"):
            r = P[k][side]
            fill(im, (r[0], r[3] - 1, r[2], r[3]), pink)
        fill(im, P[k]["bottom"], pink)
    f = P["head"]["front"]
    px(im, f[0], f[1] + 2, (255, 190, 210))
    px(im, f[0] + 4, f[1] + 2, (255, 190, 210))
    px(im, f[0] + 2, f[1] + 2, (255, 110, 150))
    if creepy:
        grade(im, 0.3, 0.5)
    eyes_big(im, f, (f[0] + 1, f[0] + 3), f[1] + 1, creepy, (70, 45, 80), (0, 0, 0))
    if creepy:
        for x in range(f[0], f[0] + 5):
            px(im, x, f[1] + 3, (0, 0, 0))
    return im


# ------------------------------------------------------------------ moon moth (64x32)

def moth(creepy):
    im, rnd = new(64, 32), random.Random(23)
    P = dict(body=box(0, 0, 3, 3, 5), abdomen=box(0, 19, 2, 2, 4), head=box(18, 0, 3, 3, 3), ant=box(32, 0, 1, 3, 1),
             wing=box(0, 10, 8, 1, 7))
    fur, rim = (238, 232, 214), (150, 150, 225)
    for k in ("body", "head"):
        paint_all(im, P[k], fur, rnd, 6)
    paint_all(im, P["abdomen"], fur, rnd, 5)
    for side in ("right", "front", "left", "back"):
        r = P["abdomen"][side]
        for y in range(r[1], r[3], 2):
            fill(im, (r[0], y, r[2], y + 1), (205, 196, 175))
    paint_all(im, P["ant"], (205, 195, 170), rnd, 4)
    paint_all(im, P["wing"], rim, rnd, 3)
    for side in ("top", "bottom"):
        r = P["wing"][side]
        cx, cy = (r[0] + r[2]) / 2.0 - 0.5, (r[1] + r[3]) / 2.0 - 0.5
        for x in range(r[0], r[2]):
            for y in range(r[1], r[3]):
                edge = min(x - r[0], r[2] - 1 - x, y - r[1], r[3] - 1 - y)
                t = min(1.0, edge / 2.0)
                col = (clamp(rim[0] + (212 - rim[0]) * t + rnd.randint(-3, 3)), clamp(rim[1] + (216 - rim[1]) * t + rnd.randint(-3, 3)),
                       clamp(rim[2] + (252 - rim[2]) * t))
                px(im, x, y, col)
                d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                if d <= 2.6:
                    px(im, x, y, (255, 226, 120))
                if d <= 1.3:
                    px(im, x, y, (230, 40, 40) if creepy else (62, 52, 120))
        for _ in range(4):
            px(im, rnd.randint(r[0] + 1, r[2] - 2), rnd.randint(r[1] + 1, r[3] - 2), (255, 255, 255))
    f = P["head"]["front"]
    if creepy:
        grade(im, 0.35, 0.45)
    eye(im, f[0], f[1] + 1, creepy, (40, 30, 70), (230, 40, 40), 2, 2)
    eye(im, f[0] + 2, f[1] + 1, creepy, (40, 30, 70), (230, 40, 40), 2, 2)
    return im


# ------------------------------------------------------------------ candy turtle (64x64)

def turtle(creepy):
    im, rnd = new(64, 64), random.Random(24)
    P = dict(shell=box(0, 0, 9, 4, 10), top=box(0, 16, 6, 2, 7), belly=box(0, 26, 7, 1, 9), head=box(28, 16, 4, 3, 4),
             leg=box(46, 16, 2, 3, 2), tail=box(46, 22, 1, 1, 2))
    mint, white, red, skin = (140, 215, 170), (250, 250, 250), (226, 70, 92), (200, 230, 150)
    for rect in P["shell"].values():                                   # candy stripes
        for x in range(rect[0], rect[2]):
            for y in range(rect[1], rect[3]):
                px(im, x, y, white if ((x + y) // 2) % 3 == 0 else mint)
    paint_all(im, P["top"], red, rnd, 3)
    t = P["top"]["top"]
    cx, cy = (t[0] + t[2]) / 2.0 - 0.5, (t[1] + t[3]) / 2.0 - 0.5
    for x in range(t[0], t[2]):
        for y in range(t[1], t[3]):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            px(im, x, y, white if int(d + 0.5) % 2 == 0 else red)
    paint_all(im, P["belly"], (255, 238, 200), rnd, 4)
    for k in ("head", "leg", "tail"):
        paint_all(im, P[k], skin, rnd, 4)
    for side in ("right", "front", "left", "back"):
        r = P["leg"][side]
        fill(im, (r[0], r[3] - 1, r[2], r[3]), (160, 190, 110))
    f = P["head"]["front"]
    px(im, f[0] + 1, f[1] + 2, (90, 120, 70))
    px(im, f[0] + 2, f[1] + 2, (90, 120, 70))
    px(im, f[0], f[1] + 2, (255, 170, 190))
    px(im, f[0] + 3, f[1] + 2, (255, 170, 190))
    if creepy:
        grade(im, 0.3, 0.5)
    eye(im, f[0], f[1], creepy, (30, 40, 30), (0, 0, 0), 2, 2)
    eye(im, f[0] + 3, f[1], creepy, (30, 40, 30), (0, 0, 0), 2, 2)
    if creepy:
        for x in range(f[0] + 1, f[0] + 3):
            px(im, x, f[1] + 1, (0, 0, 0))
    return im


# ------------------------------------------------------------------ plush kitten (64x32)

def kitten(creepy):
    im, rnd = new(64, 32), random.Random(25)
    P = dict(body=box(0, 0, 5, 5, 7), head=box(26, 0, 5, 5, 4), ear=box(46, 0, 2, 2, 1), snout=box(0, 14, 3, 2, 1),
             leg=box(10, 14, 2, 3, 2), tail=box(20, 14, 1, 1, 6))
    fabric, patch, thread = (186, 176, 205), (158, 148, 182), (74, 62, 96)
    for k in ("body", "head", "ear", "leg", "tail"):
        paint_all(im, P[k], fabric, rnd, 5)
    for k in ("body", "head"):
        for rect in P[k].values():
            scatter(im, rect, rnd, patch, 1, 3)
    for side in ("right", "left"):                                     # dashed seam along the flank
        r = P["body"][side]
        for x in range(r[0], r[2], 2):
            px(im, x, (r[1] + r[3]) // 2, thread)
    for rect in (P["body"]["top"], P["body"]["bottom"]):
        for y in range(rect[1], rect[3], 2):
            px(im, (rect[0] + rect[2]) // 2, y, thread)
    fill(im, P["ear"]["front"], (240, 170, 200))
    paint_all(im, P["snout"], (245, 235, 225), rnd, 3)
    sf = P["snout"]["front"]
    px(im, sf[0] + 1, sf[1], (235, 120, 150))
    px(im, sf[0], sf[1] + 1, thread)
    px(im, sf[0] + 2, sf[1] + 1, thread)
    fill(im, P["leg"]["bottom"], (240, 170, 200))
    f = P["head"]["front"]
    if creepy:
        grade(im, 0.3, 0.5)
    for ex in (f[0], f[0] + 3):                                        # button eyes
        h = 3 if creepy else 2
        fill(im, (ex, f[1] + 1, ex + 2, f[1] + 1 + h), (20, 16, 28))
        px(im, ex, f[1] + 1, (255, 255, 255))
    if creepy:
        for x in range(f[0], f[0] + 5):                                # a seam across the face
            px(im, x, f[1] + 4, (10, 8, 14))
    return im


# ------------------------------------------------------------------ collar on the player (32x16)

def player_collar():
    im = new(32, 16)
    rnd = random.Random(31)
    ring, bell = box(0, 0, 9, 3, 5), box(0, 8, 2, 2, 1)
    paint_all(im, ring, (232, 88, 138), rnd, 5)
    for side in ("right", "front", "left", "back"):
        r = ring[side]
        fill(im, (r[0], r[1], r[2], r[1] + 1), (255, 150, 185))
        fill(im, (r[0], r[3] - 1, r[2], r[3]), (160, 52, 98))
        for x in range(r[0] + 1, r[2] - 1, 3):
            px(im, x, r[1] + 1, (255, 214, 90))
    paint_all(im, bell, (255, 205, 70), rnd, 4)
    px(im, bell["front"][0], bell["front"][1], (255, 245, 170))
    px(im, bell["front"][0] + 1, bell["front"][3] - 1, (190, 130, 30))
    return im



MOBS = {"fox_cub": fox, "weasel": weasel, "cloud_sheep": sheep, "mini_dragon": dragon, "firefly": firefly,
        "gingerbread_bear": bear, "marshmallow_bunny": bunny, "moon_moth": moth, "candy_turtle": turtle,
        "plush_kitten": kitten}

if __name__ == "__main__":
    for name, painter in MOBS.items():
        save(painter(False), name, False)
        save(painter(True), name, True)
    player_collar().save(OUT + "player_collar.png")
    print("critter textures written")

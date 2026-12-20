"""Paints the five critters on the UV layouts of the vanilla models they reuse:
  fox_cub, weasel  -> OcelotModel   (64x32)
  cloud_sheep      -> PigModel      (64x32)
  mini_dragon, firefly -> ChickenModel (64x32)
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


def new():
    return Image.new("RGBA", (64, 32), (0, 0, 0, 0))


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


# ------------------------------------------------------------------ ocelot layout

def ocelot_parts():
    return dict(
        head=box(0, 0, 5, 4, 5), nose=box(0, 24, 3, 2, 2), ear1=box(0, 10, 1, 1, 2), ear2=box(6, 10, 1, 1, 2),
        body=box(20, 0, 4, 16, 6), back_leg=box(8, 13, 2, 6, 2), front_leg=box(40, 0, 2, 10, 2),
        tail1=box(0, 15, 1, 8, 1), tail2=box(4, 15, 1, 8, 1))


def socks(im, part, rows, c):
    for side in ("right", "front", "left", "back"):
        r = part[side]
        fill(im, (r[0], r[3] - rows, r[2], r[3]), c)


def fox(creepy):
    im, rnd = new(), random.Random(11)
    P = ocelot_parts()
    orange, deep, white, dark = (232, 135, 60), (196, 106, 42), (252, 243, 226), (74, 42, 26)
    for k in ("head", "nose", "body", "back_leg", "front_leg", "tail1"):
        paint_all(im, P[k], orange, rnd)
    paint_all(im, P["tail2"], white, rnd, 3)
    for k in ("ear1", "ear2"):
        paint_all(im, P[k], dark, rnd, 3)
        fill(im, P[k]["front"], (255, 190, 175))
    fill(im, P["body"]["front"], white, rnd, 3)      # belly
    fill(im, P["body"]["back"], deep, rnd, 3)        # back
    f = P["head"]["front"]
    fill(im, (f[0] + 1, f[1] + 2, f[2] - 1, f[3]), white, rnd, 3)   # muzzle
    for side in ("right", "left"):
        s = P["head"][side]
        fill(im, (s[0], s[1] + 2, s[2], s[3]), white, rnd, 3)       # cheeks
    fill(im, P["nose"]["front"], white)
    px(im, P["nose"]["front"][0] + 1, P["nose"]["front"][1], (40, 25, 30))
    socks(im, P["back_leg"], 3, dark)
    socks(im, P["front_leg"], 4, dark)
    if creepy:
        grade(im, 0.4, 0.55)
    eye(im, f[0] + 1, f[1] + 1, creepy, (40, 25, 40), (0, 0, 0))
    eye(im, f[0] + 3, f[1] + 1, creepy, (40, 25, 40), (0, 0, 0))
    if creepy:
        for x in range(f[0] + 1, f[0] + 4):
            px(im, x, f[3] - 1, (0, 0, 0))                           # a mouth that is too wide
    return im


def weasel(creepy):
    im, rnd = new(), random.Random(12)
    P = ocelot_parts()
    tan, deep, cream, dark = (150, 112, 79), (118, 84, 58), (240, 224, 200), (62, 42, 32)
    for k in ("head", "nose", "body", "back_leg", "front_leg", "tail1", "ear1", "ear2"):
        paint_all(im, P[k], tan, rnd)
    paint_all(im, P["tail2"], dark, rnd, 3)
    for k in ("ear1", "ear2"):
        fill(im, P[k]["front"], cream)
    fill(im, P["body"]["front"], cream, rnd, 3)
    fill(im, P["body"]["back"], deep, rnd, 3)
    f = P["head"]["front"]
    fill(im, (f[0], f[1] + 2, f[2], f[3]), cream, rnd, 3)           # pale lower face
    fill(im, (f[0], f[1], f[2], f[1] + 1), deep, rnd, 3)             # darker brow
    for side in ("right", "left"):
        s = P["head"][side]
        fill(im, (s[0], s[1] + 3, s[2], s[3]), cream, rnd, 3)
    fill(im, P["nose"]["front"], cream)
    px(im, P["nose"]["front"][0] + 1, P["nose"]["front"][1], (45, 28, 30))
    socks(im, P["back_leg"], 2, dark)
    socks(im, P["front_leg"], 3, dark)
    if creepy:
        grade(im, 0.35, 0.55)
    eye(im, f[0] + 1, f[1] + 1, creepy, (25, 18, 14), (235, 235, 235), 2, 3)
    eye(im, f[0] + 3, f[1] + 1, creepy, (25, 18, 14), (235, 235, 235), 2, 3)
    return im


# ------------------------------------------------------------------ pig layout

def sheep(creepy):
    im, rnd = new(), random.Random(13)
    white, puff, blue, face, pink = (241, 245, 255), (222, 233, 255), (170, 205, 250), (206, 226, 255), (255, 190, 208)
    head = box(0, 0, 8, 8, 8)
    snout = box(16, 16, 4, 3, 1)
    body = box(28, 8, 10, 16, 8)
    leg = box(0, 16, 4, 6, 4)
    paint_all(im, body, white, rnd, 6)
    for _ in range(60):                                              # little clouds on the wool
        x, y = rnd.randint(28, 62), rnd.randint(8, 30)
        for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):
            xx, yy = x + dx, y + dy
            if xx < 64 and yy < 32 and im.getpixel((xx, yy))[3]:
                px(im, xx, yy, (clamp(puff[0] + rnd.randint(-4, 6)), clamp(puff[1] + rnd.randint(-4, 6)), 255))
    fill(im, body["front"], (214, 228, 252), rnd, 4)                 # belly
    paint_all(im, head, face, rnd, 3)
    fill(im, head["top"], white, rnd, 5)                              # fluffy cap
    fill(im, head["back"], white, rnd, 5)
    for side in ("right", "left"):
        s = head[side]
        fill(im, (s[0], s[1], s[2], s[1] + 2), white, rnd, 5)
    f = head["front"]
    fill(im, (f[0], f[1], f[2], f[1] + 2), white, rnd, 5)            # fringe
    paint_all(im, snout, pink, rnd, 3)
    paint_all(im, leg, blue, rnd, 4)
    for side in ("right", "front", "left", "back"):
        r = leg[side]
        fill(im, (r[0], r[3] - 1, r[2], r[3]), (120, 150, 215))
    px(im, snout["front"][0] + 1, snout["front"][1] + 1, (190, 100, 130))
    px(im, snout["front"][0] + 2, snout["front"][1] + 1, (190, 100, 130))
    if not creepy:
        px(im, f[0] + 1, f[1] + 5, (255, 165, 195))                   # blush
        px(im, f[0] + 6, f[1] + 5, (255, 165, 195))
        for x in (f[0] + 3, f[0] + 4):
            px(im, x, f[1] + 6 + 1, (150, 90, 110))                  # tiny smile
    if creepy:
        grade(im, 0.3, 0.5)
    eye(im, f[0] + 2, f[1] + 3, creepy, (40, 30, 55), (0, 0, 0), 2, 3)
    eye(im, f[0] + 5, f[1] + 3, creepy, (40, 30, 55), (0, 0, 0), 2, 3)
    if creepy:
        px(im, f[0] + 2, f[1] + 3, (255, 255, 255))
        px(im, f[0] + 5, f[1] + 3, (255, 255, 255))
        for x in range(f[0] + 1, f[0] + 7):
            px(im, x, f[1] + 7, (0, 0, 0))
    return im


# ------------------------------------------------------------------ chicken layout

def chicken_parts():
    return dict(head=box(0, 0, 4, 6, 3), beak=box(14, 0, 4, 2, 2), wattle=box(14, 4, 2, 2, 2),
                body=box(0, 9, 6, 8, 6), leg=box(26, 0, 3, 5, 3), wing=box(24, 13, 1, 4, 6))


def dragon(creepy):
    im, rnd = new(), random.Random(14)
    P = chicken_parts()
    purple, deep, orange, flame, wing = (160, 70, 200), (122, 50, 160), (255, 178, 60), (255, 96, 40), (205, 125, 245)
    for k in ("head", "body"):
        paint_all(im, P[k], purple, rnd)
    paint_all(im, P["wing"], deep, rnd)
    for side in ("right", "left"):
        r = P["wing"][side]
        fill(im, (r[0] + 1, r[1] + 1, r[2] - 1, r[3] - 1), wing, rnd, 5)   # membrane
        px(im, r[0] + 3, r[1] + 1, deep)
        px(im, r[0] + 3, r[1] + 2, deep)
    paint_all(im, P["beak"], orange, rnd, 3)
    paint_all(im, P["wattle"], flame, rnd, 3)
    fill(im, P["wattle"]["front"], (255, 214, 80))
    paint_all(im, P["leg"], orange, rnd, 3)
    for side in ("front", "right", "left", "back"):
        r = P["leg"][side]
        fill(im, (r[0], r[3] - 1, r[2], r[3]), (205, 110, 25))
    fill(im, P["body"]["front"], orange, rnd, 4)                     # belly
    b = P["body"]["back"]
    for y in range(b[1], b[3], 2):                                   # row of yellow spikes along the back
        px(im, b[0] + 2, y, (255, 214, 80))
        px(im, b[0] + 3, y, (255, 214, 80))
    f = P["head"]["front"]
    px(im, f[0], f[1] + 4, (255, 150, 190))                          # blush
    px(im, f[0] + 3, f[1] + 4, (255, 150, 190))
    t = P["head"]["top"]
    px(im, t[0], t[1], (255, 235, 200))                              # horn stubs
    px(im, t[2] - 1, t[1], (255, 235, 200))
    px(im, P["beak"]["front"][0] + 1, P["beak"]["front"][1], (150, 80, 20))
    px(im, P["beak"]["front"][0] + 2, P["beak"]["front"][1], (150, 80, 20))
    if creepy:
        grade(im, 0.4, 0.5)
    eye(im, f[0], f[1] + 2, creepy, (30, 20, 40), (225, 25, 25), 2, 3)
    eye(im, f[0] + 3, f[1] + 2, creepy, (30, 20, 40), (225, 25, 25), 2, 3)
    return im


def firefly(creepy):
    im, rnd = new(), random.Random(15)
    P = chicken_parts()
    glow, stripe, head_c, wing_c = (255, 240, 110), (52, 46, 30), (70, 64, 46), (236, 242, 255)
    paint_all(im, P["body"], glow, rnd, 6)
    for k in ("right", "front", "left", "back"):
        r = P["body"][k]
        for y in (r[1] + 2, r[1] + 3, r[1] + 6):
            for x in range(r[0], r[2]):
                px(im, x, y, stripe)
    paint_all(im, P["head"], head_c, rnd, 3)
    paint_all(im, P["beak"], stripe, rnd, 2)
    paint_all(im, P["wattle"], stripe, rnd, 2)
    paint_all(im, P["leg"], (60, 52, 36), rnd, 2)
    paint_all(im, P["wing"], wing_c, rnd, 3)
    for side in ("right", "left"):
        r = P["wing"][side]
        for x in range(r[0], r[2]):
            px(im, x, r[1], (150, 160, 190))
            px(im, x, r[3] - 1, (150, 160, 190))
        for y in range(r[1], r[3]):
            px(im, r[0], y, (150, 160, 190))
    f = P["head"]["front"]
    if creepy:
        grade(im, 0.35, 0.45)
    eye(im, f[0], f[1] + 1, creepy, (255, 255, 200), (0, 0, 0), 3, 4)
    eye(im, f[0] + 3, f[1] + 1, creepy, (255, 255, 200), (0, 0, 0), 3, 4)
    if creepy:
        px(im, f[0], f[1] + 1, (230, 30, 30))
        px(im, f[0] + 3, f[1] + 1, (230, 30, 30))
    return im


MOBS = {"fox_cub": fox, "weasel": weasel, "cloud_sheep": sheep, "mini_dragon": dragon, "firefly": firefly}

if __name__ == "__main__":
    for name, painter in MOBS.items():
        save(painter(False), name, False)
        save(painter(True), name, True)
    print("critter textures written")

"""Gives the residents, the shadow and the consumed Keeper a real shape.
Run AFTER tools/make_entity_textures.py (it writes the flat versions first):
    python3 tools/make_entity_textures.py src/main/resources
    python3 tools/make_folk_textures.py   src/main/resources
folk_0..4  villager model layout (64x64)   shadow.png  humanoid layout (64x64)   watcher.png  enderman layout (64x32)
"""
import random
import sys

from PIL import Image

OUT = sys.argv[1] + "/assets/cutecritters/textures/entity/"


def clamp(v):
    return max(0, min(255, int(v)))


def box(u, v, w, h, d):
    return {"top": (u + d, v, u + d + w, v + d), "bottom": (u + d + w, v, u + d + 2 * w, v + d),
            "right": (u, v + d, u + d, v + d + h), "front": (u + d, v + d, u + d + w, v + d + h),
            "left": (u + d + w, v + d, u + 2 * d + w, v + d + h), "back": (u + 2 * d + w, v + d, u + 2 * d + 2 * w, v + d + h)}


def px(im, x, y, c):
    if 0 <= x < im.width and 0 <= y < im.height:
        im.putpixel((x, y), tuple(c)[:3] + (255,))


def fill(im, r, c, rnd=None, spread=4):
    for y in range(r[1], r[3]):
        for x in range(r[0], r[2]):
            d = rnd.randint(-spread, spread) if rnd else 0
            px(im, x, y, (clamp(c[0] + d), clamp(c[1] + d), clamp(c[2] + d)))


def paint_all(im, faces, c, rnd=None, spread=4):
    for r in faces.values():
        fill(im, r, c, rnd, spread)


def shade(im, faces, top=16, bottom=-12, side=-5, skip=()):
    """Add form: lighter tops, darker undersides and a soft gradient down the sides."""
    for name, r in faces.items():
        if name in skip:
            continue
        for y in range(r[1], r[3]):
            for x in range(r[0], r[2]):
                if not (0 <= x < im.width and 0 <= y < im.height):
                    continue
                p = im.getpixel((x, y))
                if p[3] == 0:
                    continue
                if name == "top":
                    d = top
                elif name == "bottom":
                    d = bottom
                else:
                    t = (y - r[1]) / max(1, r[3] - r[1] - 1)
                    d = side + int(7 * (0.5 - t)) + (4 if name in ("front",) else 0)
                im.putpixel((x, y), (clamp(p[0] + d), clamp(p[1] + d), clamp(p[2] + d), 255))


# ------------------------------------------------------------------ residents (villager layout)

KINDS = [
    # name, robe, trousers, skin, hair
    ("baker", (236, 226, 204), (96, 70, 50), (222, 172, 140), (120, 72, 42)),
    ("gardener", (92, 150, 84), (86, 70, 50), (210, 160, 130), (190, 190, 190)),
    ("child", (238, 150, 184), (120, 90, 120), (235, 190, 160), (240, 200, 92)),
    ("sexton", (46, 46, 54), (28, 28, 34), (202, 202, 207), (18, 18, 22)),
    ("librarian", (110, 80, 150), (60, 48, 80), (215, 170, 140), (90, 60, 40)),
]


def folk(i, robe, trousers, skin, hair):
    rnd = random.Random(100 + i)
    im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    dark = tuple(clamp(c * 0.78) for c in robe)
    light = tuple(clamp(c * 1.12 + 4) for c in robe)
    head, nose = box(0, 0, 8, 10, 8), box(24, 0, 2, 4, 2)
    body, jacket = box(16, 20, 8, 12, 6), box(0, 38, 8, 18, 6)
    leg = box(0, 22, 4, 12, 4)
    arm, cross = box(44, 22, 4, 8, 4), box(40, 38, 8, 4, 4)

    paint_all(im, head, skin, rnd, 4)
    paint_all(im, nose, tuple(clamp(c - 18) for c in skin), rnd, 3)
    # hair: top, back, and the sides down to the ears
    fill(im, head["top"], hair, rnd, 6)
    fill(im, head["back"], hair, rnd, 6)
    for side in ("right", "left"):
        r = head[side]
        fill(im, (r[0], r[1], r[2], r[1] + 4), hair, rnd, 6)
    f = head["front"]
    fill(im, (f[0], f[1], f[2], f[1] + 2), hair, rnd, 6)                       # fringe
    if i == 2:                                                                  # child: bunches
        for r in (head["right"], head["left"]):
            fill(im, (r[0], r[1], r[2], r[1] + 7), hair, rnd, 6)
    if i == 1:                                                                  # gardener: a straw band
        fill(im, (f[0], f[1] + 1, f[2], f[1] + 3), (214, 190, 110), rnd, 5)
    # the face
    if i == 3:
        fill(im, (f[0] + 1, f[1] + 4, f[0] + 3, f[1] + 6), (0, 0, 0))           # hollow eyes
        fill(im, (f[0] + 5, f[1] + 4, f[0] + 7, f[1] + 6), (0, 0, 0))
        fill(im, (f[0] + 3, f[1] + 8, f[0] + 5, f[1] + 9), (70, 70, 78))
    else:
        for ex in (f[0] + 1, f[0] + 5):
            fill(im, (ex, f[1] + 4, ex + 2, f[1] + 5), (248, 248, 248))
            px(im, ex + (0 if ex < f[0] + 4 else 1), f[1] + 4, (38, 34, 52))
            fill(im, (ex, f[1] + 3, ex + 2, f[1] + 4), tuple(clamp(c - 40) for c in hair))   # brow
        fill(im, (f[0] + 3, f[1] + 8, f[0] + 5, f[1] + 9), (160, 76, 78))
        if i == 4:                                                              # round glasses
            for ex in (f[0], f[0] + 4):
                for x in range(ex, ex + 4):
                    px(im, x, f[1] + 3, (60, 50, 40))
                    px(im, x, f[1] + 6, (60, 50, 40))
                px(im, ex, f[1] + 4, (60, 50, 40))
                px(im, ex, f[1] + 5, (60, 50, 40))
                px(im, ex + 3, f[1] + 4, (60, 50, 40))
                px(im, ex + 3, f[1] + 5, (60, 50, 40))
    # body (under the robe) and the long robe (jacket)
    paint_all(im, body, robe, rnd, 4)
    paint_all(im, jacket, dark, rnd, 4)
    bf = body["front"]
    fill(im, (bf[0], bf[3] - 3, bf[2], bf[3] - 2), (70, 52, 36))                 # belt
    jf = jacket["front"]
    for y in range(jf[1] + 6, jf[3], 3):
        px(im, (jf[0] + jf[2]) // 2, y, light)                                   # row of buttons
    if i == 0:                                                                   # baker: apron and cap band
        fill(im, (jf[0] + 1, jf[1] + 4, jf[2] - 1, jf[3]), (250, 248, 240), rnd, 3)
        fill(im, (f[0], f[1], f[2], f[1] + 1), (250, 248, 240))
    if i == 3:                                                                   # sexton: white collar
        fill(im, (bf[0] + 2, bf[1], bf[2] - 2, bf[1] + 2), (230, 230, 235))
    if i == 4:                                                                   # librarian: a shoulder stripe
        fill(im, (jf[0], jf[1], jf[2], jf[1] + 1), (210, 180, 90))
    # arms: sleeves with skin hands at the ends, and the folded cross arm
    paint_all(im, arm, robe, rnd, 4)
    for side in ("right", "front", "left", "back"):
        r = arm[side]
        fill(im, (r[0], r[3] - 2, r[2], r[3]), skin, rnd, 3)
    paint_all(im, cross, robe, rnd, 4)
    for side in ("front", "back"):
        r = cross[side]
        fill(im, (r[0], r[1], r[0] + 1, r[3]), skin, rnd, 3)
        fill(im, (r[2] - 1, r[1], r[2], r[3]), skin, rnd, 3)
    for side in ("right", "left"):
        fill(im, cross[side], skin, rnd, 3)
    # legs: trousers and boots
    paint_all(im, leg, trousers, rnd, 4)
    for side in ("right", "front", "left", "back"):
        r = leg[side]
        fill(im, (r[0], r[3] - 3, r[2], r[3]), (46, 34, 28), rnd, 3)
    fill(im, leg["bottom"], (36, 26, 22))
    for part in (head, body, jacket, leg, arm, cross, nose):
        shade(im, part, 14, -12, -4)
    im.save(OUT + "folk_%d.png" % i)


# ------------------------------------------------------------------ the shadow (humanoid layout)

def shadow():
    rnd = random.Random(77)
    im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    parts = [box(0, 0, 8, 8, 8), box(16, 16, 8, 12, 4), box(40, 16, 4, 12, 4), box(32, 48, 4, 12, 4),
             box(0, 16, 4, 12, 4), box(16, 48, 4, 12, 4)]
    for p in parts:
        paint_all(im, p, (12, 12, 20), rnd, 4)
        shade(im, p, 26, -8, -2)
        for r in p.values():                                  # ragged, smoky edges
            for x in range(r[0], r[2]):
                if rnd.random() < 0.18:
                    px(im, x, r[3] - 1, (4, 4, 8))
                if rnd.random() < 0.10:
                    px(im, x, r[1], (30, 30, 46))
    im.save(OUT + "shadow.png")


# ------------------------------------------------------------------ the consumed Keeper: give the flat black some form

def watcher():
    im = Image.open(OUT + "watcher.png").convert("RGBA")
    head, jaw = box(0, 0, 8, 8, 8), box(0, 16, 8, 8, 8)
    body, limb = box(32, 16, 8, 12, 4), box(56, 0, 2, 30, 2)
    for p, skip in ((head, ("front",)), (jaw, ("front",)), (body, ()), (limb, ())):
        shade(im, p, 22, -2, 6, skip)
    im.save(OUT + "watcher.png")


if __name__ == "__main__":
    for i, (n, robe, tr, skin, hair) in enumerate(KINDS):
        folk(i, robe, tr, skin, hair)
    shadow()
    watcher()
    print("folk, shadow and watcher textures written")

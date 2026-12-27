"""Generates the stage 1 assets: textures, models, blockstates, loot tables, recipes, tags, advancements, lang.
Usage: python3 tools/make_stage1_assets.py src/main/resources   (needs Pillow)"""
import json
import os
import random
import sys

from PIL import Image

ROOT = sys.argv[1]
ASSETS = ROOT + "/assets/cutecritters/"
DATA = ROOT + "/data/cutecritters/"
MC_DATA = ROOT + "/data/minecraft/"

PLUSHES = ["plush_fox", "plush_sheep", "plush_dragon"]
BLOCKS = ["sugar_block", "gingerbread_block", "firefly_lamp"] + PLUSHES


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def write_json(path, obj):
    write(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def clamp(v):
    return max(0, min(255, int(v)))


def noisy(base, spread, rnd):
    d = rnd.randint(-spread, spread)
    return (clamp(base[0] + d), clamp(base[1] + d), clamp(base[2] + d), 255)


# ------------------------------------------------------------------ textures

def tex_sugar():
    rnd = random.Random(1)
    im = Image.new("RGBA", (16, 16))
    for y in range(16):
        for x in range(16):
            im.putpixel((x, y), noisy((244, 244, 250), 6, rnd))
    for _ in range(34):
        x, y = rnd.randint(0, 15), rnd.randint(0, 15)
        im.putpixel((x, y), rnd.choice([(255, 255, 255, 255), (205, 225, 255, 255), (255, 235, 245, 255)]))
    for i in range(16):
        for (x, y) in ((i, 0), (i, 15), (0, i), (15, i)):
            r, g, b, a = im.getpixel((x, y))
            im.putpixel((x, y), (clamp(r - 14), clamp(g - 14), clamp(b - 8), 255))
    return im


def tex_gingerbread():
    rnd = random.Random(2)
    im = Image.new("RGBA", (16, 16))
    for y in range(16):
        for x in range(16):
            im.putpixel((x, y), noisy((150, 92, 48), 7, rnd))
    for i in range(16):
        for (x, y) in ((i, 0), (i, 15), (0, i), (15, i)):
            im.putpixel((x, y), (112, 66, 33, 255))
    icing = (250, 245, 235, 255)
    for x in range(2, 14):
        im.putpixel((x, 4 + (1 if x % 2 else 0)), icing)
        im.putpixel((x, 11 + (1 if x % 2 == 0 else 0)), icing)
    for (x, y, c) in ((3, 8, (200, 50, 60, 255)), (8, 8, (60, 160, 80, 255)), (12, 8, (200, 50, 60, 255))):
        im.putpixel((x, y), c)
        im.putpixel((x + 1, y), c)
        im.putpixel((x, y + 1), c)
        im.putpixel((x + 1, y + 1), c)
    return im


def tex_lamp():
    rnd = random.Random(3)
    im = Image.new("RGBA", (16, 16))
    for y in range(16):
        for x in range(16):
            d = max(abs(x - 7.5), abs(y - 7.5))
            t = min(1.0, d / 7.0)
            r = 255 - 60 * t
            g = 245 - 25 * t
            b = 130 - 50 * t
            im.putpixel((x, y), (clamp(r + rnd.randint(-5, 5)), clamp(g + rnd.randint(-5, 5)), clamp(b), 255))
    frame = (64, 50, 38, 255)
    for i in range(16):
        for k in (0, 1, 14, 15):
            im.putpixel((i, k), frame)
            im.putpixel((k, i), frame)
    for i in range(2, 14):
        im.putpixel((i, 7), (92, 74, 54, 255))
        im.putpixel((7, i), (92, 74, 54, 255))
    for (x, y) in ((4, 4), (11, 5), (5, 11), (10, 10), (8, 3)):
        im.putpixel((x, y), (255, 255, 235, 255))
        im.putpixel((x + 1, y), (255, 255, 200, 255))
    return im


def tex_plush(fabric, belly, head, cheek):
    im = Image.new("RGBA", (16, 16), fabric + (255,))
    rnd = random.Random(sum(fabric))
    for y in range(16):
        for x in range(16):
            im.putpixel((x, y), noisy(fabric, 5, rnd))
    for y in range(8, 14):
        for x in range(0, 8):
            im.putpixel((x, y), noisy(belly, 4, rnd))
    for y in range(0, 6):
        for x in range(9, 16):
            im.putpixel((x, y), noisy(head, 4, rnd))
    for (x, y) in ((9, 4), (9, 5), (15, 4), (15, 5), (10, 5), (14, 5)):
        im.putpixel((x, y), cheek + (255,))
    dark = (35, 28, 40, 255)
    for (x, y) in ((10, 2), (10, 3), (14, 2), (14, 3)):
        im.putpixel((x, y), dark)
    im.putpixel((10, 2), (255, 255, 255, 255))
    im.putpixel((14, 2), (255, 255, 255, 255))
    im.putpixel((12, 3), (235, 110, 140, 255))
    for (x, y) in ((11, 4), (12, 5), (13, 4)):
        im.putpixel((x, y), dark)
    return im


def tex_collar():
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    cx, cy = 7.5, 6.5
    for y in range(16):
        for x in range(16):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if 4.0 <= d <= 6.2:
                shade = 1.0 if y < 7 else 0.82
                im.putpixel((x, y), (clamp(232 * shade), clamp(88 * shade), clamp(138 * shade), 255))
            elif 3.4 <= d < 4.0 or 6.2 < d <= 6.9:
                im.putpixel((x, y), (140, 40, 80, 255))
    for (x, y) in ((6, 11), (7, 11), (8, 11), (9, 11), (6, 12), (7, 12), (8, 12), (9, 12), (7, 13), (8, 13)):
        im.putpixel((x, y), (255, 205, 70, 255))
    im.putpixel((7, 12), (255, 245, 170, 255))
    im.putpixel((8, 13), (190, 130, 30, 255))
    return im


def make_textures():
    block = ASSETS + "textures/block/"
    item = ASSETS + "textures/item/"
    os.makedirs(block, exist_ok=True)
    os.makedirs(item, exist_ok=True)
    tex_sugar().save(block + "sugar_block.png")
    tex_gingerbread().save(block + "gingerbread_block.png")
    tex_lamp().save(block + "firefly_lamp.png")
    tex_plush((232, 135, 60), (255, 241, 214), (240, 150, 75), (255, 235, 205)).save(block + "plush_fox.png")
    tex_plush((240, 244, 255), (255, 255, 255), (220, 232, 255), (255, 214, 230)).save(block + "plush_sheep.png")
    tex_plush((150, 66, 196), (255, 178, 60), (165, 80, 210), (255, 150, 200)).save(block + "plush_dragon.png")
    tex_collar().save(item + "critter_collar.png")


# ------------------------------------------------------------------ models

FABRIC = [0, 0, 8, 8]


def cube(frm, to, north_uv=None):
    faces = {}
    for side in ("north", "south", "east", "west", "up", "down"):
        faces[side] = {"uv": list(FABRIC), "texture": "#0"}
    if north_uv:
        faces["north"] = {"uv": north_uv, "texture": "#0"}
    return {"from": frm, "to": to, "faces": faces}


def plush_model(kind):
    els = [
        cube([4, 0, 4], [12, 6, 11], [0, 8, 8, 14]),
        cube([4.5, 5, 3.5], [11.5, 11, 10], [9, 0, 16, 6]),
    ]
    if kind == "plush_fox":
        els += [cube([5, 11, 5], [7, 14, 6.5]), cube([9, 11, 5], [11, 14, 6.5]), cube([7, 1, 11], [9, 3.5, 14])]
    elif kind == "plush_sheep":
        els += [cube([3.5, 7.5, 5], [4.5, 10, 7.5]), cube([11.5, 7.5, 5], [12.5, 10, 7.5]), cube([7.5, 2, 11], [8.5, 3, 12.5])]
    else:
        els += [cube([5.5, 11, 5], [6.5, 13.5, 6]), cube([9.5, 11, 5], [10.5, 13.5, 6]),
                cube([2.5, 3, 6], [4, 8, 9]), cube([12, 3, 6], [13.5, 8, 9]), cube([7, 0.5, 11], [9, 2.5, 15])]
    return {"parent": "minecraft:block/block", "textures": {"0": "cutecritters:block/" + kind, "particle": "cutecritters:block/" + kind},
            "elements": els}


def make_models():
    for kind in PLUSHES:
        write_json(ASSETS + "models/block/" + kind + ".json", plush_model(kind))
        write_json(ASSETS + "blockstates/" + kind + ".json", {"variants": {
            "facing=north": {"model": "cutecritters:block/" + kind},
            "facing=east": {"model": "cutecritters:block/" + kind, "y": 90},
            "facing=south": {"model": "cutecritters:block/" + kind, "y": 180},
            "facing=west": {"model": "cutecritters:block/" + kind, "y": 270}}})
        write_json(ASSETS + "models/item/" + kind + ".json", {"parent": "cutecritters:block/" + kind})
    for name in ("sugar_block", "gingerbread_block", "firefly_lamp"):
        write_json(ASSETS + "models/block/" + name + ".json",
                   {"parent": "minecraft:block/cube_all", "textures": {"all": "cutecritters:block/" + name}})
        write_json(ASSETS + "blockstates/" + name + ".json", {"variants": {"": {"model": "cutecritters:block/" + name}}})
        write_json(ASSETS + "models/item/" + name + ".json", {"parent": "cutecritters:block/" + name})
    write_json(ASSETS + "models/item/critter_collar.json",
               {"parent": "minecraft:item/generated", "textures": {"layer0": "cutecritters:item/critter_collar"}})


# ------------------------------------------------------------------ data

def make_data():
    for name in BLOCKS:
        write_json(DATA + "loot_tables/blocks/" + name + ".json", {
            "type": "minecraft:block",
            "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "cutecritters:" + name}],
                       "conditions": [{"condition": "minecraft:survives_explosion"}]}]})

    def tag(path, values):
        write_json(MC_DATA + "tags/blocks/mineable/" + path + ".json", {"replace": False, "values": values})

    tag("shovel", ["cutecritters:sugar_block"])
    tag("axe", ["cutecritters:gingerbread_block"])
    tag("pickaxe", ["cutecritters:firefly_lamp"])

    def shaped(name, pattern, key, count=1, category="building"):
        write_json(DATA + "recipes/" + name + ".json", {
            "type": "minecraft:crafting_shaped", "category": category, "pattern": pattern,
            "key": {k: {"item": v} for k, v in key.items()},
            "result": {"item": "cutecritters:" + name, "count": count}})

    shaped("sugar_block", ["SS", "SS"], {"S": "minecraft:sugar"}, 1)
    shaped("gingerbread_block", ["WCW", "SSS", "WCW"],
           {"W": "minecraft:wheat", "C": "minecraft:cocoa_beans", "S": "minecraft:sugar"}, 4)
    shaped("firefly_lamp", ["NNN", "GDG", "GGG"],
           {"N": "minecraft:iron_nugget", "G": "minecraft:glass", "D": "minecraft:glowstone_dust"}, 1, "redstone")
    shaped("plush_fox", ["AB", "BC"], {"A": "minecraft:orange_wool", "B": "minecraft:white_wool", "C": "cutecritters:critter_cookie"}, 1, "misc")
    shaped("plush_sheep", ["AB", "BC"], {"A": "minecraft:white_wool", "B": "minecraft:light_blue_wool", "C": "cutecritters:critter_cookie"}, 1, "misc")
    shaped("plush_dragon", ["AB", "BC"], {"A": "minecraft:purple_wool", "B": "minecraft:yellow_wool", "C": "cutecritters:critter_cookie"}, 1, "misc")
    shaped("critter_collar", ["SSS", "SGS"], {"S": "minecraft:string", "G": "minecraft:gold_nugget"}, 1, "equipment")

    def adv(name, icon, items):
        write_json(DATA + "advancements/" + name + ".json", {
            "parent": "cutecritters:root",
            "display": {"icon": {"item": icon},
                        "title": {"translate": "advancement.cutecritters." + name + ".title"},
                        "description": {"translate": "advancement.cutecritters." + name + ".desc"},
                        "show_toast": True, "announce_to_chat": False, "hidden": False},
            "criteria": {"got": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": items}]}}}})

    adv("cute_plush", "cutecritters:plush_fox", ["cutecritters:" + p for p in PLUSHES])
    adv("cute_collar", "cutecritters:critter_collar", ["cutecritters:critter_collar"])
    adv("cute_sweet", "cutecritters:gingerbread_block", ["cutecritters:sugar_block", "cutecritters:gingerbread_block"])
    adv("cute_lamp", "cutecritters:firefly_lamp", ["cutecritters:firefly_lamp"])


# ------------------------------------------------------------------ lang

RU = {
    "block.cutecritters.plush_fox": "Плюшевый лисёнок",
    "block.cutecritters.plush_sheep": "Плюшевая овечка",
    "block.cutecritters.plush_dragon": "Плюшевый дракончик",
    "block.cutecritters.sugar_block": "Сахарный блок",
    "block.cutecritters.gingerbread_block": "Пряничный блок",
    "block.cutecritters.firefly_lamp": "Лампа-светлячок",
    "item.cutecritters.critter_collar": "Ошейник для зверушки",
    "item.cutecritters.critter_collar.tip": "Надень на своего зверька. Ошейник держит его добрым. Но не вечно.",
    "plush.cutecritters.plush_fox.0": "Мягкий и тёплый. Он пахнет печеньем.",
    "plush.cutecritters.plush_fox.1": "Игрушка тёплая. Слишком тёплая. Она смотрит на дверь.",
    "plush.cutecritters.plush_sheep.0": "Пушистая овечка пахнет сахаром.",
    "plush.cutecritters.plush_sheep.1": "У овечки новые глаза. Раньше они были нарисованы.",
    "plush.cutecritters.plush_dragon.0": "Дракончик тихо мурлычет.",
    "plush.cutecritters.plush_dragon.1": "Дракончик шепчет твоё имя. Ты его не называл.",
    "collar.cutecritters.put": "Ошейник защёлкнулся. Зверёк довольно фыркает.",
    "collar.cutecritters.notYours": "Ошейник можно надеть только на своего прирученного зверька.",
    "collar.cutecritters.already": "На нём уже есть ошейник.",
    "advancement.cutecritters.cute_plush.title": "Мягкий друг",
    "advancement.cutecritters.cute_plush.desc": "Сделайте плюшевую игрушку. Она не просит печенья. Пока.",
    "advancement.cutecritters.cute_collar.title": "Свой на всю жизнь",
    "advancement.cutecritters.cute_collar.desc": "Достаньте ошейник. Он держит добрым. Не любого и не всегда.",
    "advancement.cutecritters.cute_sweet.title": "Сладкий дом",
    "advancement.cutecritters.cute_sweet.desc": "Достаньте сахарный или пряничный блок. Дом должен быть уютным.",
    "advancement.cutecritters.cute_lamp.title": "Светлячок в банке",
    "advancement.cutecritters.cute_lamp.desc": "Сделайте лампу-светлячок. Свет внутри не спит.",
}

EN = {
    "block.cutecritters.plush_fox": "Plush Fox Cub",
    "block.cutecritters.plush_sheep": "Plush Cloud Sheep",
    "block.cutecritters.plush_dragon": "Plush Mini Dragon",
    "block.cutecritters.sugar_block": "Sugar Block",
    "block.cutecritters.gingerbread_block": "Gingerbread Block",
    "block.cutecritters.firefly_lamp": "Firefly Lamp",
    "item.cutecritters.critter_collar": "Critter Collar",
    "item.cutecritters.critter_collar.tip": "Put it on your own critter. It keeps them sweet. But not forever.",
    "plush.cutecritters.plush_fox.0": "Soft and warm. It smells of cookies.",
    "plush.cutecritters.plush_fox.1": "The toy is warm. Too warm. It is looking at the door.",
    "plush.cutecritters.plush_sheep.0": "The fluffy sheep smells of sugar.",
    "plush.cutecritters.plush_sheep.1": "The sheep has new eyes. They used to be drawn on.",
    "plush.cutecritters.plush_dragon.0": "The little dragon purrs quietly.",
    "plush.cutecritters.plush_dragon.1": "The little dragon whispers your name. You never told it.",
    "collar.cutecritters.put": "The collar clicks shut. The critter snorts happily.",
    "collar.cutecritters.notYours": "A collar only fits your own tamed critter.",
    "collar.cutecritters.already": "It already wears a collar.",
    "advancement.cutecritters.cute_plush.title": "A Soft Friend",
    "advancement.cutecritters.cute_plush.desc": "Make a plush toy. It does not ask for cookies. Yet.",
    "advancement.cutecritters.cute_collar.title": "Yours for Life",
    "advancement.cutecritters.cute_collar.desc": "Get a collar. It keeps them sweet. Not just anyone, and not always.",
    "advancement.cutecritters.cute_sweet.title": "A Sweet Home",
    "advancement.cutecritters.cute_sweet.desc": "Get a sugar or gingerbread block. A home should be cosy.",
    "advancement.cutecritters.cute_lamp.title": "Firefly in a Jar",
    "advancement.cutecritters.cute_lamp.desc": "Craft a firefly lamp. The light inside never sleeps.",
}


def merge_lang(path, extra):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    data.update(extra)
    write_json(path, data)


if __name__ == "__main__":
    make_textures()
    make_models()
    make_data()
    merge_lang(ASSETS + "lang/ru_ru.json", RU)
    merge_lang(ASSETS + "lang/en_us.json", EN)
    print("stage 1 assets written")

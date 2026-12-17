#!/usr/bin/env python3
"""Generates the 3D part models and textures of Valoyobiki.

Run from the project root:  python3 tools/generate_assets.py
(needs Pillow).  Output goes to src/main/resources/assets/valoyobiki.

Geometry is written relative to the pivot screw (0,0); the pivot is placed at
(8, PIVOT_Y, 8) in model space.  The Java renderer (ValoyobikiRenderer) uses the
same PIVOT_Y constant to rotate the parts around the pivot.
"""
import json, os, random
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(ROOT, "src/main/resources/assets/valoyobiki")
MODELS = os.path.join(ASSETS, "models/item")
TEX = os.path.join(ASSETS, "textures/item")
NS = "valoyobiki"

PIVOT_X, PIVOT_Y = 8.0, 13.0   # keep in sync with ValoyobikiRenderer.PIVOT_Y

# --------------------------------------------------------------------------- textures
def noise_tex(name, base, spread, streak=0, seed=0, speckle=None):
    rnd = random.Random(seed)
    img = Image.new("RGBA", (16, 16))
    px = img.load()
    for y in range(16):
        row = rnd.randint(-streak, streak) if streak else 0
        for x in range(16):
            n = rnd.randint(-spread, spread) + row
            c = [max(0, min(255, b + n)) for b in base]
            if speckle and rnd.random() < 0.06:
                c = [max(0, min(255, v + speckle)) for v in c]
            px[x, y] = (c[0], c[1], c[2], 255)
    img.save(os.path.join(TEX, name + ".png"))

def make_textures():
    os.makedirs(TEX, exist_ok=True)
    noise_tex("valoyobiki_metal", (192, 198, 206), 9, streak=6, seed=1)          # silver steel
    noise_tex("valoyobiki_metal_dark", (104, 110, 122), 8, streak=4, seed=2)     # pivot boss / screw
    noise_tex("valoyobiki_rubber_red", (204, 34, 40), 12, seed=3, speckle=-40)   # red rubber
    noise_tex("valoyobiki_rubber_tan", (200, 156, 82), 11, seed=4, speckle=-35)  # worn tan upper grip
    # flat icon used only for the hidden in-progress item
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    def disc(cx, cy, r, col):
        for y in range(16):
            for x in range(16):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                    px[x, y] = col
    metal, dark, shade = (196, 202, 210, 255), (110, 116, 128, 255), (150, 156, 166, 255)
    for t in range(0, 8):             # two crossing bars
        for sgn in (-1, 1):
            x = int(round(7.5 + sgn * t * 0.35)); y = 8 + t
            for dx in (0, 1):
                if 0 <= x + dx < 16 and y < 16:
                    px[x + dx, y] = shade if dx else metal
    for t in range(0, 4):
        for sgn in (-1, 1):
            x = int(round(7.5 - sgn * t * 0.3)); y = 7 - t
            if 0 <= y < 16:
                px[x, y] = metal; px[x + 1, y] = shade
    disc(7.5, 8, 2.6, metal); disc(7.5, 8, 1.2, dark)
    img.save(os.path.join(TEX, "incomplete_valoyobiki.png"))

# --------------------------------------------------------------------------- models
def tex_ref(t):
    return "#" + t

def box(x1, y1, x2, y2, z1, z2, tex):
    """Axis aligned box. x/y relative to the pivot, z absolute (0..16 model space)."""
    f = [PIVOT_X + x1, PIVOT_Y + y1, z1]
    t = [PIVOT_X + x2, PIVOT_Y + y2, z2]
    w, h, d = x2 - x1, y2 - y1, z2 - z1
    cl = lambda v: round(min(16.0, v), 3)          # keep UVs inside the 16x16 texture
    faces = {
        "north": {"uv": [0, 0, cl(w), cl(h)], "texture": tex_ref(tex)},
        "south": {"uv": [0, 0, cl(w), cl(h)], "texture": tex_ref(tex)},
        "east":  {"uv": [0, 0, cl(d), cl(h)], "texture": tex_ref(tex)},
        "west":  {"uv": [0, 0, cl(d), cl(h)], "texture": tex_ref(tex)},
        "up":    {"uv": [0, 0, cl(w), cl(d)], "texture": tex_ref(tex)},
        "down":  {"uv": [0, 0, cl(w), cl(d)], "texture": tex_ref(tex)},
    }
    return {"from": [round(v, 3) for v in f], "to": [round(v, 3) for v in t], "faces": faces}

TEXTURES = {
    "metal": f"{NS}:item/valoyobiki_metal",
    "dark": f"{NS}:item/valoyobiki_metal_dark",
    "red": f"{NS}:item/valoyobiki_rubber_red",
    "tan": f"{NS}:item/valoyobiki_rubber_tan",
    "particle": f"{NS}:item/valoyobiki_metal",
}

# layer depths (model z)
HEAD_Z = (5.4, 10.6)
HEAD2_Z = (5.45, 10.55)
BOSS_BACK = (4.9, 5.4)
BOSS_FRONT = (10.6, 11.1)
A_Z = (5.8, 8.0)
B_Z = (8.0, 10.2)

def head_elements():
    e = []
    # octagonal cutting-head disc = two overlapping rectangles (corners cut)
    e.append(box(-3.0, -2.0, 3.0, 2.0, *HEAD_Z, "metal"))
    e.append(box(-2.0, -3.0, 2.0, 3.0, *HEAD2_Z, "metal"))
    # raised pivot boss on both sides
    for z in (BOSS_BACK, BOSS_FRONT):
        e.append(box(-1.6, -1.0, 1.6, 1.0, *z, "dark"))
        e.append(box(-1.0, -1.6, 1.0, 1.6, z[0] + 0.01, z[1] - 0.01, "dark"))
    # screw slot
    e.append(box(-0.25, -1.1, 0.25, 1.1, BOSS_FRONT[1], BOSS_FRONT[1] + 0.12, "metal"))
    return e

def arm_elements(z):
    """One straight bar through the pivot: jaw (up) + ferrule + tan grip + red grip (down)."""
    z1, z2 = z
    e = []
    e.append(box(-0.9, 2.8, 0.9, 6.2, z1 + 0.2, z2 - 0.2, "metal"))          # cutting jaw
    e.append(box(-0.9, -4.3, 0.9, -2.8, z1 + 0.2, z2 - 0.2, "metal"))         # ferrule below the head
    e.append(box(-1.15, -8.8, 1.15, -4.3, z1 + 0.05, z2 - 0.05, "tan"))       # worn upper grip
    e.append(box(-1.4, -15.0, 1.4, -8.8, z1, z2, "red"))                      # red rubber grip
    e.append(box(-1.1, -16.0, 1.1, -15.0, z1 + 0.15, z2 - 0.15, "red"))       # rounded end cap
    return e

def part(elements):
    return {"textures": TEXTURES, "elements": elements}

def write(name, data):
    os.makedirs(MODELS, exist_ok=True)
    with open(os.path.join(MODELS, name + ".json"), "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")

def make_models():
    write("valoyobiki_head", part(head_elements()))
    write("valoyobiki_handle_a", part(arm_elements(A_Z)))
    write("valoyobiki_handle_b", part(arm_elements(B_Z)))

    # Item model: rendered entirely by ValoyobikiRenderer (builtin/entity).
    # Per-context transforms live here so they can be tuned with F3+T without recompiling.
    # The model origin is the PIVOT of the pliers (the renderer moves it there).
    write("valoyobiki", {
        "parent": "builtin/entity",
        "gui_light": "front",
        "textures": {"particle": f"{NS}:item/valoyobiki_metal"},
        "display": {
            "gui":                   {"rotation": [0, 0, 0],   "translation": [0, 0, 0],       "scale": [0.46, 0.46, 0.46]},
            "ground":                {"rotation": [0, 0, 0],   "translation": [0, 2, 0],       "scale": [0.45, 0.45, 0.45]},
            "fixed":                 {"rotation": [0, 180, 0], "translation": [0, 0, 0],       "scale": [0.5, 0.5, 0.5]},
            "head":                  {"rotation": [0, 180, 0], "translation": [0, 13, 7],      "scale": [0.8, 0.8, 0.8]},
            "thirdperson_righthand": {"rotation": [0, 0, 0],   "translation": [0, 3, 1],       "scale": [0.5, 0.5, 0.5]},
            "thirdperson_lefthand":  {"rotation": [0, 0, 0],   "translation": [0, 3, 1],       "scale": [0.5, 0.5, 0.5]},
            "firstperson_righthand": {"rotation": [0, -90, 25], "translation": [1.13, 3.2, 1.13], "scale": [0.6, 0.6, 0.6]},
            "firstperson_lefthand":  {"rotation": [0, 90, -25], "translation": [1.13, 3.2, 1.13], "scale": [0.6, 0.6, 0.6]},
        },
    })

    # Hidden transitional item of the sequenced assembly (flat icon).
    write("incomplete_valoyobiki", {
        "parent": "minecraft:item/generated",
        "textures": {"layer0": f"{NS}:item/incomplete_valoyobiki"},
    })

if __name__ == "__main__":
    make_textures()
    make_models()
    print("assets generated")

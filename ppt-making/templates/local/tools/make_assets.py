#!/usr/bin/env python3
"""Generate pre-rendered decoration PNGs (blur blobs, grain) for local decks.

Usage: make_assets.py <deck_id>
Writes transparent PNGs into templates/local/decks/<deck_id>/images/.
PPTX has no live blur, so soft shapes are baked here and placed as images.
Each deck's decorations live in ASSETS below: one entry per output file.
"""
import sys
from pathlib import Path

import math

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
DECKS = HERE.parent / "decks"

# ---- black-and-white abstract photo cards (contest deck) ----------------------
def _round(img, r):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, img.size[0] - 1, img.size[1] - 1), r, fill=255)
    img = img.convert("RGBA")
    img.putalpha(mask)
    return img


def _vgrad(w, h, stops):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t <= t1:
                k = (t - t0) / ((t1 - t0) or 1)
                d.line([(0, y), (w, y)], fill=tuple(round(a + (b - a) * k) for a, b in zip(c0, c1)))
                break
    return img


def draw_waves(w, h):
    img = Image.new("RGB", (w * 2, h * 2), (14, 14, 15))
    d = ImageDraw.Draw(img)
    for k in range(14):
        pts = [(x, h * 0.45 + k * 34 + math.sin(x / 120 + k * 0.25) * 90) for x in range(0, w * 2, 6)]
        d.line(pts, fill=(150, 150, 150), width=2)
    return _round(img.resize((w, h), Image.LANCZOS), 28)


def draw_rings(w, h):
    img = Image.new("RGB", (w * 2, h * 2), (42, 42, 42))
    d = ImageDraw.Draw(img)
    cx, cy = w * 0.4, h * 2.2
    for r in range(int(h * 3.2), 0, -28):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(233, 233, 233) if (r // 28) % 2 else (42, 42, 42))
    return _round(img.resize((w, h), Image.LANCZOS), 28)


def draw_mountain(w, h):
    img = _vgrad(w, h, [(0, (217, 217, 217)), (0.6, (111, 111, 111)), (1, (42, 42, 42))])
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon([(w * 0.1, h), (w * 0.45, h * 0.2), (w * 0.6, h * 0.55), (w * 0.75, h * 0.35), (w, h)], fill=(26, 26, 26, 150))
    return _round(img, 28)


def draw_person(w, h):
    img = _vgrad(w, h, [(0, (236, 236, 234)), (1, (189, 189, 186))])
    d = ImageDraw.Draw(img)
    cx = w / 2
    d.ellipse((cx - w * 0.14, h * 0.55, cx + w * 0.14, h * 0.55 + w * 0.28), fill=(43, 43, 43))
    d.rounded_rectangle((cx - w * 0.28, h * 0.72, cx + w * 0.28, h * 1.1), int(w * 0.25), fill=(58, 58, 58))
    return _round(img, 28)


def draw_stripes(w, h):
    img = Image.new("RGB", (w * 2, h * 2), (27, 27, 27))
    d = ImageDraw.Draw(img)
    for k in range(-h * 2, w * 2 + h * 2, 64):
        d.polygon([(k, 0), (k + 16, 0), (k + 16 - h * 0.9, h * 2), (k - h * 0.9, h * 2)], fill=(242, 242, 242))
    return _round(img.resize((w, h), Image.LANCZOS), 28)


def draw_swirl(w, h):
    img = Image.new("RGB", (w, h))
    px = img.load()
    cx, cy = w * 0.3, h * 1.2
    stops = [(250, 250, 250), (119, 119, 119), (27, 27, 27), (207, 207, 207), (250, 250, 250)]
    for y in range(h):
        for x in range(w):
            a = (math.atan2(y - cy, x - cx) + math.pi) / (2 * math.pi) * 4
            i = int(a) % 4
            f = a - int(a)
            px[x, y] = tuple(round(p + (q - p) * f) for p, q in zip(stops[i], stops[i + 1]))
    return _round(img, 28)


# blob: (cx, cy, rx, ry, "#RRGGBB", alpha 0-255) in canvas pixels, then blurred by `blur`
ASSETS = {
    "kr-activity-report": [
        dict(file="glow_tl.png", size=(980, 640), blur=70, blobs=[(490, 300, 380, 230, "#FFFFFF", 235)]),
        dict(file="glow_br.png", size=(900, 620), blur=70, blobs=[(450, 310, 330, 220, "#B7C6FF", 200)]),
    ],
    "kr-class-presentation": [
        dict(file="lens_cover.png", size=(620, 600), blur=34, blobs=[
            (310, 200, 190, 62, "#1E3A6B", 105), (320, 240, 120, 30, "#FFFFFF", 170),
            (300, 290, 170, 52, "#B9C3D3", 150), (300, 360, 200, 62, "#8FA3C4", 135),
            (320, 410, 120, 26, "#FFFFFF", 140)]),
        dict(file="lens_corner.png", size=(560, 460), blur=34, blobs=[
            (280, 200, 170, 56, "#1E3A6B", 60), (290, 260, 130, 40, "#C9D2E0", 130)]),
    ],
}


def draw_photo(top, bottom, r=18):
    def f(w, h):
        return _round(_vgrad(w, h, [(0, top), (1, bottom)]), r)
    return f


def draw_qr(w, h):
    import random
    rnd = random.Random(7)
    n = 21
    img = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(img)
    cell = w / n
    for yy in range(n):
        for xx in range(n):
            finder = any(x0 <= xx < x0 + 7 and y0 <= yy < y0 + 7 for x0, y0 in ((0, 0), (n - 7, 0), (0, n - 7)))
            if finder:
                fx, fy = xx % 7 if xx < 7 else (xx - (n - 7)), yy % 7 if yy < 7 else (yy - (n - 7))
                on = fx in (0, 6) or fy in (0, 6) or (2 <= fx <= 4 and 2 <= fy <= 4)
            else:
                on = rnd.random() < 0.45
            if on:
                d.rectangle((xx * cell, yy * cell, (xx + 1) * cell - 0.5, (yy + 1) * cell - 0.5), fill=(20, 20, 20))
    return img


ASSETS["kr-club-intro"] = [
    dict(file="photo_main.png", size=(282, 384), draw=draw_photo((217, 217, 212), (111, 111, 104))),
    dict(file="photo_small.png", size=(166, 243), draw=draw_photo((237, 237, 233), (196, 196, 190))),
    dict(file="photo_1.png", size=(368, 360), draw=draw_photo((226, 226, 221), (150, 150, 143))),
    dict(file="photo_2.png", size=(368, 360), draw=draw_photo((206, 206, 200), (120, 120, 113))),
    dict(file="photo_3.png", size=(368, 360), draw=draw_photo((236, 236, 232), (170, 170, 163))),
    dict(file="qr_sample.png", size=(180, 180), draw=draw_qr),
]

ASSETS["kr-contest-pitch"] = [
    dict(file="card_waves.png", size=(371, 618), draw=draw_waves),
    dict(file="card_rings.png", size=(230, 294), draw=draw_rings),
    dict(file="card_mountain.png", size=(230, 294), draw=draw_mountain),
    dict(file="card_person.png", size=(218, 592), draw=draw_person),
    dict(file="card_stripes.png", size=(282, 256), draw=draw_stripes),
    dict(file="card_swirl.png", size=(282, 256), draw=draw_swirl),
]


def _field(w, h, fn):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = fn(x / w, y / h)
    return img


def _ramp(t, stops):
    t = min(max(t, 0.0), 1.0)
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        if t <= t1:
            k = (t - t0) / ((t1 - t0) or 1)
            return tuple(round(a + (b - a) * k) for a, b in zip(c0, c1))
    return stops[-1][1]


COB = [(0, (159, 180, 245)), (0.55, (24, 70, 199)), (1, (15, 46, 140))]


def draw_pf_hero(w, h):
    asp = w / h
    sun = [(0, (255, 214, 176)), (0.5, (242, 122, 91)), (1, (201, 66, 58))]

    def f(u, v):
        d = math.hypot((u - 0.3) * asp, v - 0.3) / 0.9
        c = _ramp(d, COB)
        su, sv, sr = 0.75, 0.62, 0.26
        ds = math.hypot((u - su) * asp, v - sv)
        if ds < sr:
            c = _ramp(math.hypot((u - su + 0.06) * asp, v - sv + 0.08) / (sr * 1.3), sun)
        if v > 0.6:
            k = (v - 0.6) / 0.4 * 0.55
            c = tuple(round(a * (1 - k) + b * k) for a, b in zip(c, (15, 30, 90)))
        return c
    return _round(_field(w, h, f), 6)


def draw_pf_tile1(w, h):
    st = [(0, (232, 236, 255)), (0.45, (147, 167, 242)), (1, (24, 70, 199))]
    return _round(_field(w, h, lambda u, v: _ramp(math.hypot((u - 0.6) * w / h, v - 0.4) / 1.1, st)), 6)


def draw_pf_tile2(w, h):
    warm = [(0, (242, 166, 91)), (1, (242, 91, 122))]
    return _round(_field(w, h, lambda u, v: (24, 70, 199) if (u + v * h / w) < 0.9 else _ramp((u + v - 0.9) / 1.1, warm)), 6)


def draw_pf_tile3(w, h):
    st = [(0, (24, 70, 199)), (0.25, (126, 155, 242)), (0.5, (247, 216, 168)), (0.75, (194, 75, 58)), (1, (24, 70, 199))]
    return _round(_field(w, h, lambda u, v: _ramp(((math.atan2(v - 0.6, (u - 0.4) * w / h) + math.pi) / (2 * math.pi)), st)), 6)


def draw_pf_portrait(w, h):
    img = _vgrad(w, h, [(0, (222, 226, 238)), (1, (150, 166, 214))])
    d = ImageDraw.Draw(img)
    cx = w / 2
    d.ellipse((cx - w * 0.17, h * 0.3, cx + w * 0.17, h * 0.3 + w * 0.34), fill=(24, 70, 199))
    d.rounded_rectangle((cx - w * 0.33, h * 0.62, cx + w * 0.33, h * 1.15), int(w * 0.3), fill=(24, 70, 199))
    return _round(img, 6)


ASSETS["kr-portfolio"] = [
    dict(file="pf_hero.png", size=(563, 540), draw=draw_pf_hero),
    dict(file="pf_tile1.png", size=(342, 205), draw=draw_pf_tile1),
    dict(file="pf_tile2.png", size=(342, 205), draw=draw_pf_tile2),
    dict(file="pf_tile3.png", size=(342, 205), draw=draw_pf_tile3),
    dict(file="pf_portrait.png", size=(300, 400), draw=draw_pf_portrait),
]


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def make(spec, out_dir):
    w, h = spec["size"]
    if "draw" in spec:
        spec["draw"](w, h).save(out_dir / spec["file"])
        print(spec["file"])
        return
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for cx, cy, rx, ry, color, alpha in spec["blobs"]:
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(layer).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=hex_rgb(color) + (alpha,))
        img = Image.alpha_composite(img, layer)
    # blur in premultiplied alpha so transparent black does not leak a gray halo
    img = img.convert("RGBa").filter(ImageFilter.GaussianBlur(spec["blur"])).convert("RGBA")
    path = out_dir / spec["file"]
    img.save(path)
    print(path.name)


def main(argv):
    if len(argv) != 2 or argv[1] not in ASSETS:
        print(__doc__.strip(), "\nKnown decks:", ", ".join(ASSETS), file=sys.stderr)
        return 2
    out_dir = DECKS / argv[1] / "images"
    out_dir.mkdir(parents=True, exist_ok=True)
    for spec in ASSETS[argv[1]]:
        make(spec, out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""Generate pre-rendered decoration PNGs (blur blobs, grain) for local decks.

Usage: make_assets.py <deck_id>
Writes transparent PNGs into templates/local/decks/<deck_id>/images/.
PPTX has no live blur, so soft shapes are baked here and placed as images.
Each deck's decorations live in ASSETS below: one entry per output file.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
DECKS = HERE.parent / "decks"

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


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def make(spec, out_dir):
    w, h = spec["size"]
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

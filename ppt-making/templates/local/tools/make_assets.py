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
    "kr-class-presentation": [
        dict(file="lens_cover.png", size=(560, 520), blur=40, blobs=[
            (280, 170, 220, 80, "#1E3A6B", 70), (280, 230, 140, 40, "#FFFFFF", 150),
            (270, 270, 190, 65, "#B9C3D3", 140), (270, 340, 230, 80, "#9FB0CC", 95),
            (280, 390, 140, 30, "#FFFFFF", 120)]),
        dict(file="lens_corner.png", size=(520, 420), blur=40, blobs=[
            (260, 190, 200, 70, "#1E3A6B", 55), (280, 250, 150, 50, "#C9D2E0", 120)]),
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
    img = img.filter(ImageFilter.GaussianBlur(spec["blur"]))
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

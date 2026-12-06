#!/usr/bin/env python3
"""Render every SVG of a deck into one grid PNG for quick review.

Usage: render_deck_preview.py <deck_root> <out_png>
Renders <deck_root>/templates/*.svg in filename order (3 per row, 480px wide each).
Uses headless Chrome when installed (real system fonts), else PyMuPDF.
Exits 1 when the deck has no SVG files.
"""
import base64
import mimetypes
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf as fitz
from PIL import Image

TILE_W, COLS, GAP = 480, 3, 16


def inline_images(path: Path) -> bytes:
    """PyMuPDF ignores external <image> files, so embed them as data URIs."""
    text = path.read_text(encoding="utf-8")

    def repl(m):
        ref = m.group(2)
        if ref.startswith("data:"):
            return m.group(0)
        img = (path.parent / ref).resolve()
        if not img.is_file():
            return m.group(0)
        mime = mimetypes.guess_type(img.name)[0] or "image/png"
        data = base64.b64encode(img.read_bytes()).decode()
        return f'{m.group(1)}="data:{mime};base64,{data}"'

    return re.sub(r'((?:xlink:)?href)="([^"]+)"', repl, text).encode("utf-8")


CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "chromium-browser",
]


def find_chrome():
    for c in CHROME_CANDIDATES:
        found = shutil.which(c) or (c if Path(c).is_file() else None)
        if found:
            return found
    return None


def render_svg_chrome(chrome: str, path: Path) -> Image.Image:
    """Chrome uses real system fonts (bold Korean), so previews match PowerPoint better."""
    m = re.search(r'viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"', path.read_text(encoding="utf-8"))
    w, h = (int(float(m.group(1))), int(float(m.group(2)))) if m else (1280, 720)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "shot.png"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--virtual-time-budget=3000", f"--window-size={w},{h}",
                        f"--screenshot={out}", path.resolve().as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        img = Image.open(out).convert("RGB").crop((0, 0, w, h))
    return img.resize((TILE_W, round(h * TILE_W / w)), Image.LANCZOS)


def render_svg(path: Path) -> Image.Image:
    doc = fitz.open(stream=inline_images(path), filetype="svg")
    page = doc[0]
    zoom = TILE_W / page.rect.width
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def main(argv):
    if len(argv) != 3:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    root, out = Path(argv[1]), Path(argv[2])
    svgs = sorted((root / "templates").glob("*.svg"))
    if not svgs:
        print(f"No SVG files in {root / 'templates'}", file=sys.stderr)
        return 1
    chrome = find_chrome()
    tiles = []
    for svg in svgs:
        print(svg.name)
        tiles.append(render_svg_chrome(chrome, svg) if chrome else render_svg(svg))
    tile_h = max(t.height for t in tiles)
    rows = (len(tiles) + COLS - 1) // COLS
    cols = min(COLS, len(tiles))
    sheet = Image.new("RGB", (cols * TILE_W + (cols + 1) * GAP, rows * tile_h + (rows + 1) * GAP), "#E6E8EC")
    for i, t in enumerate(tiles):
        r, c = divmod(i, COLS)
        sheet.paste(t, (GAP + c * (TILE_W + GAP), GAP + r * (tile_h + GAP)))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

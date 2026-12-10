#!/usr/bin/env python3
"""Build the logo sprite sheet used by logo_cmd.py.

One sheet holds every logo, so a new video needs a single upload (or none: the
sheet already in Tella is reused through its sourceId in logos.json).

Usage:  python3 build_logo_sheet.py          (pip install pillow; cairosvg optional for SVG)
Reads:  <logo dir>/logos.json ("order": append-only list of names) and <logo dir>/masters/<name>.(png|jpg|svg)
Writes: <logo dir>/sheet.png, <logo dir>/sheet_preview.jpg, and cell positions back into logos.json
<logo dir> is ../logos next to this script, or $LOGO_DIR.

Add a logo: drop <name>.png or .svg into masters/, append <name> to "order"
(never reorder or remove: cell numbers are used by existing videos), run this,
upload sheet.png to Tella (create_source kind image, one PUT) and store the new
sourceId as "tellaSourceId" in logos.json. Older videos keep the previous sheet.
Only add logos you are allowed to use.
"""
import json, os, subprocess, tempfile
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
LOGOS = os.environ.get("LOGO_DIR") or os.path.join(HERE, "..", "logos")
MASTERS = os.path.join(LOGOS, "masters")
CELL, COLS, PAD = 300, 6, 18


def render_svg(path):
    """SVG to RGBA: cairosvg if installed, otherwise macOS Quick Look (qlmanage)."""
    try:
        import cairosvg, io
        return Image.open(io.BytesIO(cairosvg.svg2png(url=path, output_width=900))).convert("RGBA")
    except ImportError:
        pass
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["qlmanage", "-t", "-s", "900", "-o", d, path], capture_output=True, timeout=120)
        im = Image.open(os.path.join(d, os.path.basename(path) + ".png")).convert("RGBA")
        im.load()
    return knock_out_white(im)


def load(name):
    for ext in ("png", "jpg", "jpeg", "svg"):
        p = os.path.join(MASTERS, f"{name}.{ext}")
        if os.path.exists(p):
            break
    else:
        raise FileNotFoundError(name)
    if ext == "svg":
        return render_svg(p)
    return Image.open(p).convert("RGBA")


def knock_out_white(im):
    """Make the white page behind a rendered SVG transparent (flood fill from the corners)."""
    rgb = im.convert("RGB")
    marker = (255, 0, 254)
    w, h = rgb.size
    for xy in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if sum(abs(a - 255) for a in rgb.getpixel(xy)) < 30:
            ImageDraw.floodfill(rgb, xy, marker, thresh=40)
    px, out = rgb.load(), im.copy()
    opx = out.load()
    for y in range(h):
        for x in range(w):
            if px[x, y] == marker:
                opx[x, y] = (255, 255, 255, 0)
    return out


def cell(im):
    bbox = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    im = im.crop(bbox)
    inner = CELL - 2 * PAD
    scale = inner / max(im.size)
    im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
    c = Image.new("RGBA", (CELL, CELL), (0, 0, 0, 0))
    c.alpha_composite(im, ((CELL - im.width) // 2, (CELL - im.height) // 2))
    return c


def main():
    reg_path = os.path.join(LOGOS, "logos.json")
    reg = json.load(open(reg_path))
    order = reg["order"]
    rows = -(-len(order) // COLS)
    sheet = Image.new("RGBA", (COLS * CELL, rows * CELL), (0, 0, 0, 0))
    cells = {}
    for i, name in enumerate(order):
        col, row = i % COLS, i // COLS
        sheet.alpha_composite(cell(load(name)), (col * CELL, row * CELL))
        cells[name] = {"index": i, "col": col, "row": row}
    sheet.save(os.path.join(LOGOS, "sheet.png"), optimize=True)
    prev = Image.new("RGBA", sheet.size, (236, 236, 236, 255))
    prev.alpha_composite(sheet)
    prev = prev.convert("RGB").resize((sheet.width // 2, sheet.height // 2), Image.LANCZOS)
    prev.save(os.path.join(LOGOS, "sheet_preview.jpg"), quality=85)
    reg.update({"cell": CELL, "cols": COLS, "rows": rows, "width": sheet.width, "height": sheet.height, "cells": cells})
    json.dump(reg, open(reg_path, "w"), indent=1)
    print(len(order), "logos", sheet.size, os.path.getsize(os.path.join(LOGOS, "sheet.png")), "bytes")
    print("Now upload sheet.png to Tella (create_source kind image) and set tellaSourceId in logos.json.")


if __name__ == "__main__":
    main()

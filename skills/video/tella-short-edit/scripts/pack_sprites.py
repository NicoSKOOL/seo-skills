#!/usr/bin/env python3
"""Pack rough_card.mjs parts (one transparent 1080x1920 PNG each) into ONE sprite sheet.

    python3 pack_sprites.py <out_dir>    (needs Pillow: pip install pillow)

Writes <out_dir>/sheet.png and <out_dir>/sheet.json:
  {"width": W, "height": H, "parts": {"<id>": {"sx","sy","w","h","x","y"}}}
sx/sy/w/h = the part's cell in the sheet, x/y = where it sat on the 1080x1920 canvas.
Upload sheet.png once (create_source kind image), then place each part as a media node
scaled 1:1 with a mask on its cell, at canvas x/y (same idea as logo_cmd.py).
"""
import json, sys
from pathlib import Path
from PIL import Image

d = Path(sys.argv[1])
parts = []
for f in sorted(d.glob("*.png")):
    if f.name.startswith("_") or f.name == "sheet.png":
        continue
    im = Image.open(f).convert("RGBA")
    box = im.getbbox()
    if not box:
        continue
    pad = 6
    box = (max(0, box[0] - pad), max(0, box[1] - pad), min(im.width, box[2] + pad), min(im.height, box[3] + pad))
    parts.append((f.stem, im.crop(box), box))

W, gap, x, y, row_h, cells = 2048, 8, 0, 0, 0, {}
for pid, im, box in sorted(parts, key=lambda p: -p[1].height):
    if x + im.width > W:
        x, y, row_h = 0, y + row_h + gap, 0
    cells[pid] = (x, y, im, box)
    x += im.width + gap
    row_h = max(row_h, im.height)
H = y + row_h
sheet = Image.new("RGBA", (W, H), (0, 0, 0, 0))
meta = {"width": W, "height": H, "parts": {}}
for pid, (sx, sy, im, box) in cells.items():
    sheet.paste(im, (sx, sy))
    meta["parts"][pid] = {"sx": sx, "sy": sy, "w": im.width, "h": im.height, "x": box[0], "y": box[1]}
sheet.save(d / "sheet.png")
(d / "sheet.json").write_text(json.dumps(meta, indent=1))
print(f"packed {len(cells)} parts into sheet.png {W}x{H}")

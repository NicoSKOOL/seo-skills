#!/usr/bin/env python3
"""Screenshot every slide (fully revealed) and tile them into one contact sheet.

    python3 <skill>/deck/preview.py projects/<video>/slides.html [--out sheet.png] [--slides 3,8]

Needs Google Chrome + Pillow (pip install pillow).
"""
import argparse
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def shot(html, n, out):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--window-size=1280,720", "--virtual-time-budget=4000",
                    f"--screenshot={out}", f"file://{html}?slide={n}&step=all&preview=1"],
                   capture_output=True, timeout=60)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--out")
    ap.add_argument("--slides", help="comma list, default all")
    a = ap.parse_args()
    html = Path(a.html).resolve()
    total = len(re.findall(r'<section class="slide[ "]', html.read_text()))
    nums = [int(x) for x in a.slides.split(",")] if a.slides else list(range(1, total + 1))
    tmp = Path(tempfile.mkdtemp())
    with ThreadPoolExecutor(8) as ex:
        files = list(ex.map(lambda n: shot(html, n, tmp / f"{n:02d}.png"), nums))
    cols, w, h = 4, 480, 270
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w + (cols + 1) * 8, rows * (h + 26) + 8), "#111")
    dr = ImageDraw.Draw(sheet)
    for i, (n, f) in enumerate(zip(nums, files)):
        x, y = 8 + (i % cols) * (w + 8), 8 + (i // cols) * (h + 26)
        sheet.paste(Image.open(f).convert("RGB").resize((w, h)), (x, y + 18))
        dr.text((x, y + 2), f"slide {n}", fill="#9aa59f")
    out = Path(a.out) if a.out else html.with_name(html.stem + "_preview.png")
    sheet.save(out)
    print(f"{out} ({len(files)} slides)")


if __name__ == "__main__":
    main()

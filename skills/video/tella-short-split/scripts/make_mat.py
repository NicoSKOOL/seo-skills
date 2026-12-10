#!/usr/bin/env python3
"""Draw the green cutting-mat background (1080x1920) used behind the split layout.
Usage: python3 make_mat.py [out.png] [base_hex]   (default ../assets/mat_green.png, #13875F)"""
import math, os, sys, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, G = 1080, 1920, 54          # canvas, minor grid step
here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "assets", "mat_green.png")
base = sys.argv[2] if len(sys.argv) > 2 else "#13875F"
r0, g0, b0 = (int(base[i:i + 2], 16) for i in (1, 3, 5))

# vignette: lighter top-centre, darker toward bottom and edges
bg = Image.new("RGB", (W, H))
px = bg.load()
cx, cy = W * 0.55, H * 0.18
maxd = math.hypot(W, H)
for y in range(H):
    for x in range(W):
        d = math.hypot(x - cx, (y - cy) * 0.8) / maxd
        k = max(0.55, 1.08 - d * 0.75)
        px[x, y] = (int(r0 * k), int(g0 * k), int(b0 * k))

ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
line = lambda a: (255, 255, 255, a)
for i in range(0, W + 1, G):
    d.line([(i, 0), (i, H)], fill=line(70 if i % (G * 5) == 0 else 26), width=2 if i % (G * 5) == 0 else 1)
for j in range(0, H + 1, G):
    d.line([(0, j), (W, j)], fill=line(70 if j % (G * 5) == 0 else 26), width=2 if j % (G * 5) == 0 else 1)
# ruler ticks on the left and top edges
for j in range(0, H, G // 2):
    d.line([(0, j), (14 if j % G else 24, j)], fill=line(90), width=2)
for i in range(0, W, G // 2):
    d.line([(i, 0), (i, 14 if i % G else 24)], fill=line(90), width=2)
try:
    f = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 22)   # macOS; falls back to the default font
except OSError:
    f = ImageFont.load_default()
for n, j in enumerate(range(G * 5, H, G * 5), 1):
    d.text((30, j - 30), str(n * 5), font=f, fill=line(110))
# protractor arcs with ticks
for (ox, oy, rad) in ((G * 6, -G * 1, G * 10), (W + G * 2, H - G * 4, G * 13)):
    d.arc([ox - rad, oy - rad, ox + rad, oy + rad], 0, 360, fill=line(80), width=2)
    for a in range(0, 360, 6):
        t = math.radians(a)
        L = 26 if a % 30 == 0 else 12
        p1 = (ox + rad * math.cos(t), oy + rad * math.sin(t))
        p2 = (ox + (rad - L) * math.cos(t), oy + (rad - L) * math.sin(t))
        d.line([p1, p2], fill=line(80), width=2)
ov = ov.filter(ImageFilter.GaussianBlur(0.6))
img = Image.alpha_composite(bg.convert("RGBA"), ov)
# fine grain so the flat green does not band after compression
random.seed(7)
noise = Image.effect_noise((W, H), 10).convert("L").point(lambda v: v // 12)
img = Image.composite(img, Image.new("RGBA", (W, H), (255, 255, 255, 255)), noise.point(lambda v: 255 - v))
img.convert("RGB").save(out, optimize=True)
print(out, os.path.getsize(out))

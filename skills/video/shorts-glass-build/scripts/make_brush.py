import math, random, sys
def stroke(color, seed=7, W=1000, H=420):
    R = random.Random(seed)
    parts = []
    n_strips = 46
    body = 196  # half thickness
    def cy(x):  # gentle arc
        return H/2 + 10*math.sin((x/W)*math.pi*1.1 - .35)
    for i in range(n_strips):
        f = (i + .5)/n_strips*2 - 1          # -1..1 across the brush
        off = f*body
        th = body*2/n_strips*R.uniform(1.6, 2.6)
        edge = abs(f)
        # strips near the edge start later / end earlier (dry, ragged)
        x0 = R.uniform(20, 90) + edge**3*R.uniform(10, 90)
        x1 = W - R.uniform(10, 70) - edge**3*R.uniform(20, 110)
        op = R.uniform(.78, 1.0) if edge < .8 else R.uniform(.45, .85)
        # split into segments with dry gaps near the edges and tail
        cuts = [x0]
        x = x0
        while x < x1:
            x += R.uniform(120, 420)
            cuts.append(min(x, x1))
        segs = list(zip(cuts[:-1], cuts[1:]))
        for a, b in segs:
            if edge > .8 and R.random() < .2:
                continue
            gap = R.uniform(0, 14) if edge > .4 else 0
            a += gap
            pts_t, pts_b = [], []
            steps = max(4, int((b - a)/22))
            for k in range(steps + 1):
                x = a + (b - a)*k/steps
                taper = min(1, (x - a)/40 + .25, (b - x)/60 + .2)
                y = cy(x) + off + R.uniform(-1.8, 1.8)
                t = th/2*taper*R.uniform(.8, 1.15)
                pts_t.append((x, y - t)); pts_b.append((x, y + t))
            pts = pts_t + pts_b[::-1]
            d = "M" + " L".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts) + "Z"
            parts.append(f'<path d="{d}" fill="{color}" opacity="{op:.2f}"/>')
    # a ragged loaded start blob and a few flicks at the tail
    for k in range(14):
        x = W - R.uniform(0, 160); y = cy(x) + R.uniform(-body, body)
        parts.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{R.uniform(1.5,5):.1f}" ry="{R.uniform(1.5,4):.1f}" fill="{color}" opacity="{R.uniform(.4,.9):.2f}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="none" width="{W}" height="{H}">' + "".join(parts) + "</svg>"
# usage: python3 make_brush.py <out_dir> [accent_hex] [primary_hex]
# brush_orange.svg is the face-frame brush in the ACCENT colour (file name kept so build.py finds it).
out = sys.argv[1]
accent = sys.argv[2] if len(sys.argv) > 2 else "#F26A0F"
primary = sys.argv[3] if len(sys.argv) > 3 else "#458DFF"
open(f"{out}/brush_blue.svg", "w").write(stroke(primary))
open(f"{out}/brush_orange.svg", "w").write(stroke(accent))

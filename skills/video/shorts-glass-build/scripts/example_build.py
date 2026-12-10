# EXAMPLE build script from the first Glass Canvas short (long-tail queries in Search Console).
# Copy to <project>/build.py. Keep the engine (COMMON css, helpers, face(), captions(), write_root, grid_svg);
# replace the DATA: SHOTS, every S[...] scene, word fixes in load_words(), PILLS, HOT, NO_CAP, the CTA keyword.
#!/usr/bin/env python3
"""Builds the Glass Canvas short (HyperFrames project in ./hf) from data.
Design space is 720x1280 (the reference's canvas), scaled x1.5 to 1080x1920.
Look: references/glass-canvas-look.md in the shorts-glass-build skill. Run: python3 build.py"""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- brand: optional brand.json next to build.py (copy of the skill's brand.example.json) ----
# The engine is written with the example tokens below; brandify() swaps them for yours in every file it writes.
DEFAULT_BRAND = {"window_title": "you.exe", "colors": {
    "primary": "#458DFF", "primary_light": "#78B0FF", "primary_dark": "#3A7FF0", "title_bar_from": "#1E3F9E",
    "ink": "#0B1B3A", "canvas": "#EDF3FE",
    "accent": "#F26A0F", "accent_light": "#FF8F44", "accent_mid": "#F0650C", "accent_dark": "#DE5600"}}
_bp = os.path.join(HERE, "brand.json")
BRAND = json.load(open(_bp)) if os.path.exists(_bp) else {}


def _rgb(h):
    h = h.lstrip("#")
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def brandify(text):
    text = text.replace("@WINDOW_TITLE@", BRAND.get("window_title", DEFAULT_BRAND["window_title"]))
    for k, old in DEFAULT_BRAND["colors"].items():
        new = BRAND.get("colors", {}).get(k)
        if not new or new.lower() == old.lower():
            continue
        text = re.sub(re.escape(old), new, text, flags=re.I)
        text = re.sub(r"rgba\(\s*" + _rgb(old).replace(",", r"\s*,\s*") + r"\s*,", f"rgba({_rgb(new)},", text)
    return text

HF = os.path.join(HERE, "hf")
FPS = 30
# ---- generic: length and cuts come from prep.py (src/cuts.json, hf/assets/cam.mp4) ----
import subprocess
_nf = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets",
                      "-of", "csv=p=0", os.path.join(HF, "assets", "cam.mp4")], capture_output=True, text=True).stdout.strip()
TOTAL = int(_nf) / FPS
_cuts = os.path.join(HERE, "src", "cuts.json")
REMOVED = json.load(open(_cuts))["removed"] if os.path.exists(_cuts) else []


def fr(t):
    return math.floor(round(t * FPS, 4)) / FPS


def ts(t):
    return f"{fr(t):.6f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- words
def load_words():
    d = json.load(open(os.path.join(HERE, "src", "cam.json")))
    out = []
    for s in d["segments"]:
        for w in s["words"]:
            t0, t1, txt = w["start"], w["end"], w["word"].strip()
            if any(a <= t0 < b for a, b in REMOVED):
                continue
            shift = sum(b - a for a, b in REMOVED if b <= t0)
            t0 -= shift
            t1 -= shift
            out.append([t0, t1, txt])
    # EXAMPLE (long-tail short): whisper merged a retake into "You wanna paste in", so the kept take was re-timed by hand
    # in EDITED time. Replace with your own fixes or delete.
    out += [[17.00, 17.08, "You"], [17.08, 17.16, "want"], [17.16, 17.26, "to"], [17.26, 17.42, "paste"], [17.42, 17.58, "in"]]
    out.sort(key=lambda w: w[0])
    fix = {"our": "AI", "chatgbt": "ChatGPT", "wanna": "want to"}
    for w in out:
        k = w[2].lower().strip(".,?")
        if k in fix:
            w[2] = w[2].lower().replace(k, fix[k])
    for i, w in enumerate(out):  # product names
        if i and out[i-1][2].lower() == "google" and w[2].lower() == "search":
            w[2] = "Search"
        if w[2].lower().startswith("console"):
            w[2] = "Console" + w[2][7:]
        if w[2].lower().startswith("performance"):
            w[2] = "Performance" + w[2][11:]
    for i, w in enumerate(out):  # "These are keywords" is "These aren't keywords"
        if w[2] == "are" and i + 1 < len(out) and out[i + 1][2].startswith("keywords"):
            w[2] = "aren't"
    return out


# ---------------------------------------------------------------- scenes
# (id, start, layout)  layout A = card + caption + face, B = card only, C = full face
SHOTS = [
    ("hook", 0.0, "A"), ("tool", 5.24, "B"), ("perf", 7.40, "A"), ("filter", 10.20, "B"),
    ("regex", 16.96, "B"), ("quest", 22.05, "A"), ("table", 25.45, "B"), ("ask", 28.85, "B"),
    ("count", 32.50, "B"), ("blank", 37.50, "A"), ("export", 41.58, "B"), ("chat", 46.72, "B"),
    ("split", 51.60, "A"), ("ticks", 53.95, "B"), ("cta", 55.85, "C"),
]
CAP_TOP = {"A": 655, "B": 905, "C": 742}

COMMON = """
@font-face{font-family:Fraunces;src:url('assets/fonts/fraunces-latin.woff2') format('woff2');font-weight:100 900}
.fd{font-family:Fraunces,serif;letter-spacing:-.01em}
#root{position:absolute;inset:0;overflow:hidden}
.w{position:absolute;left:0;top:0;width:720px;height:1280px;transform:scale(1.5);transform-origin:0 0;font-family:Inter,sans-serif;color:#0B1B3A}
.w *{position:absolute;box-sizing:border-box;margin:0}
.w .il,.w .il *{position:static}
.card{left:34px;width:652px;background:rgba(255,255,255,.52);-webkit-backdrop-filter:blur(22px) saturate(1.5);backdrop-filter:blur(22px) saturate(1.5);border:1.5px solid rgba(255,255,255,.85);box-shadow:inset 0 1px 0 rgba(255,255,255,.95),0 22px 54px rgba(35,85,190,.20);border-radius:28px;overflow:hidden}
.pill.hot{background:linear-gradient(180deg,#FF8F44 0%,#F0650C 55%,#DE5600 100%);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.6),0 8px 22px rgba(242,106,15,.42)}
.pill{display:inline-block;background:linear-gradient(180deg,#78B0FF 0%,#458DFF 55%,#3A7FF0 100%);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.65),0 8px 20px rgba(69,141,255,.38);border-radius:16px;color:#fff;padding:0 12px 4px;line-height:1.12}
.ffw{left:92px;top:770px;width:536px;height:440px}
.ffw .brush{left:-80px;top:-76px;width:694px;height:578px;transform:rotate(-3deg)}
.ff{left:0;top:0;width:536px;height:440px;background:#000;border:solid #C3C7CF;border-width:36px 6px 6px;border-radius:6px;box-shadow:inset 0 0 0 2px #7d828c,0 0 0 1.5px #fff,0 0 0 3px #8a8f99,0 22px 54px rgba(35,85,190,.25)}
.ff video{left:2px;top:2px;width:calc(100% - 4px);height:calc(100% - 4px);object-fit:cover;object-position:50% 37%}
.ff .tb{left:-3px;right:-3px;top:-33px;height:28px;padding-left:12px;font:700 16px/28px Inter,sans-serif;color:#fff;letter-spacing:.02em;background:url(\"data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20width%3D%2276%22%20height%3D%2222%22%20viewBox%3D%220%200%2076%2022%22%3E%3Crect%20x%3D%222%22%20y%3D%221%22%20width%3D%2222%22%20height%3D%2220%22%20fill%3D%22%23D4D7DE%22%20stroke%3D%22%23fff%22%20stroke-width%3D%221.5%22/%3E%3Crect%20x%3D%223%22%20y%3D%222%22%20width%3D%2221%22%20height%3D%2219%22%20fill%3D%22none%22%20stroke%3D%22%237b808a%22%20stroke-width%3D%221%22/%3E%3Crect%20x%3D%2227%22%20y%3D%221%22%20width%3D%2222%22%20height%3D%2220%22%20fill%3D%22%23D4D7DE%22%20stroke%3D%22%23fff%22%20stroke-width%3D%221.5%22/%3E%3Crect%20x%3D%2228%22%20y%3D%222%22%20width%3D%2221%22%20height%3D%2219%22%20fill%3D%22none%22%20stroke%3D%22%237b808a%22%20stroke-width%3D%221%22/%3E%3Crect%20x%3D%2252%22%20y%3D%221%22%20width%3D%2222%22%20height%3D%2220%22%20fill%3D%22%23D4D7DE%22%20stroke%3D%22%23fff%22%20stroke-width%3D%221.5%22/%3E%3Crect%20x%3D%2253%22%20y%3D%222%22%20width%3D%2221%22%20height%3D%2219%22%20fill%3D%22none%22%20stroke%3D%22%237b808a%22%20stroke-width%3D%221%22/%3E%3Cpath%20d%3D%22M8%2015h10%22%20stroke%3D%22%23111%22%20stroke-width%3D%222.4%22/%3E%3Crect%20x%3D%2233%22%20y%3D%226%22%20width%3D%2210%22%20height%3D%229%22%20fill%3D%22none%22%20stroke%3D%22%23111%22%20stroke-width%3D%222%22/%3E%3Cpath%20d%3D%22M58%206l9%209M67%206l-9%209%22%20stroke%3D%22%23111%22%20stroke-width%3D%222.4%22/%3E%3C/svg%3E\") right 3px center/76px 22px no-repeat,linear-gradient(90deg,#1E3F9E,#458DFF)}
.glow{border-radius:14px;box-shadow:0 0 0 3px rgba(69,141,255,.9),0 0 34px rgba(69,141,255,.55)}
.lg{border-radius:12px;background:rgba(255,255,255,.75);box-shadow:0 1px 3px rgba(20,50,120,.15)}
.cur{width:34px;height:34px;z-index:30}
.mono{font-family:"JetBrains Mono",monospace}
.g{color:#5f6368}
.h0{opacity:0}
"""
CUR = '<svg class="cur" id="§cur" viewBox="0 0 34 34"><path d="M6 3 L6 27 L12 21 L16.5 31 L20.5 29.2 L16.2 19.6 L24.5 19.6 Z" fill="#0B1B3A" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/></svg>'
JS_HELP = """
const tl=gsap.timeline({paused:true});
const $=s=>document.querySelector('#§'+s);
const on=(s,t)=>tl.set('#§'+s,{opacity:1},t);
const off=(s,t)=>tl.set('#§'+s,{opacity:0},t);
const typeOn=(s,txt,t,d)=>{const el=$(s),o={n:0};tl.fromTo(o,{n:0},{n:txt.length,duration:d,ease:'none',onUpdate:()=>{el.textContent=txt.slice(0,Math.round(o.n))}},t)};
const count=(s,to,t,d,fmt)=>{const el=$(s),o={v:0};fmt=fmt||(v=>Math.round(v).toLocaleString('en-US'));tl.fromTo(o,{v:0},{v:to,duration:d,ease:'power2.out',onUpdate:()=>{el.textContent=fmt(o.v)}},t)};
const move=(x,y,t,d)=>tl.to('#§cur',{x:x,y:y,duration:d||.4,ease:'power2.inOut'},t);
const click=(s,t)=>tl.fromTo('#§'+s,{scale:1},{scale:.93,duration:.07,yoyo:true,repeat:1,ease:'power1.inOut'},t);
"""


def face(sid, start, dur):
    return (f'<div class="ffw" id="§ff"><img class="brush" src="assets/brush_orange.svg" alt="">'
            f'<div class="ff"><div class="tb">@WINDOW_TITLE@</div><video id="§cam" class="clip" muted playsinline src="assets/cam.mp4" '
            f'data-start="0" data-duration="{ts(dur)}" data-media-start="{ts(start)}" data-track-index="1"></video></div></div>')


def logo(f, s, x, y, extra=""):
    if "." not in f:  # real logos may be .png or .svg: use whichever is in hf/assets
        f += ".png" if os.path.exists(os.path.join(HF, "assets", f + ".png")) else ".svg"
    return f'<img class="lg" src="assets/{f}" alt="" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;{extra}">'


S = {}  # id -> (html, js)

# 1 HOOK -------------------------------------------------------------------
S["hook"] = ("""
<div class="fd" style="left:0;right:0;top:146px;text-align:center;font-weight:900;font-size:44px;letter-spacing:-.025em;line-height:1.12">
 <div class="il">""" + " ".join(f'<span class="il hw h0" id="§w{i}">{w}</span>' for i, w in enumerate("A free Google tool that shows".split())) + """</div>
 <div class="il" style="display:inline-block;position:relative;margin-top:6px"><span class="il" id="§bar" style="display:block;position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,#78B0FF,#458DFF 55%,#3A7FF0);border-radius:14px;box-shadow:inset 0 1.5px 0 rgba(255,255,255,.6),0 8px 20px rgba(69,141,255,.35)"></span><span class="il" id="§bt" style="position:relative;z-index:2;display:inline-block;color:#fff;padding:0 16px 5px">what to write next</span></div>
</div>
<div class="card" style="top:322px;height:290px">
 <div style="left:36px;top:36px;font-size:31px;white-space:nowrap"><span class="il g">google/</span><span class="il" style="font-weight:700">search-console</span></div>
 <div style="left:36px;top:96px;width:440px;font-size:21px;line-height:1.45;color:#3d4a63">Free from Google. Shows every question people searched before they found your site.</div>
 """ + logo("search_console", 96, 520, 30) + """
 <div style="left:36px;right:36px;top:206px;display:flex;justify-content:space-between;font-size:22px">
  <div class="il" style="text-align:center"><div class="il" style="font-weight:700;font-size:30px">404</div><div class="il g" style="font-size:19px">Clicks</div></div>
  <div class="il" style="text-align:center"><div class="il" style="font-weight:700;font-size:30px">134k</div><div class="il g" style="font-size:19px">Impressions</div></div>
  <div class="il" style="text-align:center"><div class="il" style="font-weight:700;font-size:30px">$0</div><div class="il g" style="font-size:19px">Cost</div></div>
  <div class="il" style="text-align:center"><div class="il" style="font-weight:700;font-size:30px">28</div><div class="il g" style="font-size:19px">Days</div></div>
 </div>
</div>
@FACE@
""" + CUR, """
tl.fromTo('#§root .hw',{opacity:0},{opacity:1,duration:.1,stagger:.05},0);
tl.fromTo('#§bar',{scaleX:0,transformOrigin:'0% 50%'},{scaleX:1,duration:.22,ease:'power2.out'},.2);
tl.fromTo('#§bt',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.2,ease:'none'},.26);
tl.fromTo('#§ff',{scale:.2,transformOrigin:'0% 100%'},{scale:1,duration:.37,ease:'power2.out'},0);
tl.fromTo('#§cur',{x:92+107-8,y:1210-80-6},{x:628-8,y:770-6,duration:.37,ease:'power2.out'},0);
tl.to('#§cur',{opacity:0,duration:.2},1.0);
""")

# 2 TOOL --------------------------------------------------------------------
S["tool"] = ("""
<div id="§tile" style="left:150px;top:200px;width:420px;height:420px;border-radius:96px;background:rgba(255,255,255,.55);-webkit-backdrop-filter:blur(22px);backdrop-filter:blur(22px);border:1.5px solid rgba(255,255,255,.9);box-shadow:inset 0 1px 0 #fff,0 26px 60px rgba(35,85,190,.22)">
 <img src="assets/search_console.png" alt="" style="left:90px;top:90px;width:240px;height:240px">
</div>
<div id="§chip" class="h0" style="left:0;right:0;top:662px;text-align:center"><span class="il" style="display:inline-block;background:rgba(255,255,255,.6);border:1.5px solid rgba(255,255,255,.9);border-radius:30px;padding:12px 26px;font-size:28px;font-weight:600;box-shadow:0 10px 30px rgba(35,85,190,.16)">Already in your Google account</span></div>
""", """
tl.fromTo('#§tile',{scale:.94},{scale:1,duration:.35,ease:'back.out(2)'},0);
tl.fromTo('#§chip',{opacity:0,y:14},{opacity:1,y:0,duration:.25,ease:'power2.out'},.85);
""")

# 3 PERFORMANCE -------------------------------------------------------------
S["perf"] = ("""
<div class="card" style="top:171px;height:466px">
 """ + logo("search_console", 50, 30, 26) + """
 <div style="left:96px;top:34px;font-size:28px;font-weight:600">Performance</div>
 <div style="right:30px;top:38px;font-size:19px" class="g">Last 3 months</div>
 <div style="left:30px;right:30px;top:104px;display:flex;gap:14px">
  <div class="il" style="flex:1;background:#4285f4;color:#fff;border-radius:14px;padding:14px 20px"><div class="il" style="font-size:19px;opacity:.9">Total clicks</div><div class="il" style="font-size:44px;font-weight:700">1.56k</div></div>
  <div class="il" style="flex:1;background:#5e35b1;color:#fff;border-radius:14px;padding:14px 20px"><div class="il" style="font-size:19px;opacity:.9">Total impressions</div><div class="il" style="font-size:44px;font-weight:700">287k</div></div>
 </div>
 <svg viewBox="0 0 592 190" style="left:30px;top:246px;width:592px;height:190px">
  <polyline id="§l1" points="0,150 50,138 100,146 150,120 200,128 250,96 300,108 350,80 400,90 450,62 500,70 592,36" fill="none" stroke="#5e35b1" stroke-width="4" stroke-dasharray="800" stroke-linejoin="round"/>
  <polyline id="§l2" points="0,176 50,172 100,174 150,166 200,168 250,160 300,163 350,156 400,158 450,150 500,152 592,142" fill="none" stroke="#4285f4" stroke-width="4" stroke-dasharray="800" stroke-linejoin="round"/>
 </svg>
</div>
@FACE@
""", """
tl.fromTo(['#§l1','#§l2'],{strokeDashoffset:800},{strokeDashoffset:0,duration:1.4,ease:'power1.inOut'},.2);
""")

# 4 FILTER FLOW + 5 REGEX (one dialog, two shots) ---------------------------
def dialog(regex_state):
    sel_a = "Custom (regex)" if regex_state else "Queries containing"
    hid = "" if regex_state else " h0"
    return """
<div class="card" style="top:173px;height:694px">
 """ + logo("search_console", 50, 30, 26) + """
 <div style="left:96px;top:34px;font-size:27px;font-weight:600">Performance</div>
 <div style="left:30px;top:104px;display:flex;gap:10px;font-size:19px">
  <span class="il" style="border:1.5px solid #c9d3e6;border-radius:20px;padding:7px 14px;background:rgba(255,255,255,.6)">Search type: Web</span>
  <span class="il" style="border:1.5px solid #c9d3e6;border-radius:20px;padding:7px 14px;background:rgba(255,255,255,.6)">Last 3 months</span>
  <span class="il" id="§af" style="border-radius:20px;padding:7px 14px;color:#1557c0;font-weight:700">+ Add filter</span>
 </div>
 <div id="§m1" class="h0" style="left:330px;top:150px;width:290px;background:#fff;border-radius:12px;box-shadow:0 6px 24px rgba(20,40,90,.2);font-size:23px;padding:8px 0">
  <div class="il" id="§mq" style="display:block;padding:11px 22px">Query</div><div class="il" style="display:block;padding:11px 22px">Page</div><div class="il" style="display:block;padding:11px 22px">Country</div><div class="il" style="display:block;padding:11px 22px">Device</div>
 </div>
 <div id="§dlg" class="DLG@HID@" style="left:24px;top:170px;width:604px;height:496px;background:#fff;border-radius:16px;box-shadow:0 8px 30px rgba(20,40,90,.22)">
  <div style="left:28px;top:24px;font-size:30px;font-weight:500">Query</div>
  <div style="left:28px;top:80px;font-size:19px;color:#1a73e8;font-weight:600;border-bottom:3px solid #1a73e8;padding-bottom:6px">Filter</div>
  <div style="left:110px;top:80px;font-size:19px" class="g">Compare</div>
  <div style="left:28px;top:138px;font-size:21px"><span class="il" style="display:inline-block;width:18px;height:18px;border-radius:50%;border:5px solid #1a73e8;vertical-align:-3px;margin-right:10px"></span>By keyword</div>
  <div id="§dd" style="left:28px;top:186px;width:270px;height:54px;border:1.5px solid #c9d3e6;border-radius:8px;font-size:20px;padding:14px 16px;white-space:nowrap"><span class="il" id="§d1">""" + sel_a + """</span><span class="il" style="position:absolute;right:14px;top:13px">▾</span></div>
  <div id="§mr" class="MR@HID@" style="left:312px;top:186px;width:264px;height:54px;border:1.5px solid #c9d3e6;border-radius:8px;font-size:20px;padding:14px 16px;white-space:nowrap">Matches regex<span class="il" style="position:absolute;right:14px;top:13px">▾</span></div>
  <div id="§in" class="IN@HID@" style="left:28px;top:258px;width:548px;height:60px;border:2px solid #1a73e8;border-radius:8px;padding:16px 16px"><span class="il mono" id="§rx" style="font-size:22px"></span><span class="il" id="§caret" style="display:inline-block;width:2px;height:24px;background:#1a73e8;vertical-align:-4px"></span></div>
  <div id="§m3" class="h0" style="left:28px;top:242px;width:270px;background:#fff;border-radius:8px;box-shadow:0 6px 22px rgba(20,40,90,.22);font-size:19px;padding:6px 0">
   <div class="il" style="display:block;padding:10px 16px">Queries containing</div><div class="il" style="display:block;padding:10px 16px">Queries not containing</div><div class="il" style="display:block;padding:10px 16px">Exact query</div><div class="il" id="§cr" style="display:block;padding:10px 16px">Custom (regex)</div>
  </div>
  <div id="§note" class="h0" style="left:28px;top:340px;font-size:21px;color:#1a73e8;font-weight:600">Copy it from the description ↓</div>
  <div style="right:156px;bottom:28px;font-size:21px;color:#1557c0;font-weight:600">Cancel</div>
  <div id="§ap" style="right:26px;bottom:18px;background:#1a73e8;color:#fff;border-radius:8px;padding:10px 24px;font-size:21px;font-weight:600">Apply</div>
 </div>
</div>
""".replace("@HID@", hid) + CUR

S["filter"] = (dialog(False).replace("@HID@", " h0"), """
tl.fromTo('#§cur',{x:420,y:640},{x:464,y:297,duration:.6,ease:'power2.inOut'},.2);
tl.set('#§af',{background:'rgba(69,141,255,.15)'},.95);click('af',.95);
on('m1',1.05);
move(408,348,2.0,.4);tl.set('#§mq',{background:'#eef3fe'},2.4);
off('m1',2.55);on('dlg',2.55);on('mr',2.55);
move(208,550,4.3,.45);click('dd',4.8);on('m3',4.85);
move(168,728,5.1,.4);tl.set('#§cr',{background:'#eef3fe'},5.55);
off('m3',5.75);tl.set('#§d1',{textContent:'Custom (regex)'},5.75);on('in',5.75);
""")
S["regex"] = (dialog(True).replace("@HID@", ""), """
tl.set('#§cur',{x:500,y:700},0);
typeOn('rx','^(\\\\S+\\\\s+){4,}\\\\S+$',.62,.9);
tl.fromTo('#§in',{boxShadow:'0 0 0 0 rgba(69,141,255,0)'},{boxShadow:'0 0 0 4px rgba(69,141,255,.35)',duration:.25},1.6);
tl.fromTo('#§note',{opacity:0,y:8},{opacity:1,y:0,duration:.25},2.75);
move(592,806,3.9,.5);click('ap',4.42);
""")

# 6 QUESTIONS ---------------------------------------------------------------
QS = [("how can i measure visibility in ai overviews and paa boxes?", 11),
      ("how to find backlinks of competitors", 6),
      ("ai visibility tracker for brand presence", 6),
      ("what is competitor backlink gap", 5)]
S["quest"] = ("""
<div class="card" style="top:171px;height:466px">
 <div style="left:30px;top:26px;display:flex;gap:12px">
  """ + "".join(f'<span class="il kw" style="position:relative;display:inline-block;font-size:24px;font-weight:600;background:rgba(255,255,255,.7);border:1.5px solid #d3dcef;border-radius:22px;padding:6px 18px">{k}<span class="il ks" style="position:absolute;left:10px;right:10px;top:50%;height:3px;background:#458DFF;transform-origin:0 50%"></span></span>' for k in ["backlinks", "ai seo", "rank tracker"]) + """
 </div>
 """ + "".join(f'<div class="qr h0" id="§q{i}" style="left:22px;right:22px;top:{98+i*90}px;height:78px;background:rgba(255,255,255,.72);border-radius:14px;border:1px solid rgba(255,255,255,.9)"><div style="left:18px;top:12px;width:470px;font-size:21px;line-height:1.3;font-weight:500">{q}</div><div style="right:16px;top:20px;font-size:19px;font-weight:700;color:#fff;background:#458DFF;border-radius:12px;padding:4px 12px">{n} words</div></div>' for i, (q, n) in enumerate(QS)) + """
</div>
@FACE@
""", """
tl.fromTo('#§root .ks',{scaleX:0},{scaleX:1,duration:.18,stagger:.06,ease:'power2.out'},.3);
tl.fromTo('#§root .kw',{opacity:1},{opacity:.4,duration:.2},.55);
tl.fromTo('#§root .qr',{opacity:0,y:16},{opacity:1,y:0,duration:.25,stagger:.18,ease:'power2.out'},1.2);
""")

# 7 TABLE -------------------------------------------------------------------
ROWS = [("ai visibility tracker for brand presence", "367"),
        ("how can i measure visibility in ai overviews and paa boxes?", "346"),
        ("how to do backlink analysis", "343"),
        ("track visibility in ai search engines", "329"),
        ("what is competitor backlink gap", "321")]
S["table"] = ("""
<div class="card" style="top:173px;height:694px">
 <div style="left:30px;top:28px;font-size:27px;font-weight:600">Top queries</div>
 <div style="right:30px;top:30px;font-size:19px;background:rgba(69,141,255,.14);color:#1a5fd6;border-radius:14px;padding:4px 12px;font-weight:600">Query: Custom (regex)</div>
 <div style="left:30px;right:30px;top:86px;height:1.5px;background:rgba(20,40,90,.1)"></div>
 <div style="left:30px;top:104px;font-size:19px;font-weight:600" class="g">Query</div>
 <div style="right:190px;top:104px;font-size:19px;font-weight:600" class="g">Clicks</div>
 <div id="§ih" style="right:30px;top:100px;font-size:19px;font-weight:700;border-radius:8px;padding:4px 8px;color:#5f6368">Impressions <span class="il" id="§ar" style="display:inline-block">↓</span></div>
 """ + "".join(f'<div class="tr" id="§r{i}" style="left:18px;right:18px;top:{150+i*104}px;height:94px;border-radius:14px"><div class="tq" style="left:14px;top:16px;width:400px;font-size:21px;line-height:1.3">{q}</div><div style="right:180px;top:32px;font-size:23px">0</div><div style="right:14px;top:32px;font-size:23px;font-weight:700">{n}</div></div>' for i, (q, n) in enumerate(ROWS)) + """
</div>
<div id="§hl" class="glow h0" style="left:52px;top:427px;width:616px;height:94px"></div>
""", """
tl.fromTo('#§root .tr',{opacity:0,y:12},{opacity:1,y:0,duration:.22,stagger:.06,ease:'power2.out'},.1);
tl.fromTo('#§ih',{background:'rgba(69,141,255,0)',color:'#5f6368'},{background:'rgba(69,141,255,.16)',color:'#1a5fd6',duration:.2},.95);
tl.fromTo('#§ar',{rotation:180},{rotation:0,duration:.3,ease:'back.out(2)'},.95);
tl.set('#§r1',{background:'linear-gradient(180deg,#78B0FF,#458DFF 55%,#3A7FF0)',color:'#fff'},2.2);
tl.fromTo('#§hl',{opacity:0,scale:1.04},{opacity:1,scale:1,duration:.2},2.2);
""")

# 8 ASK ---------------------------------------------------------------------
S["ask"] = ("""
<div class="card" style="top:250px;height:520px">
 """ + logo("search_console", 56, 30, 28) + """
 <div style="left:102px;top:40px;font-size:24px;font-weight:600" class="g">Somebody searched</div>
 <div class="fd" style="left:40px;right:40px;top:130px;font-size:46px;line-height:1.24;font-weight:700;letter-spacing:-.02em"><span class="il" id="§qt"></span><span class="il" id="§qc" style="display:inline-block;width:4px;height:46px;background:#458DFF;vertical-align:-6px;margin-left:3px"></span></div>
 <div id="§wc" class="h0" style="left:40px;bottom:36px;font-size:22px;font-weight:700;color:#fff;background:linear-gradient(180deg,#78B0FF,#458DFF);border-radius:14px;padding:7px 16px">11 words</div>
</div>
""", """
typeOn('qt','How can I measure visibility in AI Overviews and PAA boxes?',.05,3.0);
tl.fromTo('#§wc',{opacity:0,y:10},{opacity:1,y:0,duration:.25,ease:'back.out(2)'},3.15);
""")

# 9 COUNT -------------------------------------------------------------------
S["count"] = ("""
<div class="card" style="top:173px;height:694px">
 <div style="left:44px;top:44px;font-size:24px;font-weight:600" class="g">That question, last 3 months</div>
 <div id="§n1" class="fd" style="left:40px;top:110px;font-size:170px;font-weight:900;letter-spacing:0;line-height:1">0</div>
 <div id="§bar" style="left:44px;top:300px;width:300px;height:68px;border-radius:14px;background:linear-gradient(180deg,#78B0FF,#458DFF 55%,#3A7FF0);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.6)"></div>
 <div id="§bt" class="fd" style="left:62px;top:304px;font-size:46px;font-weight:800;color:#fff">impressions</div>
 <div style="left:40px;right:40px;top:430px;height:1.5px;background:rgba(20,40,90,.1)"></div>
 <div id="§n2" class="h0 fd" style="left:40px;top:460px;font-size:170px;font-weight:900;letter-spacing:0;line-height:1;color:#F26A0F">0</div>
 <div id="§c2" class="h0 fd" style="left:200px;top:540px;font-size:54px;font-weight:800">clicks</div>
</div>
""", """
count('n1',346,.72,1.3);
tl.fromTo('#§bar',{scaleX:0,transformOrigin:'0% 50%'},{scaleX:1,duration:.22,ease:'power2.out'},1.55);
tl.fromTo('#§bt',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.22,ease:'none'},1.6);
tl.fromTo('#§n2',{opacity:0,scale:1.25,transformOrigin:'0% 50%'},{opacity:1,scale:1,duration:.3,ease:'back.out(2)'},4.25);
tl.fromTo('#§c2',{opacity:0,x:-12},{opacity:1,x:0,duration:.22},4.4);
""")

# 10 BLANK ------------------------------------------------------------------
S["blank"] = ("""
<div class="card" style="top:171px;height:466px">
 <div style="left:0;right:0;top:0;height:58px;background:rgba(255,255,255,.55)"></div>
 """ + "".join(f'<i style="left:{22+i*24}px;top:22px;width:14px;height:14px;border-radius:50%;background:{c}"></i>' for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"])) + """
 <div style="left:110px;top:14px;width:470px;height:32px;background:rgba(255,255,255,.8);border-radius:16px;font-size:19px;padding:4px 16px" class="g">example.com/features/ai-visibility</div>
 <div style="left:36px;top:84px;font-size:32px;font-weight:700;letter-spacing:-.02em">AI Search Visibility Tracker</div>
 """ + "".join(f'<i style="left:36px;top:{144+i*22}px;width:{w}px;height:11px;border-radius:5px;background:rgba(20,40,90,.13)"></i>' for i, w in enumerate([560, 520, 580, 300])) + """
 <div id="§slot" class="h0" style="left:30px;right:30px;top:246px;height:190px;border:3px dashed #458DFF;border-radius:18px;background:rgba(69,141,255,.07)">
  <div style="left:22px;top:20px;font-size:23px;font-weight:700">How can I measure visibility in AI Overviews?</div>
  <div style="left:22px;top:66px;font-size:21px;color:#458DFF;font-weight:600"><span class="il">Your answer goes here</span><span class="il" id="§bc" style="display:inline-block;width:3px;height:24px;background:#458DFF;vertical-align:-5px;margin-left:4px"></span></div>
  <div style="left:22px;top:120px;font-size:18px" class="g">Google already shows this page for it. 346 times.</div>
 </div>
</div>
@FACE@
""", """
tl.fromTo('#§slot',{opacity:0,scale:.96},{opacity:1,scale:1,duration:.3,ease:'back.out(1.8)'},2.2);
tl.fromTo('#§bc',{opacity:1},{opacity:0,duration:.01,repeat:5,yoyo:true,repeatDelay:.38},2.6);
""")

# 11 EXPORT -----------------------------------------------------------------
S["export"] = ("""
<div class="card" style="top:173px;height:694px">
 """ + logo("search_console", 50, 30, 26) + """
 <div style="left:96px;top:34px;font-size:27px;font-weight:600">Performance</div>
 <div id="§eb" style="right:26px;top:28px;font-size:20px;font-weight:700;color:#1a73e8;border-radius:10px;padding:8px 14px">⤓ EXPORT</div>
 <div id="§em" class="h0" style="right:26px;top:80px;width:300px;background:#fff;border-radius:12px;box-shadow:0 6px 24px rgba(20,40,90,.2);font-size:21px;padding:8px 0">
  <div class="il" style="display:block;padding:11px 20px">Google Sheets</div><div class="il" style="display:block;padding:11px 20px">Download Excel</div><div class="il" id="§csv" style="display:block;padding:11px 20px">Download CSV</div>
 </div>
 <div id="§file" class="h0" style="left:226px;top:250px;width:200px;height:230px;border-radius:18px;background:rgba(255,255,255,.85);border:1.5px solid #fff;box-shadow:0 14px 34px rgba(35,85,190,.2)">
  <div class="fd" style="left:0;right:0;top:44px;text-align:center;font-size:60px;font-weight:900;color:#1e8e3e">CSV</div>
  <div style="left:0;right:0;top:150px;text-align:center;font-size:20px;font-weight:600">Queries.csv</div>
 </div>
 <svg id="§arr" class="h0" viewBox="0 0 600 120" style="left:26px;top:480px;width:600px;height:120px"><path d="M300 6 C 300 50, 150 50, 130 104" fill="none" stroke="#458DFF" stroke-width="4" stroke-dasharray="8 8"/><path d="M300 6 C 300 50, 450 50, 470 104" fill="none" stroke="#458DFF" stroke-width="4" stroke-dasharray="8 8"/></svg>
 <div id="§cl" class="h0" style="left:76px;top:580px;width:240px;text-align:center"></div>
 """ + logo("claude", 84, 114, 572, "") .replace('class="lg"', 'class="lg h0" id="§cli"') + """
 <div id="§cln" class="h0" style="left:206px;top:598px;font-size:28px;font-weight:700">Claude</div>
 """ + logo("chatgpt", 84, 400, 572, "").replace('class="lg"', 'class="lg h0" id="§gpi"') + """
 <div id="§gpn" class="h0" style="left:492px;top:598px;font-size:28px;font-weight:700">ChatGPT</div>
</div>
""" + CUR, """
tl.fromTo('#§cur',{x:360,y:640},{x:594,y:219,duration:.55,ease:'power2.inOut'},.6);
tl.set('#§eb',{background:'rgba(69,141,255,.15)'},1.25);click('eb',1.25);on('em',1.32);
move(524,367,1.55,.35);tl.set('#§csv',{background:'#eef3fe'},1.9);off('em',2.05);
tl.fromTo('#§file',{opacity:0,y:-30},{opacity:1,y:0,duration:.35,ease:'back.out(1.8)'},2.05);
tl.to('#§cur',{opacity:0,duration:.2},2.3);
on('arr',3.1);
tl.fromTo(['#§cli','#§cln'],{opacity:0,y:12},{opacity:1,y:0,duration:.25,ease:'back.out(2)'},3.15);
tl.fromTo(['#§gpi','#§gpn'],{opacity:0,y:12},{opacity:1,y:0,duration:.25,ease:'back.out(2)'},4.0);
""")

# 12 CHAT -------------------------------------------------------------------
ANS = "how can i measure visibility in ai overviews\n→ add an H2 to /ai-visibility\n\nhow to find backlinks of competitors\n→ write a new blog post"
S["chat"] = ("""
<div class="card" style="top:173px;height:694px">
 """ + logo("claude", 44, 28, 22) + """
 <div style="left:84px;top:30px;font-size:25px;font-weight:600">Claude</div>
 <div style="left:0;right:0;top:86px;height:1.5px;background:rgba(20,40,90,.08)"></div>
 <div style="right:28px;top:110px;max-width:470px;background:rgba(255,255,255,.85);border-radius:22px;padding:16px 22px;font-size:23px;line-height:1.35"><span class="il" style="display:inline-block;font-size:19px;font-weight:700;color:#1e8e3e;background:#e6f4ea;border-radius:8px;padding:2px 8px;margin-bottom:6px">Queries.csv</span><br>For each query: does it go on a page I have, or a new post?</div>
 <div id="§ans" style="left:32px;right:32px;top:300px;font-size:24px;line-height:1.42;white-space:pre-wrap;font-weight:500"></div>
 <div id="§h1" class="h0 glow" style="left:22px;right:22px;top:330px;height:44px"></div>
 <div style="left:24px;right:24px;bottom:22px;height:58px;border:1.5px solid rgba(20,40,90,.12);border-radius:30px;font-size:21px;padding:15px 24px;background:rgba(255,255,255,.6)" class="g">Reply to Claude</div>
</div>
""", """
typeOn('ans',""" + json.dumps(ANS) + """,.45,3.2);
tl.fromTo('#§h1',{opacity:0},{opacity:1,duration:.2},4.2);
""")

# 13 SPLIT ------------------------------------------------------------------
def doc(x, title, hl):
    lines = "".join(f'<i style="left:22px;top:{86+i*22}px;width:{w}px;height:10px;border-radius:5px;background:rgba(20,40,90,.13)"></i>' for i, w in enumerate([240, 210, 250, 180, 230, 200, 245, 160]))
    extra = ('<div id="§nh" style="left:16px;top:150px;width:260px;height:36px;border-radius:8px;background:linear-gradient(180deg,#78B0FF,#458DFF);color:#fff;font-size:19px;font-weight:700;padding:5px 12px">+ H2: the question</div>' if hl
             else '<div id="§np" style="left:0;top:0;width:100%;height:100%;border-radius:20px;background:rgba(255,255,255,.96)">' + "".join(f'<i class="npl" style="left:22px;top:{60+i*21}px;width:{w}px;height:10px;border-radius:5px;background:#458DFF"></i>' for i, w in enumerate([250, 230, 246, 200, 238, 220, 244, 180, 236, 210, 190])) + '<div style="left:22px;top:20px;font-size:20px;font-weight:800">New post</div></div>')
    return f'<div style="left:{x}px;top:24px;width:292px;height:300px;border-radius:20px;background:rgba(255,255,255,.75);overflow:hidden"><div style="left:22px;top:24px;font-size:20px;font-weight:800">{title}</div>{lines}{extra}</div>'

S["split"] = ("""
<div class="card" style="top:171px;height:466px">
 """ + doc(24, "Page you have", True) + doc(336, "", False) + """
 <div style="left:296px;top:150px;width:60px;height:60px;border-radius:50%;background:linear-gradient(180deg,#78B0FF,#458DFF);color:#fff;font-size:24px;font-weight:800;text-align:center;line-height:58px;box-shadow:0 6px 16px rgba(69,141,255,.4);z-index:3">or</div>
 <div style="left:24px;top:350px;width:292px;text-align:center;font-size:22px;font-weight:700">Add one heading</div>
 <div style="left:336px;top:350px;width:292px;text-align:center;font-size:22px;font-weight:700">Write a full post</div>
</div>
@FACE@
""", """
tl.fromTo('#§root .npl',{scaleX:0,transformOrigin:'0% 50%'},{scaleX:1,duration:.16,stagger:.07,ease:'power2.out'},1.2);
tl.fromTo('#§nh',{scale:.9,opacity:.6},{scale:1,opacity:1,duration:.25,ease:'back.out(2)'},0);
""")

# 14 TICKS ------------------------------------------------------------------
S["ticks"] = ("""
<div class="fd" style="left:44px;top:150px;font-size:80px;font-weight:900;letter-spacing:-.04em;line-height:1">Every question</div>
<div id="§bar" style="left:44px;top:252px;width:300px;height:76px;border-radius:14px;background:linear-gradient(180deg,#78B0FF,#458DFF 55%,#3A7FF0);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.6),0 8px 20px rgba(69,141,255,.35)"></div>
<div id="§bt" class="fd" style="left:62px;top:254px;font-size:58px;font-weight:800;color:#fff">answered</div>
<div class="card" style="top:372px;height:494px">
""" + "".join(f'<div class="tc" style="left:{38+c*58}px;top:{30+r*44}px;width:42px;height:36px;border-radius:9px;background:rgba(20,40,90,.07);color:#8a94a8;font-size:20px;font-weight:700;text-align:center;line-height:36px"><span class="il x">✕</span></div>' for r in range(10) for c in range(10)) + """
</div>
""", """
tl.fromTo('#§bar',{scaleX:0,transformOrigin:'0% 50%'},{scaleX:1,duration:.22,ease:'power2.out'},.15);
tl.fromTo('#§bt',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.22,ease:'none'},.2);
document.querySelectorAll('#§root .tc').forEach((el,i)=>{const c=i%10,r=Math.floor(i/10);const t=.25+c*.07+r*.012;tl.set(el,{background:'linear-gradient(180deg,#78B0FF,#458DFF)',color:'#fff'},t);tl.set(el.firstChild,{textContent:'✓'},t)});
""")

# 15 CTA --------------------------------------------------------------------
S["cta"] = ("""
<div style="left:0;top:0;width:720px;height:1280px;overflow:hidden"><video id="§cam" class="clip" muted playsinline src="assets/cam.mp4" data-start="0" data-duration="@DUR@" data-media-start="@START@" data-track-index="1" style="left:0;top:0;width:720px;height:1280px;object-fit:cover"></video></div>
<div style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(180deg,rgba(11,27,58,0),rgba(11,27,58,.62) 45%,rgba(11,27,58,.62))"></div>
<div id="§cm" style="left:0;right:0;top:848px;text-align:center;font-family:Caveat,cursive;font-size:84px;color:#fff;text-shadow:0 2px 4px rgba(0,0,0,.6),0 4px 22px rgba(0,0,0,.6)">comment</div>
<div id="§kp" style="left:0;right:0;top:944px;text-align:center"><span class="il pill hot fd" style="font-size:70px;font-weight:800;letter-spacing:-.02em;padding:2px 22px 8px">LONG TAIL</span></div>
""", """
tl.fromTo('#§cm',{opacity:0,y:12,rotation:-2},{opacity:1,y:0,rotation:-2,duration:.2,ease:'power2.out'},.05);
tl.fromTo('#§kp',{opacity:0,scale:.6},{opacity:1,scale:1,duration:.3,ease:'back.out(2.2)'},.7);
""")


# ---------------------------------------------------------------- write scenes
def write_scene(i, sid, start, layout):
    end = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else TOTAL
    st, en = fr(start), fr(end)
    dur = en - st
    html, js = S[sid]
    html = html.replace("@FACE@", face(sid, st, dur)).replace("@DUR@", ts(dur)).replace("@START@", ts(st))
    extra_css = "@font-face{font-family:Caveat;src:url('assets/fonts/caveat-700.woff2') format('woff2');font-weight:700}" if sid == "cta" else ""
    js = js.replace("#§root", f"#{sid}-root")
    doc = f"""<template>
<style>{COMMON}{extra_css}</style>
<div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
<div class="w" id="§root">{html}</div>
</div>
<script>
(()=>{{{JS_HELP}{js}
window.__timelines["{sid}"]=tl;}})();
</script>
</template>
"""
    doc = doc.replace("§", f"{sid}-")
    open(os.path.join(HF, "compositions", f"{sid}.html"), "w").write(brandify(doc))
    return st, dur, layout


# ---------------------------------------------------------------- captions
PILLS = ["already", "write", "free", "performance", "filter", "query", "regex", "paste", "description", "apply",
         "keywords", "questions", "impressions", "346", "single", "answer", "export", "claude", "chatgpt", "prompt",
         "exists", "blog", "traffic", "framework", "today", "down", "entire", "exactly", "sort"]
HOT = {"single"}  # orange key moment(s): max 1-2 per short, CTA pill is always orange
NO_CAP = (55.85, 57.25)  # "Comment the word long tail" is the CTA graphic itself


def captions(words, slots):
    cuts = [fr(s[1]) for s in SHOTS] + [TOTAL]
    def shot_of(t):
        for i in range(len(SHOTS)):
            if cuts[i] <= t < cuts[i + 1]:
                return i
        return len(SHOTS) - 1
    groups, cur = [], []
    for w in words:
        if NO_CAP[0] <= w[0] < NO_CAP[1]:
            continue
        if cur:
            prev = cur[-1]
            text = " ".join(x[2] for x in cur)
            brk = (len(cur) >= 3 or prev[2][-1] in ".,?" or w[0] - prev[1] > .45
                   or shot_of(w[0]) != shot_of(cur[0][0]) or len(text) + len(w[2]) > 15)
            if brk:
                groups.append(cur); cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    out, lastpill = [], False
    for gi, g in enumerate(groups):
        si = shot_of(g[0][0])
        start = fr(g[0][0])
        nxt = fr(groups[gi + 1][0][0]) if gi + 1 < len(groups) else TOTAL
        end = min(nxt, cuts[si + 1], fr(g[-1][1] + .9))
        if end - start < 2 / FPS:
            end = start + 2 / FPS
        pill_i = -1
        if not lastpill:
            for k, w in enumerate(g):
                if w[2].lower().strip(".,?") in PILLS:
                    pill_i = k; break
        lastpill = pill_i >= 0
        out.append((start, end, SHOTS[si][2], [(fr(w[0]), w[2].strip(",."), k == pill_i) for k, w in enumerate(g)], SHOTS[si][0]))
    return out


def write_captions(groups):
    els, js = [], []
    for gi, (st, en, lay, ws, sid) in enumerate(groups):
        top = (648 if sid == "hook" else CAP_TOP[lay]) * 1.5
        white = lay == "C"
        spans = []
        for wi, (t, txt, pill) in enumerate(ws):
            cls = ("cw pl hot" if txt.lower() in HOT else "cw pl") if pill else "cw"
            spans.append(f'<span class="{cls}" id="c{gi}w{wi}">{txt}</span>')
            if wi:
                js.append(f"tl.set('#c{gi}w{wi}',{{display:'inline-block'}},{ts(t)});")
        style = f"top:{top:.0f}px" + (";color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.55);font-size:72px" if white else "")
        els.append(f'<div id="cap{gi}" class="clip cap" data-start="{ts(st)}" data-duration="{ts(en - st)}" data-track-index="0" style="{style}">{"".join(spans)}</div>')
    doc = f"""<template>
<style>
@font-face{{font-family:Fraunces;src:url('assets/fonts/fraunces-latin.woff2') format('woff2');font-weight:100 900}}
#root{{position:absolute;inset:0}}
.cap{{position:absolute;left:0;right:0;text-align:center;font-family:Fraunces,serif;font-weight:800;font-size:93px;letter-spacing:-.015em;line-height:1.1;color:#0B1B3A;white-space:nowrap}}
.cw{{display:none;margin-left:.24em}}
.cap .cw:first-child{{display:inline-block;margin-left:0}}
.pl.hot{{background:linear-gradient(180deg,#FF8F44 0%,#F0650C 55%,#DE5600 100%);box-shadow:inset 0 2px 0 rgba(255,255,255,.6),0 12px 30px rgba(242,106,15,.42)}}
.pl{{display:inline-block;background:linear-gradient(180deg,#78B0FF 0%,#458DFF 55%,#3A7FF0 100%);box-shadow:inset 0 2px 0 rgba(255,255,255,.65),0 12px 30px rgba(69,141,255,.38);border-radius:24px;color:#fff;padding:0 18px 6px;text-shadow:none}}
</style>
<div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(els)}
</div>
<script>
(()=>{{const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
window.__timelines["captions"]=tl;}})();
</script>
</template>
"""
    open(os.path.join(HF, "compositions", "captions.html"), "w").write(brandify(doc))


# ---------------------------------------------------------------- grid + root
def grid_svg():
    minor, major, txt = "rgba(255,255,255,.30)", "rgba(255,255,255,.55)", "rgba(40,90,200,.35)"
    s = "<svg xmlns='http://www.w3.org/2000/svg' width='720' height='1280' viewBox='0 0 720 1280'>"
    for x in range(0, 721, 32):
        s += f"<line x1='{x}' y1='0' x2='{x}' y2='1280' stroke='{major if x % 160 == 0 else minor}'/>"
    for y in range(0, 1281, 32):
        s += f"<line x1='0' y1='{y}' x2='720' y2='{y}' stroke='{major if y % 160 == 0 else minor}'/>"
    n = 5
    for y in range(160, 1280, 160):
        s += f"<text x='8' y='{y-6}' font-size='11' font-family='Arial' fill='{txt}'>{n}</text><text x='698' y='{y-6}' font-size='11' font-family='Arial' fill='{txt}'>{n}</text>"
        n += 5
    s += f"<circle cx='760' cy='-60' r='560' fill='none' stroke='{major}' stroke-width='1.2'/><circle cx='-80' cy='1180' r='330' fill='none' stroke='{major}' stroke-width='1.2'/><circle cx='520' cy='1500' r='420' fill='none' stroke='{minor}' stroke-width='1.2'/>"
    s += f"<line x1='170' y1='0' x2='520' y2='560' stroke='{major}'/>"
    for a in range(14):
        t = math.pi * (.52 + a * .035)
        s += f"<line x1='{760+560*math.cos(t):.1f}' y1='{-60+560*math.sin(t):.1f}' x2='{760+580*math.cos(t):.1f}' y2='{-60+580*math.sin(t):.1f}' stroke='{major}'/>"
    open(os.path.join(HF, "assets", "grid.svg"), "w").write(brandify(s + "</svg>"))


def write_root(slots):
    hosts = []
    for (sid, _, _), (st, dur, _) in zip(SHOTS, slots):
        hosts.append(f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{ts(st)}" data-duration="{ts(dur)}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>')
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#EDF3FE}}
#bg{{position:absolute;inset:0;z-index:0;background:url('assets/grid.svg') 0 0/1080px 1920px no-repeat,radial-gradient(55% 32% at 12% 18%,rgba(69,141,255,.55),transparent 70%),radial-gradient(48% 30% at 92% 58%,rgba(69,141,255,.42),transparent 72%),radial-gradient(70% 40% at 35% 100%,rgba(140,185,255,.55),transparent 70%),#EDF3FE}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{ts(TOTAL)}" data-width="1080" data-height="1920">
<div id="bg"></div>
{chr(10).join(hosts)}
<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{ts(TOTAL)}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:5"></div>
<audio id="voice" class="clip" src="assets/voice.mp3" data-start="0" data-duration="{ts(TOTAL)}" data-track-index="3" data-volume="1"></audio>
</div>
<script>window.__timelines["main"]=gsap.timeline({{paused:true}});</script>
</body>
</html>
"""
    open(os.path.join(HF, "index.html"), "w").write(brandify(doc))


if __name__ == "__main__":
    os.makedirs(os.path.join(HF, "compositions"), exist_ok=True)
    grid_svg()
    slots = [write_scene(i, *s) for i, s in enumerate(SHOTS)]
    groups = captions(load_words(), slots)
    write_captions(groups)
    write_root(slots)
    for g in groups:
        print(f"{g[0]:6.2f}-{g[1]:6.2f} {g[2]} {' '.join(('['+w[1]+']') if w[2] else w[1] for w in g[3])}")

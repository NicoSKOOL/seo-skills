#!/usr/bin/env node
/*
Hand-drawn (Rough.js) diagram parts for Tella Motion sketch cards.
Each part becomes its own transparent 1080x1920 PNG, so in Tella every part is a media node
you can reveal with a linearWipe as the speaker names it.

  node rough_card.mjs spec.json out_dir

spec.json:
{
  "seed": 7,                      // optional; change for a "boil" variant
  "roughness": 1.6,               // 0.5 tidy .. 2.8 scrawly
  "font": "Caveat",               // Google font used for labels
  "parts": [
    {"id": "box1", "type": "rect", "x": 160, "y": 420, "w": 320, "h": 160, "stroke": "#1F1F1F", "fill": "#DE7356", "fillStyle": "hachure", "label": "Your site", "labelSize": 52},
    {"id": "arrow1", "type": "arrow", "from": [480, 500], "to": [620, 500], "stroke": "#2D5DA1"},
    {"id": "c1", "type": "ellipse", "x": 740, "y": 500, "w": 220, "h": 140, "stroke": "#1F1F1F", "label": "AI"},
    {"id": "t1", "type": "text", "x": 540, "y": 340, "text": "how it works", "size": 64, "color": "#1F1F1F"},
    {"id": "u1", "type": "underline", "x": 160, "y": 640, "w": 320, "stroke": "#DE7356"}
  ]
}
Coordinates are the 1080x1920 canvas. Keep everything inside x 120..888, y 288..1248 (phone safe area).
Writes out_dir/<id>.png per part, plus out_dir/_all.png (everything together, for checking).
*/
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";

const [specPath, outDir] = process.argv.slice(2);
if (!specPath || !outDir) { console.error("usage: node rough_card.mjs spec.json out_dir"); process.exit(1); }
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
fs.mkdirSync(outDir, { recursive: true });
const CHROME = process.env.CHROME_PATH || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; // set CHROME_PATH on Linux/Windows
const font = spec.font || "Caveat";
const ROUGH = fs.readFileSync(new URL("./vendor/rough.min.js", import.meta.url), "utf8");

function page(parts) {
  return `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=${encodeURIComponent(font)}:wght@600;700&display=block" rel="stylesheet">
<style>html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}svg{display:block}</style>
<script>${ROUGH}</script></head>
<body><svg id="s" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg"></svg>
<script>
const spec=${JSON.stringify({ ...spec, parts })};
Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,3000))]).then(()=>{
const svg=document.getElementById('s'), rc=rough.svg(svg);
const base={seed:spec.seed||7,roughness:spec.roughness??1.6,strokeWidth:4,bowing:1.2};
const T=(x,y,t,size,color,anchor='middle')=>{const e=document.createElementNS('http://www.w3.org/2000/svg','text');
 e.setAttribute('x',x);e.setAttribute('y',y);e.setAttribute('text-anchor',anchor);e.setAttribute('dominant-baseline','middle');
 e.setAttribute('font-family','${font}');e.setAttribute('font-weight','700');e.setAttribute('font-size',size);e.setAttribute('fill',color);
 e.textContent=t;svg.appendChild(e);};
for(const p of spec.parts){
 const o={...base,stroke:p.stroke||'#1F1F1F',fill:p.fill,fillStyle:p.fillStyle||'hachure',fillWeight:3,hachureGap:12};
 if(p.type==='rect'){svg.appendChild(rc.rectangle(p.x,p.y,p.w,p.h,o)); if(p.label)T(p.x+p.w/2,p.y+p.h/2,p.label,p.labelSize||52,p.labelColor||'#1F1F1F');}
 else if(p.type==='ellipse'){svg.appendChild(rc.ellipse(p.x,p.y,p.w,p.h,o)); if(p.label)T(p.x,p.y,p.label,p.labelSize||52,p.labelColor||'#1F1F1F');}
 else if(p.type==='arrow'){const [x1,y1]=p.from,[x2,y2]=p.to;svg.appendChild(rc.line(x1,y1,x2,y2,o));
  const a=Math.atan2(y2-y1,x2-x1),L=28;for(const d of[2.6,-2.6])svg.appendChild(rc.line(x2,y2,x2+L*Math.cos(a+d),y2+L*Math.sin(a+d),o));}
 else if(p.type==='underline'){svg.appendChild(rc.curve([[p.x,p.y],[p.x+p.w*0.5,p.y+6],[p.x+p.w,p.y-2]],{...o,strokeWidth:7}));}
 else if(p.type==='text'){T(p.x,p.y,p.text,p.size||56,p.color||'#1F1F1F',p.anchor||'middle');}
}
document.title='done';});
</script></body></html>`;
}

function render(parts, file) {
  const html = path.join(outDir, `_tmp_${path.basename(file, ".png")}.html`);
  fs.writeFileSync(html, page(parts));
  execFileSync(CHROME, ["--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",
    "--window-size=1080,1920", "--virtual-time-budget=6000", `--screenshot=${path.resolve(file)}`, `file://${path.resolve(html)}`],
    { stdio: "ignore" });
  fs.unlinkSync(html);
}

for (const p of spec.parts) render([p], path.join(outDir, `${p.id}.png`));
render(spec.parts, path.join(outDir, "_all.png"));
console.log(`wrote ${spec.parts.length} parts + _all.png to ${outDir}`);

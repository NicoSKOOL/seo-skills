# Shorts look: Glass Canvas (the default style of this skill)

Every short built with this skill uses this look unless you change it. The colours, the window title and (by hand) the fonts are yours to change: colours and the window title go in `brand.json` (copy of `brand.example.json`), and `build.py` swaps them in when it writes the project. This file describes the default values so you know what each token controls. This file is the look; `SKILL.md` is the process. If the two disagree on process, the skill wins; on the look, this file wins.

Origin: reverse-engineered by hand from a short in the Figma-canvas style, moved onto a blue brand kit, then given a glass finish. Voice only, no music or effects.

## Design choices (default)
- Look: **Glass** (frosted cards on a blue-lit drafting canvas).
- Fonts: **Fraunces + Inter** (chosen from 10 pairings), Caveat for the handwritten word.
- Second accent: **orange `#F26A0F`**, used sparingly: one style of accent whenever a highlight or a CTA is needed.
- Face frame: **retro 90s window on a painted brush stroke** in the accent colour.
- Sound: voice only.

## Canvas
- 720x1280 design space, rendered 1080x1920 (a static `scale(1.5)` wrapper), 30 fps.
- Background for the whole short, never changes: canvas colour `#EDF3FE` with three soft primary-colour (`#458DFF`) light pools (top left, right middle, bottom), plus a faint white drafting grid (32 px minor, 160 px major, ruler numbers at the edges, compass arcs).

## Three layouts, hard cuts only
- **A, card + caption + face:** card from y ~171 (height ~466), caption at y 655 (hook 648), face window at x 92, y 770, 536x440 on its brush (brush box 694x578), fully in frame, never cut off at the bottom. Camera framed from just above the head down to the neck, chin never cut (`object-position: 50% 37%` on a 606x1080 phone crop; check a snapshot and adjust per take if the speaker sits higher or lower).
- **B, card only + caption:** card y 173 to 867, caption at y ~905. At least a third of the shots, alternating with A (never 4+ of one layout in a row).
- **C, full-face CTA:** last 3 to 5 s, full-frame camera, white captions at y ~742, handwritten "comment" (Caveat 700, white, soft shadow) then the accent keyword pill pops (back-out ease) and stays to the end.
- A cut every 1.6 to 5 s, on the spoken beat. No dissolves, slides, zooms or whooshes between shots.

## Face frame: retro window on a brush stroke
- Window: generic 90s desktop window (no real OS branding). Grey frame `#C3C7CF`, 36 px top / 6 px sides and bottom, radius 6, bevel = inset `#7d828c` line + white and grey outer lines, shadow `0 22px 54px rgba(35,85,190,.25)`.
- Title bar: `linear-gradient(90deg,#1E3F9E,#458DFF)` (title-bar-from colour to primary), white Inter 700 16 px window title from `brand.json` (default "you.exe"; use your name or handle), three bevelled grey buttons (minimise, maximise, close) drawn as one inline SVG.
- Brush: `assets/brush_orange.svg` (generated, about 45 bristle strips with ragged edges, `preserveAspectRatio="none"`), behind the window, box x -80, y -76, 694x578 relative to the window, rotated -3 degrees. It must show above, below and on both sides. Generator: `scripts/make_brush.py <out_dir> [accent_hex] [primary_hex]` (the file keeps the name `brush_orange.svg` whatever colour you pick).
- In HyperFrames the brush and the window sit in one wrapper (`.ffw`, the element the hook animates) so they grow together. Never put the brush inside the window element.

## Glass surfaces
- Cards: `rgba(255,255,255,.52)`, backdrop blur 22 px + saturate 1.5, 1.5 px white edge `rgba(255,255,255,.85)`, inner top highlight, shadow `0 22px 54px rgba(35,85,190,.20)`, radius 28.
- Selection / focus: soft primary glow (3 px primary ring + 34 px glow), radius 14. No square handles.
- Logo tiles: `rgba(255,255,255,.7)`, real logos only.
- Dark cards (terminal) stay dark.

## Type
- **Fraunces + Inter.** Headlines, captions, big numbers and the CTA keyword in Fraunces 800 (900 for big numbers), slight negative tracking (-.01 to -.015em; 0 on huge digits so they don't touch). Card and UI text in Inter (keeps recreated apps looking real). Handwritten "comment" in Caveat 700. Code and regex in JetBrains Mono.
- HyperFrames needs local font files: `assets/fonts/fraunces-latin.woff2` (variable 600 to 900) and `assets/fonts/caveat-700.woff2`, via `@font-face`. Both are free (SIL Open Font Licence) from Google Fonts; download them yourself. Inter and JetBrains Mono are bundled with HyperFrames.
- To use other fonts: drop your files in `assets/fonts/` and change the `@font-face` rules and `font-family` names in `COMMON` and the CTA scene of `build.py`.
- Captions: 62 px design (93 px rendered), ink `#0B1B3A`, centred, same spot in every shot of a layout, 1 to 3 words per group, words land one by one, the group re-centres as each word lands.

## Colour: primary everyday, accent for the moment
- Primary pill (one keyword per phrase): gradient `#78B0FF` to `#458DFF` to `#3A7FF0` (primary light, primary, primary dark), white text, radius 16, inner top highlight, primary glow.
- Accent `#F26A0F`, glossy: `linear-gradient(180deg,#FF8F44,#F0650C 55%,#DE5600)` (accent light, accent mid, accent dark), white text (passes 3:1). Used for: (1) the face-frame brush, always; (2) the CTA keyword pill, always; (3) at most one or two key moments per short, the pain number or payoff word (for example an accent "0" clicks plus "not a *single* click"). Everything else stays primary, or the accent stops meaning "look here".

## Motion inside a shot
- Hook (first 0.4 s): headline words write on, a primary bar wipes in from the left with the key phrase, a cursor drags the face window (with its brush) open from the bottom-left corner.
- Cards are recreated UI with the real numbers from the screen recording (Search Console, chat, browser, terminal, tables, grids), never screenshots. One thing moves at a time: typing, a cursor clicking through menus, ticks cascading, a row lighting up, a count-up, a strike drawing.
- Everything else holds still.

## Scenes in the example build
The 15 scenes in `scripts/example_build.py` (hook, Search Console filter flow, regex typing, query table, browser highlight, terminal, tick grid, before/after, CTA and more) are the starting set. New scenes follow these rules.

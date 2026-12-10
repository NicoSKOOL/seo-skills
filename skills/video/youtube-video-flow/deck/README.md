# Deck engine

One shared engine for every video's `slides.html`. A video's `build_slides.py` holds content only.

## Theme
New decks use the **brand theme** by default (`deck/brand.css`; edit its `:root` colours and fonts for your own brand):
neutral default: light vignette content slides, deep indigo title slides, Helvetica Neue Light/Bold (Inter fallback), one indigo accent #5B5BD6,
white rounded cards with soft accent shadows, winning-row style for the key point, idle drift on tiles/cards.
- `Deck("Title")` = brand theme. `Deck("Title", theme="classic")` = the old dark green look.
- `d.add(html, dark=True)` = dark title/section/quote slide. End titles with `DOT` (accent full stop).
- Brand pieces: `tile(label, sub, ic=|img=, win=, dim=, wide=)`, `tiles(...)`, `rows(items, win=, win_step=)`, `bcard(html)`, `icon(name)`, `logo(src)`, `title_slide(title, eyebrow, sub)`, `quote(text)`.
- Animated pieces: `typed(text)` types itself, `countup("13.8", suf="%")` counts up, `linechart(series, xlabels, ymax)` lines draw in,
  `donut(parts)`, `bars(items, vmax)`, `hub(center, nodes, win=)` one-to-many diagram, `cbox(mock, callout(text, x, y))` brand callouts on a mock,
  `pipe()` dot travelling along a line, `auto()` = custom animation that plays when the slide opens. Everything replays on entering the slide and on R.
- `preview.py` adds `&preview=1`, which jumps every animation to its end state for the contact sheet.
- Brand text in the top bar: `export DECK_BRAND="Your Channel"` or `top(chip, brand="...")`.
- Full worked example: `templates/example_build_slides.py` in this skill.

## Files
- `engine.css`: theme, layouts and every reusable piece (accent and warn colours come from the Deck call)
- `engine.js`: runtime. Right arrow or Space = next reveal or slide, Left = back, R = replay slide, F = fullscreen, N = speaker notes pop-up window (now + next slide, follows the deck; arrows work in it too), click right 70% = next
- `deck.py`: `Deck` class + piece functions
- `preview.py`: screenshots every slide fully revealed into one contact sheet

## Start a new deck
```python
#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, "<path to this skill>/deck")
from deck import *

d = Deck("Video Name: Slides", accent="#3ddc84")   # warn="#ff5a52" by default
d.add(top("Chip text") + head("Eyebrow", "Title with <em>accent</em>") + canvas(items(["One", "Two", "Three"])),
      note="What you say over this slide")
d.style(""" .my-diagram{...} """)                    # video-specific CSS only
d.build(Path(__file__).parent / "slides.html")
```
Then check it: `python3 <path to this skill>/deck/preview.py projects/<video>/slides.html`

## Reveals
- `data-s="N"` on anything = appears on the Nth right-arrow press. `s(N)` writes the attribute.
- Step counts are automatic (highest `data-s` on the slide).
- Default reveal is fade up. Things that style their own `.on` state carry `data-own` (checks, hotspots, highlights, custom diagrams).
- Jump to a state: `slides.html?slide=9&step=2` or `step=all`.

## Pieces
| Function | What it draws |
|---|---|
| `top(chip)` | brand + chip top bar (every slide) |
| `head(eyebrow, title, warn=)` | eyebrow line + H2 |
| `section(chip, "2 of 5", title, stat)` | big section card |
| `centered(html, mid=)`, `canvas(html)`, `caption(text, center=)` | layout wrappers |
| `split(left, right, mode="" / "one" / "even")` | 820px visual left, text right |
| `checks([(step, label, detail)], "good"/"bad")` | tick or cross rows |
| `browser(inner, url)` + `hotspot(step, l, t, w, h, good=)` | browser frame, boxes on a screenshot in % |
| `hl(text, step)` | green ring on real words in a mock page |
| `cmp2(bad_lbl, bad, good_lbl, good, notes)` / `col(...)` | before vs after columns |
| `items(labels, active=, reveal=)` | numbered list |
| `bignum(n, cap, warn=)` | one huge number |
| `cards([dict(n,h,c,u,step,tot,wide)], plus("+"))` | stat cards, a + b = c |
| `chips(labels, good=)` | tag chips |
| `steps([(title, text)])` | numbered step cards |
| `flow([html, (html, "code")])` | boxes joined by arrows |
| `intro(img, eyebrow, title, text)` | photo + intro |


## Rules that came from bugs
- Never add a reveal rule with higher specificity than `:where(...)`; use `data-own` for custom states.
- No `filter: drop-shadow` on round elements (draws a dark box). Use `box-shadow` with `border-radius`.
- Attach highlights to the actual text spans (`hl()`), not to absolute boxes laid over a mock page.

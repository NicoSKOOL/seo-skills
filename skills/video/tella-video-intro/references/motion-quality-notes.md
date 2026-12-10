# Motion quality notes

What makes a fully animated explainer intro feel high-end, from studying a well-produced motion-graphics YouTube video, and how much of it Tella Motion can do. Use it as a checklist when a plain card looks flat. Bring the ideas into your own look (`brand.json`); do not copy another channel's branding.

## What makes it feel high-end
1. A visual change every 1 to 2 s, each one landing on the noun being said (a name -> an avatar, "$10" -> a price tag, "32.4%" -> a bar).
2. Continuity, not cuts: one object becomes the next. A card's checks fill, the card drops into a funnel, the funnel drops tiles one by one, and the tiles stay and get re-coloured for the next lines. The same tile grid returns before every section, with that section's title filled in on its tile.
3. Anticipation before a number: empty chart, spinner, then the bar grows while its number counts up, the winner in the accent colour, the rest grey.
4. Real proof, rebuilt clean: actual blog or docs screenshots with a highlighter sweep on the exact phrase being read; terminals and apps redrawn as simple mockups.
5. Small instrument widgets: gauges with needles, rings that fill, a balance scale, timelines with dots, price tags.
6. One accent colour, plus green for pass and red for fail only. Everything else greys. Soft shadows, rounded cards, slight tilt on items flying in.

## What Tella Motion can do of this
- Bars growing, rings and gauges: shape scale keys, `addPath` + `trimPath` (the stat scene's trend line uses this).
- Highlighter sweep: a rect behind or over screenshot text, growing from 0 width anchored left.
- Continuity: keep nodes alive across scenes in one document and key position and scale into the new layout.
- Wiggle or loop: `setExpression` (spinner, idle float). Motion paths: `setMotionPath`.
- No native number counter: fake it with 6 to 8 stepped titles, each shown 2 to 3 frames.
- Transitions between sequence children: none, crossfade, push left/right/up/down only.

## Gotchas
- Shapes have no scaleY: grow a bar by keying `field:geometry/rect/rect/height` and `.../y` together.
- A key before a node's start is refused: start a title at the same time as the shape it drops with.
- Rotation keys must be in time order.
- `node.move` puts the node on top of its group: give index 0 (repeat, back to front) to restore paint order.
- Masks move with the node, so a masked roll still overlaps: use opacity keys for the hand-off.
- Group x/y offsets land about 60 px higher than the arithmetic says on a scaled group: check the render.

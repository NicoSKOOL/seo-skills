---
name: tella-short-edit
description: Use when you want a raw talking-head recording in Tella turned into a finished 9:16 short (Instagram, TikTok, YouTube Shorts), for example "edit this Tella video", "make the short from this recording", or a tella.tv link plus "edit it like the others". Cuts retakes and silences, builds animated full-screen graphic cards in Tella Motion, adds captions, tool logos and a comment CTA, and exports. Everything stays editable in Tella.
---

# Tella Short Edit

Raw talking-head take in Tella in, finished 9:16 short out. All editing happens through the Tella MCP (`mcp__tella__*`), so the result stays editable in Tella. No Tella agent credits are needed: cuts, Motion documents, captions and export are included on the Pro plan.

**Before the first run, read `config.md`** in this skill folder (copy `config.example.md` to `config.md` and fill it in) and `brand.json` (copy from `brand.example.json`). They hold your brand colours and fonts, your Tella source ids for the logo and icon sheets, your default CTA keyword and where exports are saved. If they are missing, ask the user for those values and offer to write the files. Wherever this file names a colour, the brand file wins.

Reference look (see "Looks" for the alternatives and "Brand kit" for your colours): light grey full-screen cards, heavy dark title, white card with rows, coral pills, tool logo in a dark corner tile, small white captions with black outline, green comment CTA pill at the end. Keep the id of your own first approved short in `config.md` as your reference example.

## Rules

- Duplicate the raw video first (`duplicate_video`). Never edit the original. The copy inherits the raw's link setting (often public): leave it unless the user asks, but mention it in the report.
- Every word on a card comes from what the speaker says, or is a clearly illustrative example row (keywords, URLs). Never invent a stat, a claim or a tool. Tell the user which rows are placeholders.
- When the speaker names a tool, show its real logo from the logo library (see "Logo library"). Not in the library: add it, or use the initial tile and tell the user. Never draw a logo.
- Each card gets a different entrance. Never repeat the same build on every card.
- Card to face is always a hard cut. A `spring` transition fades through the clip background and flashes its colour.
- Report honestly: frames are checked, audio is not heard.
- Every short gets its OWN signature visual idea, and every concrete noun the speaker says gets a visual on that word (learned after a 13-short batch all looked the same: "no special svg, no icons, no creativity"). See "Make every short different".

## Make every short different

**The hook illustrates the subject.** The first 3 s must show the concrete thing the short is about as an illustration: a website mock (browser frame, hero, nav, blocks drawing in), a phone, a Google result, a chat window, a dashboard. An abstract shape plus text (a ring and two lines of type) was rejected as "very dull" on the AI-websites 99 short. Shapes and counters can sit ON the illustration (a score ring on the site's corner, warnings popping on its sections), never replace it. Check it in the plan: "the hook shows ___ (the object), and ___ happens to it".

The approved fix, the reference hook for this rule: title visible at frame 0 over an empty browser window; an AI cursor with a sparkle types the URL and the page builds itself as the cursor passes (nav, hero, headline, buttons, card row) in 1.6 s with a typing sound; a Lighthouse score ring pops onto the browser corner; on the problem word the page dims, coral X badges pop onto the failing parts with ticks, the ring drains, a stroked crack runs across the page with a glitch, hard cut to face. Pattern to reuse: **build the subject, then break it on the speaker's words.**

Before building, write one line: "the signature idea of this short is ___" (an agent climbing a ladder, 439 dots turning grey except 11, a 2-second ring draining, bots bouncing off a lock). Then list the speaker's concrete nouns (agent, wallet, calendar, phone, town, bot) and give each one a visual on its word. Toolkit:
- **Icon library:** 82 Lucide icons x dark/coral/white/green on one sheet uploaded to your Tella (build it once, see "Logo library" for the upload steps; colours are set in `scripts/build_icon_sheet.py`). `python3 scripts/icon_cmd.py <docDur> <icon>.<colour>:<x>:<y>:<size>:<start>[:<nodeId>]` (`--list`). Registry `icons/icons.json`, rebuild with `scripts/build_icon_sheet.py <lucide icons dir>` (append names only, re-upload, update `tellaSourceId`).
- **Sound effects** (`add_sound_effect`, Tella presets): pop/press/tick, success, error, cha-ching, clock-ticking, notification-chime, keyboard-typing, deep-woosh, cyber-glitch. 4 to 8 key moments per short, plus the burst's ticks (counted as one moment): 10 to 18 effects total is normal. Ticks at 0.2, key moments 0.3 to 0.5.
- **Motion effects:** particles (confetti, sparks, dust) once per short at most; glow on the hero; trimPath to draw lines; fx.radialWipe timer rings; fx.linearWipe highlighter; chromatic aberration for "broken"; repeater for dot grids.
- **Face stickers:** an icon or short label during face sections (Motion doc without bg via `add_media_overlay` with `point {xPct: 0, yPct: 0}` and dimensions 1080x1920 (plain `{x, y}` fails with `point.xPct missing`), 1 to 2 s). 2 to 4 per short. On a 16:9 camera cover-cropped to 9:16 there is no room beside the head: place stickers on the wall beside the head (about x 130 to 290, y 560 to 720) or in the shoulder band (y 1170 to 1250); check the chin and jaw on a frame first or on the wall beside the shoulder, never over the face.
- **Mock UI:** chat bubbles with typing dots, phone frame, browser bar, checkout steps, Google listing, search result, calendar strip.
- **Counters** that count up, not static numbers. Vary card looks (one dark #1C1C1C card per short is fine).
The row card is one option among many, not the default for every section.

## Pacing and motion rules (from huashu-motion, Manim, Magic UI, HyperFrames, impeccable)

These rules draw on public motion references: huashu-motion, Manim, Magic UI, HyperFrames and impeccable. File names in brackets point to the part of those projects each rule comes from.

**1. Plan the energy curve before building** (huashu-motion `references/rhythm.md`). Write it as a line of beats with times, e.g. `0.0 hook card slams | 3.5 face | 6.0 tree grows | 9.8 BURST: 6 chips + ticks | 13.0 0.8 s stop | 13.8 payoff stamp + success`. Rules:
- Something visible moves inside the first 3 s, and frame 0 is never black or empty: the first card's title is static at frame 0 (animate what's around it). Every card's first frame at a hard cut shows the ground plus at least one element, never a near-black or blank frame.
- Something new at least every 4 s (a card, a sticker, a zoom, a counter, a stamp). A face stretch longer than 4 s gets a sticker or a punch-in.
- One BURST of 5 to 8 quick events (0.2 to 0.4 s apart, each with a tick/press) at about 37% of the length, or the first place the script allows it (the burst must sit on the words it illustrates; 40 to 60% is fine).
- Optional: one held stop of 0.5 to 1.6 s right before the payoff, then slam the payoff in.
- A flat line with one hit at the end is the "boring" shape. Reject it.

**2. Change at least 2 things at every boundary** (`rhythm.md` §4). Axes: shot size (wide card vs macro detail filling the frame), speed, ease family, density (1 object vs a 3x3 wall), ground colour (light vs dark). Each short has one light-to-dark ground flip and one macro card.

**3. The slide test** (`punch-up.md` §3). If a card could be a PowerPoint slide, rebuild it as one of: full bleed, macro (the changed detail fills the frame), objects in a row in space, all-at-once wall, or collision (two things hit, one breaks). Never the same shape twice in a row. Caption and pill positions stay fixed across cards.

**4. Land on the word** (`talking-head.md`, `library/techniques.md`):
- Start the entrance about 0.25 s before the cue word, so it settles as it is said.
- Counters finish about 0.35 s after the cue word.
- Expo-out lands visually at 30 to 40% of its duration: put the sound effect there, not at the start.
- About 1 package element per 4 s on face sections (restraint).

**5. Timing numbers** (huashu `techniques.md`, hyperframes `motion.md`, taste-skill `motion.md`, impeccable `animate.md`):
- Entrances 0.5 to 0.9 s. Exits 0.25 to 0.4 s (40 to 50% shorter). Feedback pops 0.1 to 0.15 s.
- Default ease: expo-out `bezier(0.16, 1, 0.3, 1)`. Bounce/spring overshoot only on physical objects (icons, stickers, logos). Never on text, opacity or colour, never on information cards.
- Stagger: words 60 to 120 ms, list items 40 to 80 ms, letters 15 to 25 ms, title lines 80 ms (whole title in under 240 ms). Stagger starts from the point of cause (where the arrow comes from), not always top-left.
- Anticipation: a 2 to 6% move backwards 0.12 s before a big move.
- Holds: once landed, a title stays dead still; a whole card may drift 1 to 3% linear so the frame isn't dead.
- Scale slam: 160% to 100% (130% for full-width words, or it leaves the canvas) with a 2 to 6 px shake decaying over 0.2 s, for the payoff or a stamp only.
- A card holds at least 0.5 s + 0.3 s per word on it. A static card dies after about 8 s; longer cards must build in stages.
- Blur-in, plain crossfades and decorative particles read as generic AI motion. Particles only when they mean something (sparks = success).

**6. Transform, don't replace** (Manim). Carry one object through the short and let it keep its colour as its identity: the "1 question" chip stretches into the tree root, the counter becomes the stamp, the logo tile moves into the next card. Morph 0.8 to 1.5 s ease-in-out. Use it at least once per short.

**7. Emphasis on stressed words** (Manim `indication.py`, huashu `kinetic-type.md`). Pick per word, never the same twice in a row:
- Indicate: scale 1.2 + accent tint, there and back, about 1 s.
- Circumscribe: trimPath a box or circle around it in about 0.6 s, then fade.
- Flash: 8 to 12 short lines burst from a point (the moment something lands).
- Wiggle: scale 1.1, ±3.6° rotation, 6 wiggles over 2 s (something broken or warning).
- Highlighter: linearWipe a coral bar behind the word in 0.3 s.
- Strike-through and replace: once per short at most.
- FocusOn: a dark full-frame rect with a radialWipe hole shrinking onto the point in about 1.5 s.
- Write: trimPath the outline first, then fade the fill in (DrawBorderThenFill), about 1 s.

**8. Card shapes from Magic UI** (timings from `registry/magicui/*.tsx`), all buildable in Motion:
- **Animated beam:** a curved line between two logo/icon nodes with a short bright dash travelling along it (trimPath with a short window, expo-out). For "data flows from GSC to Claude", "the connector links the bots to the profile".
- **Notification stack:** items spring in at the top every ~1 s and push the others down; old rows leave by fading out in place over 0.2 s (sliding them down crosses the caption band); group library icon/logo nodes with their row, masks move with the group (stiffness 350, damping 40 feel: fast in, no wobble). For reviews/leads/alerts arriving. Max 4 visible.
- **Number ticker:** counts fast then eases into the final number (spring, not linear). Replaces linear count-ups.
- **Word rotate:** one slot word swaps every 1.5 to 2.5 s with a 0.25 s ease-out ("works for plumbers / dentists / lawyers").
- **Typing:** match the speech (35 to 100 ms per character; a line said fast types fast), 1 s pause, blinking cursor (the Terminal look). Tella's typewriter runs at about 0.8 x the stagger you set: measure the real speed from 2 frames before keying the cursor, or key the cursor per line.
- **Ripple:** 3 to 5 rings 0.06 s apart, each fainter (a phone ringing, a notification).
- **Orbit:** logos circling a centre node, linear, slow (one lap over the card): "everything connects to X".

**9. Sketch cards (Rough.js)** for workflows and mechanisms, a good default diagram style. `node ~/.claude/skills/tella-short-edit/scripts/rough_card.mjs spec.json out_dir` renders each part of a hand-drawn diagram (boxes, arrows, labels) as its own transparent 1080x1920 PNG (spec in the script header). Upload them as one sprite or separate images, stack them as media nodes, and reveal each part with a linearWipe as the speaker names it (the pen moves fast into curves, slow at corners: wipe 0.4 to 0.7 s). Optional "boil": render with 3 seeds and toggle opacity every 2 to 3 frames. Use with the Sketch Notes look.

## Look: Glass Canvas (optional default, overrides the look rotation below)

If `brand.json` sets `"default_look": "glass"`, every new short uses the Glass Canvas look: one blue-lit drafting-grid canvas for the whole short, frosted glass cards with recreated UI (never screenshots), the face inside a retro 90s window (title bar text from `brand.json`, for example "you.exe") on a painted brush stroke in the accent colour, fully in frame (never cut off at the bottom), 1 to 3 word navy captions with one glossy keyword pill in the primary colour, a full-face CTA with handwritten "comment" + keyword pill, hard cuts only. Example fonts: Fraunces 800 for headlines and captions, Inter for card/UI text, Caveat for the handwritten word. The accent colour (example: orange `#F26A0F`, glossy) is the one hot accent: the face brush and the CTA keyword pill always, plus at most 1 to 2 key moments (the pain number or payoff word); all other pills use the primary colour. If Tella Motion has no Fraunces, say so and get as close as it allows. The full look spec lives in the **shorts-glass-build** skill (`references/glass-canvas-look.md`), which builds the same look in HyperFrames and is the better route for it; use this Tella Motion route only when the edit must stay editable in Tella. When the Glass look is the default, the seven looks below are kept for reference only.

## Brand kit (overrides every colour and font below)

Your brand colours and fonts live in `brand.json`. Where any colour, font or pill style later in this file conflicts, the brand file wins. The values in `brand.example.json` are an example blue kit, described here so you can see how a kit maps onto the cards:

- **Colours:** accent blue `#458DFF` replaces coral `#DE7356` everywhere; dark blue `#2E5EAA` for labels and text on light; light blue `#7FB1FF` for soft fills; pale row `#E6F0FF`, wash `#F5F8FD`, line `#DBE4F2`, ink `#0B1A33`. No greys, greens, tans or reds in UI (third-party logos keep their real colours).
- **Grounds:** light = white with soft blue edges (light vignette: `#FFFFFF` centre to `#CDE1FF` edges; a gradient rect if Tella Motion takes one, else `#F5F8FD`). Dark flip = navy `#102A57` / deep navy `#091731` with a `#2A62B8` glow.
- **Type:** use a font Tella Motion has (`list_motion_fonts`). Example: Inter 700 for titles (ending in an accent-coloured full stop) and Inter 300/400 for body. Bold caps labels in the label colour, 0.08em.
- **Cards and pills:** white cards radius 28 to 32 with soft shadow in the label colour at 16%, key row = solid accent with white bold text, other rows in the pale row colour with label-colour text. CTA pill = accent with white text. Icons: line icons in the accent colour (or white on the accent).
- **Captions:** keep white with black outline (readability over the face).
- **Looks:** the seven looks below keep their layout, type rhythm and motion character, but recolour to the kit: coral, acid `#DFE104`, `#FFD93D`, Terminal green and grey grounds all become kit colours. Grey default becomes the light vignette; Ink Poster, Acid Kinetic and Terminal use the dark ground. Fonts per look stay where Tella has them, but the kit's family is the default.
- **Motion (kit):** rise and fade in, about 1 s ease-out; stagger 0.15 to 0.35 s; held cards drift slightly, never a dead hold. For shorts pacing, shorten entrances to 0.4 to 0.6 s when a beat is under 2 s.

## Looks (rotate between shorts)

**Picking the look:** pick the look that fits the video's topic first (the "Use for" column), then rotate as the tie-breaker so two shorts posted back to back never share a look. Write the choice and the reason in the plan. The grey look (Step 4 table) stays the default layout, recoloured to your brand kit (section above). Every look uses the brand accent and an accent-coloured CTA pill. Pick one per short and write it in the plan; never use the same look on two shorts posted back to back. Only fonts Tella Motion has (`list_motion_fonts`): Archivo, Inter, Oswald, Space Grotesk (max 700), Montserrat, DM Sans, Roboto Mono, Caveat, Playfair.

| Look | Ground | Title | Pills / accents | Use for |
|---|---|---|---|---|
| Grey (default) | `#ECECEC` | Archivo 900 `#2A2A2A` | coral with `#111` text, dark `#3A3A3A` with white | anything |
| Ink Poster | `#141414` | Archivo 900 `#FAFAFA` | coral with `#111`, `#262626` with white | bold claims, the dark flip |
| Acid Kinetic | `#0B0B0B` | Oswald 700 caps `#FAFAFA` | acid `#DFE104` with black text, coral second | news, urgency |
| Neo Brutal Paper | `#FFFDF5` | Space Grotesk 700 `#111` | 4 px black borders + hard 8 px offset shadow, coral and `#FFD93D` with black text, ±2° tilt | lists, rankings, comparisons |
| Swiss White | `#FFFFFF` | Archivo 900, letterSpacing -0.04 | no white card, hairline dividers, coral as the only accent | one big idea, a quote |
| Terminal | `#0B0B0B` | Roboto Mono 700 `#7CE3A8` | brand green `#2FA36B`, typing + cursor | Claude Code, agents, prompts |
| Sketch Notes | `#FDFBF7` | Caveat 700 `#1F1F1F` | coral marker lines + ballpoint `#2D5DA1`, ±1° tilt, Rough.js shapes | workflows, mechanisms |

Within a short: one accent, one corner-radius system, one font family (plus Inter for small text). No gradient text, no eyebrow labels, no coloured bar down one side of a box, hard offset shadows only in Neo Brutal Paper.

## Phone safe area (HyperFrames `types/vertical.md`)

TikTok, Reels and Shorts cover the right edge (like/comment buttons) and the bottom (caption, username). On 1080x1920:
- All text, logos and icons inside **x 120 to 888, y 288 to 1248.** Background fills and decorative shapes may bleed past it.
- Captions in the band just below it: y 0.70 (about 1344 px). Nothing important below y 1450.
- In the split intro, y 0.70 lands on the face: blank the caption for the hook (the same words are on the card). `hidden: true` does NOT work (the next caption block is drawn from frame 0 instead): set those words' text to a zero-width space `"\u200b"` and put `breakAfter: true` on the last one. Side effect: they read blank in the subtitle file.
- Light grounds (grey, paper, Swiss White): white captions need help. A static dark plate shows as an empty grey bar in every gap between caption chunks: key the plate's opacity to the chunk times (fade in with the chunk, out after it), or switch the caption style to dark text for that stretch.
- The CTA pill sits at point 20/58 (20/55 covers the mouth on full-screen face sections).
- Minimum text 28 px; aim for at most about 5 words per line. Cut words rather than shrink them.
- Contrast: at least 4.5:1 for text under 40 px, 3:1 for big titles. White on coral (3.1:1) or white on green is only allowed at 40 px and up; pill labels use `#111` on coral.

Signature ideas that worked well on a 13-short batch (examples to adapt, not to copy): agent shopping flow (chat, store, cart +1, checkout steps, "Approve $129?" + cha-ching); rankings rollercoaster (jittering trimPath line over a date strip); phone chat where a bot answers from the GBP listing then a WHOOPS stamp + glitch; AI Overview with source chips sliding up + official-source stamp; week strip with THU pulsing + click counters; 439 dots fading grey except 11 green + sparks; 2-second radialWipe ring then LOST THE CALL; scoreboard face-off with count-up; bots bouncing off a lock with glitch + robots.txt typing; Google/AI-answer/chat mini UIs then a house building on one foundation; map pins + cloned town pages + eye-off + three X stamps; bot climbing a ladder rung per step; 9 warnings popping on a site + a Google title truncating to "...".

Gotchas learned on that batch:
- Tella-recorded raws often carry a screen track showing the teleprompter script. Never show it: camera-only fullscreen base layout, show the screen only during real demos (check frames).
- Turn the video's motion blur off: it smears a frame at cuts.
- Sound preset "pop" does not exist; use press, tick or toggle. Keep volume 0.2 to 0.5.
- The `repeater` effect crashes the Motion renderer (500 on every frame). Build grids from plain shapes or a round-dot dashPath line.
- Default glow washes small coloured shapes to white/yellow/cyan: screen mode, intensity about 0.35, threshold 0.5, or use dropShadow.
- Wipe keyframes only work through the long path `field:common/effects/0/effect/uniforms/completion/values/0`.
- Particles emit from the canvas centre by default: move the emitter onto the element.
- Keyframing a tile does not move its text/icons: animate them too, or pop the contents in after the tile lands.
- White icons vanish against a light wall: face stickers use dark/coral icons on a white disc, or a dark plate.
- In split intros never use slide presets (they cross the face): fades or pops.
- A card whose doc ends exactly at its slot end shows one black frame: make the doc slightly longer than the slot.
- Adding or moving a card layout can flip the next layout to `spring`: re-set `hardCut` and check `list_layouts`.
- Screen demos on 9:16: crop the screen to the content column, face box below, captions at y 0.88. Zooms that blow up the whole frame push numbers off-canvas; per-section crops work better for single numbers.
- Delete commands are not echoed in the batch result: verify with a frame.

## Gotchas from the v2 test edits (three shorts on the new rules)

Timeline and layouts:
- Lengthening a card layout: `update_layout` with only `durationMs` returns success and changes nothing when the next section is in the way. Move the next section's `startTimeMs` in the same batch.
- Silence cuts leave slivers: a card ending 20 to 140 ms before a cut shows a head jump. Work out where each cut lands on the playback timeline (raw time minus earlier cuts, or read `get_timeline` with words) and end cards exactly on the cut.
- Punch-in on a camera-only clip: `add_zoom` only works on screen footage. Use a time-ranged fullscreen layout with style `stretch` instead (and re-set `hardCut` on the next layout).
- `get_transcript` with `includeCut` returns SOURCE times, not playback times.
- A Motion doc placed with `add_media_overlay` and no `point`/`dimensions` lands as a small centred box: always pass `point {xPct: 0, yPct: 0}` and dimensions 1080x1920 (plain `{x, y}` fails with `point.xPct missing`).

Motion documents:
- `trim` on a group does not extend or shorten its children: trim every leaf node.
- trimPath keyframes: try `field:@e.<effectId>/effect/end`; if nothing moves, use the long path `field:common/effects/0/effect/end` (wipes always need the long path).
- linearWipe "wipes away": a reveal keys completion from 1 to 0. Angle 90 reveals right to left, -90 left to right, 0 top to bottom.
- Indicate/scale on a library logo is clipped by its cell mask: scale the tile or row that holds it. On full-width boxes use scale 1.1, not 1.2, to stay in the safe area.
- Motion shapes have no stroke: a bordered box (Neo Brutal Paper) = shadow rect + black border rect + fill rect inset 4 px, grouped.
- Real stroked lines: `addPath` with `paint: "stroke"` (cracks, arrows, underlines, cursor outlines).
- A moving "AI building it" cursor: a group of paths drawn around 0,0, keyframe the group's `x`, `y`, `opacity`; parts of a mock UI pop in as it passes (proven on a website-building hook).
- A dimming rect over a rounded browser frame lightens its corners: give it the frame's inner corner radius.
- No horizontal-only scale: to "grow from the left", keyframe the rect width instead of scale (`field:geometry/rect/rect/width`, also `/x`, `/y`, `/height`; key all four to morph a pill into a bar).
- `group` puts the group at its topmost member's stacking position: a node added between the members ends up BEHIND the group, silently. Add nodes that must sit on top after grouping.
- Trimming a title's start does not delay its text-animation preset: set the preset's own start.
- Roboto Mono has no "→" glyph (use ">"), and a line at exactly 0.6 em x characters still wraps: leave 5% width spare.
- Swiss White's letterSpacing -0.04 only for titles of 70 px and up; small lines use -0.01 to -0.02 or the word gaps collapse ("OFTHESEOBASICS").
- Archivo 900 caps run wider than 0.6 em per character: render one frame before trusting a row width.
- `spread` text animation leaves the safe area mid-entrance even when the settled text is inside: prefer `rise` near the edges.
- Silence check with ffmpeg: the source `.m3u8` from `list_sources` has no audio stream (audio sits in its own playlist whose segments lack the signed query). Download `<source>-audio-0000.mp4` + each `-NNNN.m4s` with the same signed query string, concatenate, then run silencedetect. Source time can run seconds ahead of clip raw time: align against the cut list first. `remove_silences` (faster) leaves breaths, false starts and non-word noise (seen up to 1.4 s): compare kept stretches against word times and check gaps with `get_audio_levels`; cut stretches with no words.
- Fonts: `list_motion_fonts` is the truth (slugs like `playfair-display`); there are more than the Looks table lists.

Sketch cards:
- `rough_card.mjs` writes one 1080x1920 PNG per part (31 uploads on one short). Pack them first: `python3 scripts/pack_sprites.py <out_dir>` crops each part, packs one `sheet.png` + `sheet.json` (sheet cell and canvas position per part). Upload the sheet once (one PUT) and place each part as a media node: x = canvas x minus sheet sx, y = canvas y minus sheet sy, width/height = the whole sheet's size, mask = the part's canvas box. To move or scale a part, wrap it in a group and key the group (keying the part is clipped by its mask). Proven on 21 parts.
- Brand-colour hachure fills make labels hard to read: use semi-transparent fills (`#DE735680`, `#2D5DA170`).

## Step 1: Look at the raw

`get_transcript` (view `text`) and one `get_clip_frame`. Note:
- Orientation. Phone camera raws often arrive sideways on a 16:9 canvas.
- Retakes (a line said twice: keep the last full take), the sections (one per numbered point or topic), and lines to drop (for Instagram, drop "link below" / "playlist below" lines).

## Step 2: Fix orientation and re-upload in pieces

**Upright camera raw (16:9, head up): skip the re-upload.** `duplicate_video`, `update_video` 1080x1920 + `defaultClipTransition: hard_cut`, one fullscreen base `add_layout` per clip, and `update_clip` background to a solid colour (the default image background shows through split intros). Then go to Step 3. Only sideways raws need the steps below.

Needed when the raw is sideways, and also the only reliable way to get footage in: uploads from some sandboxed machines are cut off at 60 s, so each upload must stay under about 18 MB.

1. `list_sources` gives the raw's signed `.m3u8` url.
2. Pick boundaries: about 0.3 s before the first word of each section (raw-recording seconds). Keep every piece under about 22 s.
3. Run:
   ```bash
   bash ~/.claude/skills/tella-short-edit/scripts/prep_footage.sh "<m3u8 url>" "<scratchpad>/raw" ccw 20.5 38.7 ...
   ```
   `ccw` when the head points right in the raw frame, `cw` when it points left, `none` when upright. Read `check.jpg` to confirm.
4. `create_source` (kind video, 1080x1920, the piece's duration) once per piece. Write the `uploadUrl`s, in order, one per line, to `<workdir>/urls.txt`, then `bash .../put_pieces.sh <workdir>`. Every line must print `200`.
5. `upload_clip` for each source in order, named by section. `delete_clip` the original sideways clip.
6. `update_video`: dimensions 1080x1920, `defaultClipTransition: hard_cut`.
7. `apply_video_edits`: one `add_layout` per clip with `layout: {kind: "fullscreen"}` and no times (sets the base layout; new clips default to a framed "middle" layout).

## Step 3: Cut

1. `get_transcript` per clip. `cut_clip_by_transcript` for retakes and dropped lines.
2. `remove_silences` mode `faster` on every clip.
3. Check the result (`get_timeline` include `words`): look for slivers left at clip starts and ends, and fix with `update_clip` `cuts` (raw-clip coordinates, full replacement set).
4. Tella's word timings drift around long pauses. When a word sits oddly far from its neighbours, check the piece with `ffmpeg -af silencedetect=noise=-35dB:d=0.12` and cut by time instead.
5. Target: speech nearly back to back. Total length is roughly the spoken time plus 10 percent.

## Step 4: Cards (Tella Motion)

One card per section, covering the section title and its first clause; cut back to the face for the rest. Plus an opener card over the hook and, where the script has one, a closing diagram.

Canvas 1080x1920. Build the first card with `create_motion_document` (pass `videoId`, width 1080, height 1920) and `apply_motion_editor_commands`; make the others with `duplicate_motion_document` plus `setTitle` edits. For a new video, duplicate is per video, so rebuild card one from this spec:

| Node | Type | Spec (safe-area version) |
|---|---|---|
| `bg` | fill | `#ECECEC` (or the look's ground) |
| `num` | title | "#1", Archivo 900, 150 px, `#6B6B6B` (4.6:1 on the grey), box x120 y300 w760, lineHeight 1 |
| `title` | title | 2 lines, Archivo 900, 92 px, `#2A2A2A`, box x120 y460 w768, lineHeight 1.05, start 0.1. Longer than 2 lines at 92 px: cut words |
| `shadow` | rect | x120 y718 w760 h520, `#0000001F`, radius 36, start 0.45 |
| `card` | rect | x120 y700 w760 h520, `#FFFFFF`, radius 32, start 0.45 (bottom edge 1220, inside the safe area) |
| `accent` | rect | x768 y640 w112 h112, `#2B2B2B`, radius 26, start 0.7 |
| `logo` | media | tool logo from the library: `logo_cmd.py <dur> <name>:782:654:84:0.7:logo` |
| `row1..4` | title | Inter 600, 36 px, `#1F1F1F`, left, box x160 w440, y 752 / 872 / 992 / 1112, starts 0.9 / 0.96 / 1.02 / 1.08 (60 ms stagger) or on the word that names each |
| `div1..3` | rect | x160 w680 h2 `#E4E4E4`, y 836 / 956 / 1076 |
| pills | rect + title | h54 radius 27, right edge at x860, y 750 / 870 / 990 / 1110; text Inter 800 28 px, letterSpacing 0.06, y = pill y + 12. Coral `#DE7356` with `#111` text for the problem or the highlight, dark `#3A3A3A` with white text for neutral. Start on the word that names them |

Make every node end at 5.5 s and set the canvas to 5.5 s; the layout's own duration cuts the card off. Keep everything important inside the safe area (x 120 to 888, y 288 to 1248) and the band below y 1290 empty: captions sit there.

Entrances, one set per card (rotate; never the same set twice in a row; all text on expo-out, no overshoot on text):
1. number pop, title `rise` by word (80 ms), card rises 40 px + fades in, rows `rise` by line (60 ms)
2. title `typewriter` by character (20 ms), card slideUp, rows `typewriter`
3. number slideDown, title `drop` by word, card slideRight, rows `slideLeft` (stagger from the logo tile side)
4. number slideLeft, title `spread` by character from center, card scale slam 160% to 100% with a 4 px shake decaying over 0.2 s, rows `rise`
5. title `rise` by line, card x keyframes 1080 to 0 expo-out with a 4% anticipation pull to the right first, rows draw on: a trimPath underline under each row, then the text fades in
6. transform-in: the previous card's hero object (logo tile, chip, counter) morphs into this card's accent tile, then title and rows `rise`
(Blur-based entrances are not used: blur reads as generic AI motion.)

Gotchas:
- `animate` pop writes scale keys. `removeKeyframes` on `scale` leaves the node stuck small: follow it with `setProperty scale 1`.
- A slide preset comes from the canvas edge. A card sliding down from the top crosses the title; slide from the side or bottom instead.
- `addMedia` fills the canvas: set `field:destination/x|y|width|height`, then `anchorX/anchorY` to the logo's centre before animating. `logo_cmd.py` does this for library logos.
- On the dark corner tile use a white version of black logos (`chatgpt_white`).

### Concept cards: show the mechanism, not a list

Before building any card, ask: is this point a *thing to do* or a *how something works*? A row card only works for the first. When the speaker explains a mechanism (fan-out queries, how AI picks a source, how a page slips, before vs after), the card must draw that mechanism. Two rows of text under "Write for fan-out queries" was rejected: it should show one question turning into many.

Pick the shape from what the speaker says:
- **One splits into many** (fan-out queries, one keyword to many pages, one task to many agents): tree card. `scripts/tree_card.py spec.json` (spec in its docstring): dark root bubble ("YOU ASK"), coral trunk that grows, 2 to 4 white branch chips popping in as the speaker talks, optional pill on every branch when the speaker says what to do with them ("ANSWER"). Proven in production.
- **Many feed into one** (AI reads directories, reviews, map pack, then decides): `scripts/converge_card.py spec.json`: source chips in a column (a `muted` grey one for "your website"), coral lines fading in to a dark AI node with a logo, pill on every source at the action line ("BE ON IT"). Proven in production.
- **Before / after or dropping** (pages slipping, clicks falling): two stacked states or a falling number/bar, keyed on the words.
- **Steps in order** (claim, verify, done): numbered chips joined by a line that grows step by step.

Fill the shape with the speaker's own example from the script or the long-form video it came from (for fan-out: one real question and its sub-questions), keep chips under about 28 characters, and tell the user which chip texts are paraphrased. A concept card may run longer (10 to 13 s) when it builds step by step with the speaker's words. When a card's layout gets longer, move the start of the face section after it too (`update_layout` startTimeMs), or the old section still cuts it short.

### Split intro

For the first 3 to 5 s of the hook, use a split screen instead of a full card: title on the top half, the face filling the bottom half. Then hard cut to the full opener card.
- Face: time-ranged `add_layout` `{kind: custom, subject: {point: {x: -314, y: 960}, dimensions: {width: 1707, height: 960}, corners: none}}` with `hardCut` (16:9 camera cover-fitted to 1080x960; adjust x if the speaker sits off-centre).
- Title: a Motion doc whose `bg` rect is only the top half (0..960), placed with `apply_video_edits` `add_media_overlay` (`motionDocumentId`) at full canvas for the same time range. A Motion doc plays in one place only; duplicate it to reuse.
- Gotcha: `update_layout` that changes `media` or `startTimeMs` can reset `transitionStyle` to `spring` (the card then slides over the face). Always pass `transitionStyle: "hardCut"` in the same call, and check `list_layouts`.

### Tool-row card (for "the tools I use" videos)

Same canvas and palette, no number, one row per tool:

- Title: Archivo 900, 112 px, y 300 (2 lines) or 128 px, y 400 (1 line).
- Card: x120 w840, y 640, height = rows x 140 + 24. Row top = card y + 40 + i x 140.
- Row: logo 84x84 at x170 / row top (anchor = centre), name Inter 700 46 px at x285 / row top + 14, optional pill at row top + 15 (green `#2FA36B` for "use this", coral for "not this", dark for a neutral role label).
- Text-only row: coral 22 px dot at x176 / row top + 31, text at x225.
- Tool with no logo file: dark 84 px tile (`#2B2B2B`, radius 20) with its initial in Archivo 900 44 px white. Tell the user which tools got a placeholder.
- Rows appear on the word that names the tool; pills land about 0.3 s later.
- Opener for these videos: big title plus a 4x2 grid of white 170 px tiles (x 155 + 200c, y 700 + 200r) with 110 px logos popping in 0.15 s apart.

Logos come from the logo library (next section), never from one-off uploads.

### Logo library

All logos live in one sprite sheet that you upload to your own Tella once, so a new video needs no logo uploads. No logo files ship with this skill (they are third-party trademarks): you build your own library.

- Registry: `logos/logos.json` (`tellaSourceId`, cell size, and each logo's cell). Preview: `logos/sheet_preview.jpg`. Masters: `logos/masters/`.
- Names: `python3 ~/.claude/skills/tella-short-edit/scripts/logo_cmd.py --list`. A useful starter set for AI and SEO content: Claude, Claude Code, ChatGPT (+ a white version for dark tiles), OpenAI, Gemini, Perplexity, Grok, Google, Search Console, Analytics, Maps, Ads, Sheets, Docs, Gmail, Bing, Lighthouse, WordPress, Webflow, Cloudflare, YouTube, Instagram, TikTok, X, Facebook, LinkedIn, GitHub, Notion, Tella, n8n, Zapier, Make, Vercel, Figma, Canva, Shopify, Stripe, Slack, plus your own products.
- Place logos by generating the commands, then pasting them into the card's `apply_motion_editor_commands` batch:
  ```bash
  python3 ~/.claude/skills/tella-short-edit/scripts/logo_cmd.py 6.5 ahrefs:170:680:84:0.8 claude:170:820:84:1.0
  ```
  (`<docDuration> <name>:<x>:<y>:<size>:<start>[:<nodeId>]`). It adds the sheet as a media node, scales it so the wanted cell lands on the box, masks everything else, and pops it in. Node ids must be unique per document.
- Missing logo: use the initial tile and tell the user. Site-icon logos from 180 to 256 px sources are fine up to about 120 px on screen, soft above that.
- Add a logo: put `<name>.png` or `.svg` in `logos/masters/`, append `<name>` to `order` in `logos.json` (append only, never reorder: cell numbers are baked into existing videos), run `python3 scripts/build_logo_sheet.py` (needs Pillow; SVGs are rendered with macOS `qlmanage`, so on other systems convert SVGs to PNG first), read `logos/sheet_preview.jpg` to check it, upload `logos/sheet.png` (`create_source` kind image with the sheet's width and height, one PUT), and write the new sourceId to `tellaSourceId`. Older videos keep the previous sheet.
- Where to get logo files: the brand's own press kit first, then `https://cdn.simpleicons.org/<slug>` (SVG) or the brand's site icon. If `config.md` names a folder of your own logo files, prefer those.
- Icon sheet: same steps with `scripts/build_icon_sheet.py <lucide icons dir>` (Lucide icons, ISC licence, from github.com/lucide-icons/lucide) and `icons/icons.json`.

Pattern that reads well: open each section on a 1 to 2 s face beat, then the card, so cards and face alternate. Avoid more than two cards back to back.

If `apply_motion_editor_commands` returns `fetch failed`, check `get_motion_document`: when `nodes` is empty nothing was saved, so resend the batch.

Place each card with `add_layout` (`media: {type: "motion", documentId}`, `transitionStyle: "hardCut"`, start and duration on the clip's playback timeline). `apply_video_edits` does not accept motion media. Then set the section that follows each card to `transitionStyle: "hardCut"` (`apply_video_edits` `update_layout`; ids from `get_timeline` include `layouts`).

## Step 5: Captions and CTA

- `update_video`: `captionsEnabled` and `subtitlesEnabled` true; `captionStyle` classic, text `#FFFFFF`, outline `#000000` width 0.12, shadow on, `maxWidth` 0.6; Inter 700, size 52; `captionGrouping` chunked, 1 line; position x 0.5, y 0.70 (inside the platforms' safe band; 0.78 sat under the TikTok caption area).
- Fix transcript words with `update_transcript_words` (tool names, numbers, a word lost in a cut). Do not change a word you cannot verify.
- CTA: `add_text_overlay` on the last line with the keyword from the script batch or `config.md`, e.g. `Comment "tools"`: Inter 800, 60 px, white on the brand CTA colour (60 px passes as large text), squircle, cornerRadius 60, padding 0.25, point 20/55, 648x130 (inside the safe area), intro `grow` with `overshoot` (a pill is a physical object, overshoot allowed).

## Step 6: Verify and export

1. `get_filmstrip` on the whole video with `subtitles: true` (about 24 frames): every card, every face section, the CTA.
2. `get_filmstrip` around each card-to-face cut at 30 to 40 ms steps: no colour flash.
3. **Pacing check:** lay the filmstrip against the energy curve from the plan. Flag any stretch over 4 s with nothing new, a first 3 s with nothing moving, and a missing burst.
4. **Card QA** (impeccable `motion-reviewer.md`, hyperframes `vertical.md`). For each card take 5 frames: just before, first animated, middle, last animated, settled. Check:
   1. Safe area: text, logos and icons inside x 120 to 888, y 288 to 1248. Captions not on top of card text.
   2. Contrast: 4.5:1 under 40 px, 3:1 for big titles. No white text on coral or green under 40 px.
   3. Size: nothing under 28 px, about 5 words per line max, title readable within 2 s.
   4. Hierarchy: one main element, at most 4 rows or chips, the first thing to move is the most important.
   5. Hold: on screen at least 0.5 s + 0.3 s per word; static cards under 8 s.
   6. Motion: one featured move per card, text has no overshoot, nothing still moving once landed, no brightness dip in a crossfade, no element lingering after its exit, no shadow snapping on or off.
   7. Variety: the entrance set and card shape differ from the previous card; the look differs from the last short posted.
   8. Consistency: one accent, one corner radius, one font family per short; no gradient text, no eyebrow labels.
   9. Truth: real logos only, every number from what the speaker said, placeholder rows flagged.
   10. Verdict per card: ship, fix or recapture. At most two fix rounds, then report what is still off.
5. `export_video` (`subtitles: true`, fps 30), `get_export_status`, download to the export folder in `config.md` (default `~/Downloads/<title> (Claude edit).mp4`).
6. Report: link, file path, length, the look and signature idea used, what was cut, which card rows are placeholders, the QA verdicts, and that audio was not heard.

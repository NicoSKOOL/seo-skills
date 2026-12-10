---
name: shorts-glass-build
description: Use when you want a raw talking-head take (a Tella link or a camera + screen recording) turned into a finished 9:16 short in the Glass Canvas look (frosted cards on a blue drafting canvas, face in a retro window on a brush stroke, word-by-word captions, comment-keyword CTA), built and rendered locally with HyperFrames, for example "build the short", "make the short in the glass style", "edit this take into a short". Use tella-short-edit instead when the edit must stay editable in Tella.
---

# Shorts Glass Build

Turns one recorded take into a finished 1080x1920 short in the Glass Canvas look, built and rendered locally with HyperFrames. No cloud render, no paid credits. About an hour per short.

**Before the first run, read `config.md`** (copy `config.example.md` and fill it in) and `brand.json` (copy `brand.example.json`). They hold your project folder, logo folder, where CTA keywords come from, your colours and your window title. If they are missing, ask the user for those values and offer to write the files.

**The look is defined in one place:** `references/glass-canvas-look.md`. Read it first, every time. It holds every token (canvas, layouts, fonts, colours, face frame, motion). This skill is the process; that file is the look. Your brand colours replace the default ones automatically: copy `brand.json` next to each project's `build.py`.

Scripts in this skill (set `S=~/.claude/skills/shorts-glass-build/scripts`):
- `prep.py`: crop the phone picture out of the Tella camera track, transcribe, flag retakes, cut them.
- `example_build.py`: the build script of the reference short. Copy it, keep the engine, replace the data.
- `make_brush.py`: generates the brush SVGs in your accent and primary colours.
- `sbs.sh`: optional side-by-side comparison video (`REF=<reference.mp4> OLD=<old edit> bash $S/sbs.sh out/<new>.mp4`, run in the project folder).

HyperFrames commands below (`check`, `snapshot`, `render`) mean `node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs <cmd>` (or the HyperFrames CLI however you installed it), run inside `hf/`.

## Steps

Needs `ffmpeg`, `whisper` (openai-whisper; `small.en` downloads on first use) and `node`. Check with `which ffmpeg whisper node` before starting.

**Times:** every time in `build.py` (`SHOTS`, `HOT` timing, `NO_CAP`, word fixes) is in EDITED seconds, meaning the timeline of `hf/assets/cam.mp4` after the cuts. Only `prep.py cut` takes original seconds.

1. **Project folder:** `<projects folder from config.md>/<topic>_short/`, with `<topic>` a short snake_case name (e.g. `losing_clicks_short`). Create `src/` and `out/`, copy `brand.json` in, then run `node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs init hf --skip-skills --skill=hyperframes` from the project folder. Init comes first, because later steps write into `hf/assets/`.

2. **Footage from Tella (read-only).**
   - `get_video` for the title and the script.
   - `export_video` with `granularity: tracks`, then poll `get_export_status` until it shows `completed`.
   - Download with `curl -L` from the completed status's URLs: camera track to `src/camera.mp4`, screen track to `src/screen.mp4`.
   - Never edit, cut or re-export the user's Tella project itself.
   - No Tella: put the camera file at `src/camera.mp4` and any screen recording at `src/screen.mp4` and carry on.
   - **No screen track:** cards show what the speaker says (named tools as real logos, their claims as words) plus any real numbers you pull. Data calls that cost credits (SEO data APIs and similar) need the user's yes first: name the calls, then ask. Without a yes or a number, a card shows no number at all; never estimate one. Skip step 4 and say so in the report.

3. **Prep the camera:** `python3 $S/prep.py scan <project>`. It prints the crop, the word count, and three kinds of flags:
   - `REPEAT`: a phrase said twice close together.
   - `ODD`: a zero-length, low-confidence or stretched word. This is how a retake whisper merged into one run shows up.
   - `PAUSE`: a long gap.

   For each flag, read the words around it in `src/cam.json` and check the audio level (the command is printed) to find where the first take ends and the second begins. Remove only real retakes and false starts.

   Then run `python3 $S/prep.py cut <project> 16.98-18.08 [more ranges]`, with ranges in ORIGINAL seconds. It writes `hf/assets/cam.mp4`, `hf/assets/voice.mp3` and `src/cuts.json`, and `build.py` reads the length and cuts from there.

4. **Real data from the screen recording:**

   ```
   mkdir -p src/sf && ffmpeg -i src/screen.mp4 -vf fps=1/2 src/sf/f%03d.png
   ```

   Look at the frames and write down every number, row, label, menu item and code string the cards will show. Cards are recreated UI with these real values. Never invent data. If a value is unreadable, leave it out.

5. **CTA keyword.** Use the keyword from the script batch (for example a `shorts-script` batch) or your ideas board for this take. If there is none, check your list of free resources (path in `config.md`) for one that matches the promise.
   - Nothing fits: build the CTA with the keyword the speaker says in the take, and report "needs a free resource" so the user can make one before posting.
   - The speaker names no keyword: use the fallback CTA from `config.md`.

6. **Shot list** in `<project>/SHOTS.md`, from the transcript in edited time. Columns: id, start, layout, what the card shows, what moves.
   - Cut every 1.6 to 5 s, on a spoken beat.
   - Shot 1 is the hook in layout A. The headline writes on, and a cursor drags the face window and brush open from its bottom-left corner. That motion is already in the `hook` scene of the example, so keep it.
   - Layout A (card + caption + face) when the speaker explains, B (card only) when the visual is the point, C (full face) for the last 3 to 5 s with the keyword. Mix them: at least a third of the shots are B, and A and B alternate rather than running 4+ of one in a row.
   - No keyword at all (step 5 gave only the fallback link): the C shot keeps the handwritten "comment" and an accent pill with the word said on the CTA line, and the report flags it for the user.
   - One thing moves per shot.

7. **Accent budget (count it).** Each short gets exactly:
   - the face brush (automatic)
   - the CTA keyword pill
   - one or two key moments, for example the pain number on a card or the payoff word as a `HOT` caption word

   A key moment counts once even when it appears on the card and in the caption at the same time. Everything else uses the primary colour.

8. **Assets:** into `hf/assets/`:
   - the brush: `python3 $S/make_brush.py hf/assets <accent_hex> <primary_hex>` (writes `brush_orange.svg`, the face-frame brush in your accent colour, and `brush_blue.svg`)
   - `fonts/fraunces-latin.woff2` and `fonts/caveat-700.woff2` (free from Google Fonts; download them yourself), or your own fonts (see the look file)
   - each tool's real logo, from your logo folder in `config.md` first, then the tella-short-edit logo masters if you have that skill, then the brand's press kit or `https://cdn.simpleicons.org/<slug>`. Never use a stand-in.

9. **Build:** `cp $S/example_build.py <project>/build.py`. Keep the engine: `COMMON`, the JS helpers, `face()`, `captions()`, `grid_svg()`, `write_root()`, `brandify()`. Replace the data:
   - `SHOTS`
   - every `S["id"]` scene: HTML in the 720x1280 design space, plus JS on the scene timeline in seconds from the shot start
   - word fixes in `load_words()`: delete the example re-timing, add this take's misheard words
   - `PILLS` (primary-colour keywords) and `HOT` (accent caption words)
   - `NO_CAP` (the spoken "comment X" range the CTA graphic covers)
   - the CTA keyword in `S["cta"]`
   - every example value: the hook card's numbers (404 clicks, 134k), the `NO_CAP` range (left as is it silently hides 55.85 to 57.25 s of captions), and the logo names

   Logos: `logo("reddit", ...)` picks `.png` or `.svg`, whichever is in `hf/assets/`.

   Run `python3 build.py`. It prints every caption group; read them for wrong words, bad splits, and too much primary or accent colour.

10. **Check and look.** In `hf/`:
    - Run `check --json`. It must show 0 errors. Expected warnings: safe-zone on the lower caption and face, `line_unread` on fast speech.
    - Run `snapshot --at <times> --no-end -o ../snaps`, picking for each shot its start + 1.2 s (or its end minus 0.2 s if the shot is shorter than 1.4 s). Read `contact-sheet*.jpg`.
    - Fix overlaps, overflow and anything off-spec, then check again.

11. **Render:** `render --fps 30 --quality high -o ../out/<topic>_glass_v1.mp4` (about 3 min for 60 s; run it in the background). Captions are burned into the render, so no separate subtitle file is needed. Open the file for the user.

12. **Report** in plain words:
    - what each shot shows
    - which moments got the accent colour
    - the CTA keyword and where it points (or "needs a free resource")
    - that it is voice only (no music or SFX)
    - that the caption and face sit in the lower zone where TikTok and Reels put their buttons

    Do not post. Posting is a separate step (for example the shorts-flow skill or `shorts-post`), and only when the user asks.

## Engine rules (break these and the render breaks)

| Rule | Why |
|---|---|
| Initial hidden state is the CSS class `h0` in the HTML, never `tl.set(..., 0)` | A zero-length set at 0 does not render on frame 0, so the element flashes |
| No `tl.call`, no `repeat:-1`; typing and count-ups use a proxy object with `onUpdate` | HyperFrames seeks frame by frame, and calls don't replay on seek |
| Caption words toggle `display`, not `opacity` | The group re-centres as each word lands |
| Brush and window share one wrapper (`#<id>-ff`, class `ffw`); the brush is never inside the window | The hook animates the wrapper; a brush inside the window paints over the frame |
| Brush SVG keeps `preserveAspectRatio="none"` | Without it the stroke shrinks to a thin strip in the middle |
| Fraunces comes from `assets/fonts/fraunces-latin.woff2` via `@font-face` | Only Inter and JetBrains Mono are bundled |
| Huge digits get `letter-spacing: 0` | In Fraunces, "34" touches at negative tracking |
| Selectors in scene JS are scoped (`#<id>-root .x`, ids `§name` become `<id>-name`) | Every scene shares one page at render time |
| No CSS filters on the camera video; scanlines and glare are overlays | HyperFrames contract (footage treatment goes through media-treatment) |
| Write files through `brandify()` | It swaps the default colours and window title for the ones in `brand.json` |

## Common mistakes
- Inventing numbers for a card when the screen recording was not read.
- Mixing in another look (the Tella Motion grey cards or the seven-look rotation of tella-short-edit): Glass Canvas is one consistent look for the whole short.
- Going over the accent budget (step 7): it stops meaning "look here".
- Face cut off at the bottom, or the face window moved off its spot (x 92, y 770, 536x440 in design space, framed head to neck).
- Rendering before looking at a snapshot of every shot.

---
name: talking-head-yt
description: Use when you want a long-form 16:9 talking-head YouTube recording (a Tella link or a raw file, usually 5 to 15 min) turned into a finished video with full-screen animated scenes, chips over the face and a recreated Claude window, for example "edit my YouTube video", "do the talking head edit", "animate my long-form video". Cuts happen in Tella, every second of the cut is rebuilt in HyperFrames and rendered to a local MP4. Not for 9:16 shorts (use tella-short-edit or shorts-glass-build) and not for click-through explainer decks.
---

# Talking Head YT

Raw talking-head take in, finished 16:9 video out: about 30% face, 70% animation or edited screen recording, something new every 2 to 4 s. Cuts happen in Tella; all animation is built locally in HyperFrames and rendered to MP4 (not editable in Tella afterwards).

**Before the first run, read `config.md`** in this skill folder (copy `config.example.md` to `config.md` and fill it in). It holds your project folder, the look you use, an optional reference project, an optional motion library and where the shot list goes. If `config.md` is missing, ask the user for those values and offer to write the file.

The lesson that shaped this skill: a first attempt that was edited like a short (4 small cards in 52 s, long bare face) was rejected. A long-form edit is planned as a whole video first, and approved, before anything is built.

**THE WHOLE VIDEO IS EDITED LOCALLY.** Tella is only for duplicate, cuts and caption fixes. Export camera and screen as separate TRACKS (`export_video` granularity `tracks`), build every second of the cut in HyperFrames (screen recordings go into brand windows with face and callouts; camera-only parts get full illustration scenes), render the full MP4 locally. Never animate only part of the video, never upload a rendered section back into Tella as a clip.

**THE LOCAL MP4 IS THE DELIVERABLE.** The edit ends with the mastered MP4 on disk. The creator watches it and uploads it to YouTube themselves. Do not upload the final video to YouTube or to Tella, and do not call `publish_to_social`.

## The gates (do not skip, do not merge)

1. **Cut** (Tella), then tell the user the new length and anything notable you cut.
2. **Shot list** for the whole video, approved by the user.
3. **Preview** of the first 2 minutes, approved by the user.
4. **Full render**, mastered audio (see Sound), then the user's notes on the local MP4.

## 1. Cut in Tella

- `duplicate_video` first; never touch the raw. Motion blur off.
- `remove_silences`, then cut retakes and false starts with `cut_clip_by_transcript` (word indices). Flag any cut that removes a joke or an opinion.
- Export 1920x1080 30 fps (`export_video`, poll `get_export_status`), download to `assets/talk.mp4`, re-encode with a keyframe every second.
- **Pauses tight. This is the one pause rule; any other skill in the pipeline points here.** Applies to every take, including one the creator trimmed themselves: the measurement decides, not who cut it. After the retake cuts: `remove_silences` mode `fast`, then `get_silences` with `minDurationMs: 400` and cut every one down to about 0.2 s with ONE `cut_clip` call (each range = silence start + 110 ms to silence end - 110 ms, so no word is touched). If `get_silences` returns nothing over 400 ms, nothing is cut. Only skip this when the user says in so many words to leave their pacing alone, and say in the report that it was skipped. On one 13:30 take this brought it to 12:50. Tella flags many seams as `clipped_word` afterwards; with the 110 ms margins these are usually false alarms, but tell the user to listen at the flagged times.
- **Timings come from Tella, not Whisper by default** (Whisper is heavy on a laptop and not needed). The Tella transcript with word timings is the single source for cuts, word cues, captions and chapters. `get_transcript` on the edited clip gives sentences and word times on the playback timeline with cuts applied, which is the export's clock for a single-clip video. Use `view: 'sentences'` for the whole cut, then the words view in narrow windows (`startTimeMs`/`endTimeMs`) where a reveal must land on a word. Tella's caption export (`get_captions_file`) is the same data as a file. Fix caption names first (`update_transcript_words`) so the text matches. Every cue lands on a word. Last resort only: if there is no Tella take and Tella cannot produce a transcript, ask the user before running a local Whisper pass.
- **Mouse events for the screen sections.** While the copy is open, save `get_mouse_events` (cursor positions and clicks on the same clock) to `data/mouse.json`. The screen rules in section 2 use it to place zooms.

## 2. Shot list

One table per section: Time | They say | On screen. Write it where the user can read and comment on it (a doc, a page, or `SHOT_LIST.md` in the project; see `config.md`). Targets:

- Face full frame about 30% of the runtime. Never more than 8 s of bare face; the longest face run always has chips.
- **A static screen counts exactly like bare face.** Never more than 8 s of screen recording with no zoom, highlight, callout or cut. "Bare face 0 s" means nothing if the screen sat frozen for minutes.
- Something new every 2 to 4 s in face and animation sections; at least every 8 s in screen sections.
- Add a **Mode** column (face / face + graphic / screen / cutaway). Every screen row names its zoom target or callout, so it can be checked against the build later.
- One chapter device that returns at every step, styled as the thing the video is about (for example the five steps as cards on a Notion-style board, finished ones moving to Done).
- Callbacks: bring an earlier graphic back, changed, instead of inventing a new one.

**Template library first (optional).** If `config.md` names a motion or scene library, pick from it before inventing a scene and note the template id in the shot list. Without one, start from the scenes in `templates/`.

The nine building blocks:

1. **Claude window**: recreated Claude Code session (logo header, typed prompt, spinner with token counter, rows streaming in, long text as grey bars). Every time Claude "does" something.
2. **Chapter board**: `templates/compositions/board.html`, variable `step`; each mount needs its own `data-composition-id`.
3. **Chips over face**: pill, icon tile, 3 to 4 of the speaker's words, row at y 902 to 1010 so the chin stays clear. Red tile for problems, green for positives (or your brand's equivalents).
4. **Face in a frame beside a list**: the root timeline scales `#face` into a rounded rect; a scene draws the list. Twice per video at most.
5. **Dim-to-lit rows**: cards arrive laid out and dim, each lights on its word.
6. **Metaphor scene**: one idea drawn large (counter, filter, week strip, star and boat).
7. **Framed real window**: a file or app in a Mac-style window, highlighter wipe on the sentence being said.
8. **Callback**.
9. **Live screen recording** (the real screen from the Tella screen track). Never dropped in as-is. Rules below.

### Screen sections

Why: in one render the screen layout was 81% of the runtime, shown at 73% size with an empty band under it, and five straight minutes had no zoom or callout at all. Four callout groups from the approved shot list were never built.

- **Show it large.** The screen sits in a brand window at 1728 px wide or more (96 px side margins), on the light vignette, the same in every video. No frozen shrunk layout, no empty band above or below: the window fills the height the aspect allows and anything left over is split evenly, or carries the callout row.
- **Face is small and gets out of the way.** A rounded box of about 300 px in a bottom corner, over the window edge. Move it to the other corner when the action is underneath it. Use the separate camera track; never Tella's baked composite and never its coloured background.
- **Zoom to the action.** Place zooms from `data/mouse.json` (Tella `get_mouse_events`): for each click cluster, and for each sentence where the speaker names a button, field, number or row, ease the screen to 1.4x to 1.8x centred on the cursor or the thing being talked about (about 0.5 s in, hold while it is discussed, ease back or move to the next target). If there are no mouse events for a clip, place the zooms by hand from stills at the word times. After the zoom the UI text being discussed is at least 24 px tall on the 1080 frame.
- **Something changes at least every 8 s:** a zoom, a move to a new zoom target, a highlight box or ring on the element, a callout pill, or a cut. A single pill never stays up longer than 12 s.
- **Callouts sit next to the thing** (ring or arrow on the button being clicked, highlighter on the line being read). Pills in the bottom row are for names and logos, 52 px bold like the chips over face.
- **Dead time goes.** Loading, model thinking and long scrolling are cut or sped up 4x to 8x with a small "sped up" tag.
- **Chapter device returns** at each new section inside a long screen stretch, not only in the animation parts.
- **Privacy.** List every client domain, email and account name visible in the screen track and blur what does not belong to the creator.
- In the generator, keep a `ZOOMS` list next to `PUNCH` (start, end, scale, x, y), built from `mouse.json` and word times, so a re-cut only needs fresh data files.

## 3. Build (HyperFrames)

Invoke the `hyperframes` skill first; it holds the render contract. Then:

- `init` the project, copy the kit of your look (`templates/default/` by default, see Look) plus `templates/compositions/board.html` in, write `SPEC.md` (see `templates/SPEC-example.md`).
- Root: `#face` holding the `<video id="talk">` at z 1, overlays (`o##`) at z 2, full-screen scenes (`s##`) at z 3. Face to graphic is a hard cut. The only moves on the footage are the shrink into the frame and hard-cut punch-ins (108 to 112%).
- One scene per file. Scene 1 gets built and shown as a 2-minute preview (`render --end 127`) before the rest.
- After approval, split the remainder between two parallel subagents, each in its own copy of the project folder, with: its own file prefix (`a##`/`oa##`, `b##`/`ob##`), its own sfx id prefix, its own marker comments in `index.html` (`<!-- PART A START/END -->`, `// PART A START/END`), no edits to the shared kit, one agent owning any shared scene (the board), and "do not render". Give each the shot list as a file and the section boundaries in seconds. Merge by copying new files and splicing the marked blocks; then run `check --json --range` per third (the full-length check times out on 6+ min) and render once.
- **Word-anchored cues.** Save Tella word start times to `data/words.json` (`{index: seconds}`; indices are stable across later cuts) and write every cue in `build.py` as `@N` (start of word N, made relative to the scene start by the generator) and scene bounds as `W[N]`. Re-tightening the cut then only needs a fresh `words.json`, not a re-timing pass.
- **Make it dynamic, not cards that fade in.** A first cut of one hook used library cards that rise and sit (word swap, timeline, logo grid, stop sign) and was sent back as not dynamic enough. What was approved instead:
  - **One object travels through the whole hook.** The thing the video is about (there: a SKILL.md card) is born in one scene and moves through the next ones: it bursts out of a collapsing agent fleet, flies out of a Claude window into a foundation box, then sits in the centre of an orbit of tool logos. Continuity reads as a story, not a slideshow.
  - **Build the old thing, then break it on the speaker's word.** A row of team role cards struck through and dimmed on "team"; 8 agent mascots fly in on "fleet", then get sucked into the centre and vanish on the line that replaces them.
  - **Numbers and data move.** A year rolls like a slot counter; a traffic line draws, a "Core update" marker drops and the line falls (no numbers, labelled "Illustration").
  - **Logos arrive on their name and connect.** Lines draw from the centre object to each logo as it is named; "practically any other" fills the ring with small blank slots.
  - **Something moves every second.** Fly-ins from scattered positions with rotation, idle bobbing, a slow orbit rotation, a pulse on the hero object, a burst ring on the reveal. Hard cuts between scenes, no bounce on titles.
  - **How:** custom scenes mount on any template (`tpl:'a01'`) and replace `.gfx` innerHTML in `fill`, then tween in `anim`; measure positions (`getBoundingClientRect`, `offsetLeft`) BEFORE creating any tween; use `immediateRender:false` on effects that start hidden (burst rings). Content area with face right is 1024 x 888 px.
  - Use this level of motion for the whole video, not only the intro.
- **Save new scenes back (optional).** If `config.md` names a scene library, add any scene built for this video that the library does not already have, as a template in the right group, checked with the face cam. Do this before reporting the edit as done.
- **Shot-list coverage check, before the full render.** Go down the approved shot list row by row: every row (every chip, callout, zoom and scene, screen sections included) has a matching scene, overlay or zoom in the build within 0.5 s of its time. Anything missing is built, or listed in the report as "not built" with the reason. Then scan the build for gaps: no stretch over 8 s in any mode without an entry.
- Verify from stills, honestly: one frame every 3 s of the render on a contact sheet (`ffmpeg -vf fps=1/3,scale=480:-1,tile=6xN`), read every tile. In screen sections, check that the text being talked about can be read on the tile's full-size frame.
- **Master the audio of every final export** (see Sound) before handing over. The mastered file is the deliverable.

## Look

The look lives in the kit files. Pick one in `config.md` and keep the tokens there in sync with the kit's `:root` variables. `brand.example.json` lists the default tokens in one place so you can swap them for your own.

- **Default: light blue kit (`templates/default/`).** Start every new video here: `kit.css`, `kit.js`, seven example scenes in `compositions/`, `index-example.html` for the face, optional brand bug and face-in-frame tween. Fonts are not included: put your own licensed font files in `assets/fonts/` as `title-light.ttf` and `title-bold.ttf`, or delete the `@font-face` rules and the stack falls back to Helvetica / Arial.
  - Colours: blue #458DFF is the hero (highlights, active rows, icons), dark blue #2E5EAA (labels, text on light), light blue #7FB1FF, black titles, white cards. UI blues: pale row #E6F0FF, wash #F5F8FD, line #DBE4F2 (placeholder bars), border #D7E2F2, muted #7D90B0, slate #4F6386 (body), ink #0B1A33. No greys, greens, tans or reds in UI; third-party logos keep their real colours.
  - Background: the light vignette (`.k-light-bg`, white centre, soft blue edges). Dark navy with a blue glow (`.k-dark-bg`) only for a title card or when white cards must pop.
  - Type: bold 700 titles (96 px and up, -0.02em, ending in a blue full stop), light 300 for body (44 px, #4F6386), bold caps label above every title (38 px, 0.08em, #2E5EAA). Minimum 28 px.
  - Shapes: white cards radius 28 to 32 with the soft blue shadow, tiles 14 to 20 with bevel, pills fully round, line icons stroke #458DFF 1.6. Key row = winning row (fill #458DFF, white bold text); others #E6F0FF with #2E5EAA text. One lit element per frame, the rest dims to about 35%.
  - Chips over face: white pill, pale-blue round logo tile, 52 px bold black; the key chip is solid blue. Row y 896 to 1012. No dark scrim.
  - Face in a frame: 52% width at left 96, 28 px radius, 4 px #458DFF ring with soft blue shadow; list on the right.
  - Brand bug (a small name plate top-left over face shots) is optional and off by default.
  - Motion: rise 54 px + fade over 1 s, power2.out; stagger 0.15 to 0.35 s; idle drift on held cards (`KIT.drift`, about 3 px and 0.7 deg, seeded); exit = fade + small blur 0.3 s; typing 0.035 s a letter. Titles land per word. No bounce. No burned-in captions.
  - Claude windows still to restyle on first reuse: white window, wash header, ink mono text, blue spinner and bullets.
- **Alternative: navy / cyan kit (`templates/navy/`).** Kit files, six premium scenes and `index-snippets.txt` for the brand bug and face-in-frame tween.
  - Tokens: navy #060A18 base, surface #0D1530, hairline rgba(140,170,230,.14), cyan #34D6F7 (text accents, lit edges), azure #2E7BFF (fills), cyan-soft #8BD1FA, success #2FD18B / #14C476, danger #FF5C7A. Montserrat 900 titles (-0.02em), Montserrat UI, JetBrains Mono for eyebrows and Claude windows.
  - The Claude windows use the brand cyan/azure too (bullets, spinner, stamps). Only the real Claude logo image keeps its own colour.
  - Background: navy, 96 px grid fading out toward the edges, one soft azure glow from the top, gentle vignette.
  - Fill the frame: content across about 88% of 1920x1080 with 96 px margins; UI labels 44 px and up, titles 96 px and up. No dead lower third.
  - Every title gets a mono uppercase cyan eyebrow above it ("STEP 1 OF 5", "IN THIS VIDEO", about 36 px) and its key word in the cyan-to-azure gradient (`.k-grad`).
  - One lit element per frame (`.k-lit`: cyan hairline, soft 40 px cyan glow, white text); everything else dims to about 35%.
  - Number and icon tiles: `.k-tile`, azure-to-cyan gradient, 14 px radius, lighter top edge. One icon style, 2 px rounded strokes.
  - Chips over face: navy glass pill, cyan hairline, gradient icon tile, 52 px Montserrat 700, a dark scrim over the bottom 28% that fades in with the chips. Row y 902 to 1010.
  - Face in a frame: about 52% of the width, 28 px radius, 3 px cyan-to-azure ring with soft glow.
  - Brand bug: a three-bar mark plus your brand name top-left on a small dark glass plate, over face shots only (`#brand-bug`, z between face and scenes). Change the text in `index-snippets.txt`.
  - Tiles and lit cards switch through CSS variables (`--on`, `--edge`, `--lit`) tweened by GSAP, not `backgroundColor`/`borderColor`.
  - Known fixes to make in the templates on first reuse: Claude window text sits in the top half (shorten the window or enlarge the text), Now/Done board columns look flat.
- **Old palette v1 (`templates/kit.css`, `kit-b.css`, `compositions/`):** canvas #0D0D0D, cards #1A1A1A, coral #DE7356, Archivo Black + Inter. Kept for reference; `scripts/retheme.py <src> <dst> A|B` converts a v1 project to the navy kit mechanically (colours and fonts only, not the premium layout).

## Sound

- **Effects policy: `references/sfx-policy.md`. Read it before placing any sound.** In short: clicks, pops and other minor sounds only, on visible actions. NEVER an impact, bass hit or beat-drop sound. No music unless the user asks. You supply the sound files.
- Working volumes until the policy says otherwise: tick 0.22 on light-ups, key 0.16 on typing, pop 0.24 on chips, whoosh 0.25 to 0.3 once or twice.
- **Master every final export:** run `python3 ~/.claude/skills/talking-head-yt/scripts/master_audio.py <render>.mp4` (targets -14 LUFS integrated, -1 dBTP; writes `<render>_mastered.mp4` + a loudness JSON, video stream copied untouched; `-o` picks the output path) and `python3 ~/.claude/skills/talking-head-yt/scripts/check_sfx.py <hf>/index.html` to catch banned or crowded effects, then hand over the mastered file, not the raw render. Unmastered HyperFrames renders typically measure -21 to -24 LUFS, about 8 dB quieter than YouTube plays at. Previews can skip mastering; the final never does. Put the measured loudness in the report.
- Sound is placed by word timing and cannot be heard by the agent: say so every time.

## Content rules

- Chips and scene text use the speaker's words or close paraphrases. List every made-up label and paraphrase in the report so the user can veto.
- Typed prompts in Claude windows that the speaker did not say are illustrative: flag them.
- No invented numbers, revenue or project names. Placeholders ("Priority 1", "a number", "a date") or skeleton bars.
- Real logos from files only (`assets/logos`, the tella-short-edit logo library if you have it, the product's own repo or press kit). Never draw a logo.
- No em dashes in on-screen text.

## Report at each gate

Scene list with start times, the face / in-frame / animation / screen split per section, the longest stretch with no visual change in each mode (bare face and static screen both have the 8 s limit), screen seconds with a zoom or callout active, shot-list rows built versus not built, text that is not the speaker's words, weak spots you can see, the mastered loudness, the path of the final local MP4, and what was verified (stills) versus not (motion, sound). The final gate ends there: no upload.

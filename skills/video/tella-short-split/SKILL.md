---
name: tella-short-split
description: Use when someone wants a raw talking-head recording in Tella turned into a 9:16 short in the "split" style (face in a box at the bottom, dark UI cards on top, a cutting-mat background, one-word captions and a comment-keyword ending), for example "edit this short in the split style", "make it like a tool-stack reel", or a tella.tv link plus "split layout". Builds everything in Tella Motion through the Tella MCP so it stays editable in Tella.
---

# Tella Short Split

A 9:16 short style for "the tools I use" and list-style talking-head videos. The look:

- **Background:** a green cutting-mat background (grid, ruler ticks, protractor arcs). Rebuild it in any colour with `scripts/make_mat.py`.
- **Face box:** the creator in an 858x600 box at the bottom, with white selection-frame handles.
- **Top card:** a dark UI card per section with a white selection frame. Tool rows have logos on white plates and status pills (green / red / grey / yellow). A yellow focus box plus cursor jumps to each row as it is named.
- **Captions:** one big white word at a time, between card and face.
- **Ending:** full-screen face, handwritten "comment", and a green pill with the keyword.

Everything stays editable in Tella. No Tella agent credits are needed.

## Setup (first run)
1. Tella MCP server connected.
2. Upload the two assets once: `create_source` (kind image) for `assets/mat_green.jpg` (1080x1920) and `assets/cursor.png` (90x130), PUT each file to its `uploadUrl`, then copy `assets/assets.example.json` to `assets/assets.json` and paste the two sourceIds.
3. Logo sheet (recommended): see `logos/README.md`. Without it, rows use the `initial` tile or a `dot`.
4. Python 3 with `pillow` (only for `make_mat.py` and the logo sheet), `ffmpeg`/`ffprobe` and `curl` (only for sideways raws).

## Rules

- Duplicate the raw video first (`duplicate_video`). Never edit the original. The copy inherits the raw's link setting (often public): leave it unless asked, but mention it in the report.
- Every word on a card comes from what the creator says, or is a clearly illustrative example row (keywords, URLs). Never invent a stat, a claim or a tool. Tell them which rows are placeholders.
- When they name a tool, show its real logo from the logo sheet. Not in the sheet: add it, or use the initial tile and tell them. Never draw a logo.
- Each card gets a different entrance. Never repeat the same build on every card.
- Card to face is always a hard cut. A `spring` transition fades through the clip background and flashes its colour.
- Report honestly: frames are checked, audio is not heard.

## Step 1: Look at the raw

`get_transcript` (view `text`) and one `get_clip_frame`. Note:
- Orientation. Phone or camera raws sometimes arrive sideways on a 16:9 canvas.
- Retakes (a line said twice: keep the last full take), the sections (one per numbered point or topic), and lines to drop (for Instagram, drop "link below" / "playlist below" lines).

## Step 2: Orientation and clips

**Upright raw (head up): no re-upload.** `duplicate_video`, `update_video` 1080x1920 + `defaultClipTransition: hard_cut`. Then go to Step 3.

**Sideways raw:** re-upload it upright, in pieces.
1. `list_sources` gives the raw's signed `.m3u8` url.
2. Pick boundaries about 0.3 s before the first word of each section (raw-recording seconds). Keep every piece under about 22 s (uploads can time out on large files; each piece should stay under about 18 MB).
3. Run:
   ```bash
   bash <this skill>/scripts/prep_footage.sh "<m3u8 url>" "<workdir>/raw" ccw 20.5 38.7 ...
   ```
   `ccw` when the head points right in the raw frame, `cw` when it points left, `none` when upright. Read `check.jpg` to confirm.
4. `create_source` (kind video, 1080x1920, the piece's duration) once per piece. Write the `uploadUrl`s, in order, one per line, to `<workdir>/raw/urls.txt`, then `bash <this skill>/scripts/put_pieces.sh <workdir>/raw`. Every line must print `200`.
5. `upload_clip` for each source in order, named by section. `delete_clip` the original sideways clip.
6. `update_video`: dimensions 1080x1920, `defaultClipTransition: hard_cut`.

## Step 3: Cut

1. `get_transcript` per clip. `cut_clip_by_transcript` for retakes and dropped lines.
2. `remove_silences` mode `faster` on every clip.
3. Check the result (`get_timeline` include `words`): look for slivers left at clip starts and ends, and fix with `update_clip` `cuts` (raw-clip coordinates, full replacement set).
4. Tella's word timings drift around long pauses. When a word sits oddly far from its neighbours, check the piece with `ffmpeg -af silencedetect=noise=-35dB:d=0.12` and cut by time instead.
5. Target: speech nearly back to back. Total length is roughly the spoken time plus 10 percent.

## Step 4: Split layout on every clip

Per clip:

1. Set the background and frame style:
   ```
   update_clip background {type: image, sourceId: <matSourceId>}, corners none, borderStyle none
   ```
2. Base layout, in ONE `add_layout` call with geometry and crop together, no times:
   ```
   layout {kind: custom, subject: {point: {x: 111, y: 858}, dimensions: {width: 858, height: 1525}, corners: none}}
   crop {top: 560, bottom: 605, left: 0, right: 0}
   ```
   This shows the footage at 858x600 with its top edge at y 1320, bleeding off the bottom.

How the custom box works:

- `dimensions` are for the UNCROPPED footage: 858 wide by 858 x 1920/1080 = 1525 tall.
- The visible cropped part is centred in that box. For a visible height V and a top edge at T: `point.y = T + V/2 - 1525/2`.
- Choose the crop so the head sits in the top third of the box. Keep `1920 - top - bottom = 755` for a 600 px window. Check with `get_clip_frame`.
- Changing the crop later with `update_layout` re-fits the width (it can jump to over 2000 px wide). Always send geometry and crop together, or resend the geometry after a crop change.

Other mat colours: `python3 <this skill>/scripts/make_mat.py out.png "#1E3A8A"`, upload it and use its sourceId instead.

## Step 5: Cards (one transparent Motion overlay per clip)

1. Write a spec file, a JSON list, one card per clip. Full field list in the docstring of `scripts/split_card.py`. Card types:
   - **rows:** title above, 1 to 5 rows. Each row is a `logo` (sheet name), an `initial` (letter tile for a missing logo) or a `dot` (yellow bullet for a non-tool point). Optional `sub` (mono grey line) and `pill` + `tone` (green / red / grey / yellow).
   - **stat:** big number + growing green bar + label, with optional `logos` strip popping in one by one (opener) and optional `kicker`.
   - **`at`** = seconds on the clip timeline when the row appears: the start of the word that names it (`get_timeline` include `words`).
   - **`focus`:** `[[row, seconds], ...]` moves the yellow box and cursor to each row as it is named.
   - **`entrance`:** rotate 0..4 per card, so each card enters differently. The five entrances are:
     - pop
     - slide in from the left
     - slide in from the right
     - scale + fade
     - quick pop
   - **`dur`:** the clip's duration in seconds.
2. Generate the commands:
   ```bash
   python3 <this skill>/scripts/split_card.py spec.json > cards.jsonl
   ```
   One JSON command array per line.
3. Per card:
   - `create_motion_document` (videoId, 1080x1920).
   - `apply_motion_editor_commands` with that line.
   - If it returns `fetch failed`, check `get_motion_document`. If `nodes` is empty, resend the batch.
4. Place all cards in one `apply_video_edits` batch, one entry per clip:
   ```
   add_media_overlay {clipId, motionDocumentId, startTimeMs 0, durationMs <clip ms>, point {xPct 0, yPct 0}, dimensions {width 1080, height 1920}}
   ```

Layout zones:

- Title: y 200.
- Card: y 380 to at most about 1015 (5 rows).
- Captions: about y 1150.
- Face box: y 1320 down.

Keep cards to 5 rows. Tool names over about 18 characters wrap, so shorten them ("Bing Webmaster").

Motion gotchas:

- **No stroke on shapes.** Outlines and handles are thin rects, which `frame()` does.
- **No `scaleX` / `scaleY`.** Grow a bar with `field:geometry/rect/rect/width` keyframes, and scale with `scale`.
- **No slide-up for the card.** `animate slideUp` comes from the canvas bottom and sweeps across the face box. Slide sideways instead.
- **Focus box and cursor.** These move with `y` keyframes, as offsets from where they were drawn.
- **Logos sit on white plates,** so black logos (ChatGPT, OpenAI, GitHub) need no white variant here.

## Step 6: Ending, captions, CTA

- **Last clip:** the card covers the first sentence. Then add a time-ranged `add_layout {kind: fullscreen}` with `hardCut` from the CTA line to the clip's end.
- **CTA,** as two text overlays in one `apply_video_edits`:
  - Caveat 700, 110 px, white, text "comment", point 15/69, 756x140, subtle shadow. Fade intro plus `blur_slide_up` by letters.
  - Inter 900, 84 px, white on `#1F9D55`, regular corners radius 10, padding 0.2, text `"KEYWORD"` in caps, point 27/77, 497x130, deep shadow. Starts about 0.45 s after "comment", with a `grow` intro (scale 0.4, overshoot 0.7).
  - The keyword is the one the creator uses for their comment-to-DM automation; ask if it is not in the script.
- **Captions,** via `update_video`:
  - `captionGrouping: singleWord`, Inter weight 800, size 76.
  - Position x 0.5, y 0.6.
  - Style `classic`: white, outline off, shadow `#00000099`, maxWidth 0.9.
- Clip-to-clip transitions must be hard cuts (`defaultClipTransition: hard_cut`).

## Step 7: Verify and export

1. `get_filmstrip` with `subtitles: true` at one time inside each clip, plus 3 frames of the ending.
2. `get_filmstrip` at clip boundaries (about 40 ms steps): no flash, and no card sweeping over the face.
3. `export_video` (subtitles true, fps 30), then `get_export_status`, then download from the `downloadUrl` it returns to `~/Downloads/<title> (split edit).mp4`.
4. Report:
   - the link, the file and the length;
   - placeholder rows (initial tiles, paraphrased row labels);
   - that audio was not heard.

## Known limits

- **Caption font:** Tella captions use one font, so tool names cannot switch to a second highlight font inside the caption; names show in the card instead.
- **No real screenshots:** the cards are built UI cards. To use real screenshots, capture the page (any browser screenshot tool), upload it (`create_source` image) and `addMedia` it inside the card box with a mask.

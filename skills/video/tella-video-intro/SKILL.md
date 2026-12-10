---
name: tella-video-intro
description: Use when someone has recorded a long-form (16:9) YouTube video in Tella and wants an animated intro over the hook, says "do the intro", "animate the intro", "make the intro like the last one", or shares a tella.tv link for a 16:9 video plus "intro". Also for animated cards over any other list-like moment in a long-form video, and for numbered chapter cards. Builds everything in Tella Motion through the Tella MCP so it stays editable in Tella.
---

# Tella Video Intro

The first 20 to 30 seconds of a long-form video: the creator's face for the first line, then full-screen animated cards where every element lands on the word they say, then a hard cut back to their face. Built in Tella Motion through the Tella MCP, so it stays editable in Tella. No Tella agent credits are used.

**Example style (the default in `scripts/intro_cmd.py`):** soft radial light grey background, heavy Archivo headline with a dark-to-grey ramp revealed word by word, white tiles with real logos, one accent colour (coral), slow push-in on every scene, motion blur on every pop, scenes fading into each other. Change colours and fonts in `brand.json` (copy `brand.example.json`).

For 9:16 shorts use a shorts editing skill instead (for example `tella-short-split` from NicoSKOOL/seo-skills).

## Setup (first run)
- Tella MCP server connected.
- `brand.json` in this skill folder (optional; without it the example style is used).
- Logo sheet (optional but recommended): see `logos/README.md`. Without it, items use drawn icons or the label's initial.
- Python 3 (standard library only for `intro_cmd.py`).

## Rules

- Duplicate the raw first (`duplicate_video`). Never edit the original. For a test, duplicate only the first 100 s (`startTime`/`endTime`).
- Every word on a card is a word the creator says in the hook. Never add a claim, number or tool they did not say.
- A named tool gets its real logo from the logo sheet (`python3 <this skill>/scripts/logo_cmd.py --list`). A generic thing (rank tracker, AI search) gets a drawn icon. Tell the creator about any stand-in (for example a map pin standing in for a business profile).
- Draw the thing they name. A person gets the `person` icon, an AI agent the `agent` robot, a rank tracker `bars`. The `spark` is only for "AI" in general: a generic shape where a specific picture exists reads as unfinished.
- One accent item per scene: the one the sentence is really about.
- Card in and card out are hard cuts.
- Report honestly: frames are checked, audio is not heard.

## Step 1: Find the hook and tighten it

1. Resolve a share link to its id: `curl -sL <link> | grep -oE 'vid_[a-z0-9]{20,}' | head -1`.
2. `duplicate_video`, then `remove_silences` mode `faster` on the copy.
3. `get_silences` with `minDurationMs: 150`. In one `cut_clip` call, cut every silence of 180 ms or more down to 120 ms (keep 60 ms each side). This is the "snappier" pass.
4. `get_transcript` (words view) for the first 40 s. All later times come from this, after the cuts.

## Step 2: Choose the scenes

The card starts on the first word of the list or claim (usually 1.5 to 2.5 s in, so the creator's face opens the video) and ends when the hook's setup ends. Aim for 15 to 25 s of card, 2 or 3 scenes.

| They say | Scene | Notes |
|---|---|---|
| "N places / tools / steps: A, B, C..." | `tiles` | Headline is the count phrase in caps. One tile per item, on its word. 3 to 6 items. |
| "things like X, Y and Z" | `chips` | Logo plus name in a row. 2 to 4 items. |
| A routine nobody keeps up, with a punchline | `checklist` | Window of unchecked rows, small line, big line, accent pill on the punchline. |
| One number ("clicks fall about 38%") | `stat` | Small grey line for the context, the number huge in the accent colour on its word, a label, optional pill for the follow-up clause. The number is theirs, as spoken. When it is a rise or a fall, set `"arrow": "down"` or `"up"`: an arrow drops in beside the number and a trend line draws behind it. |
| "X or Y" ("recommend you or your competitor") | `versus` | Headline, two white cards, accent OR between, each on its word. |
| "not A, they are B" | `tiles` with 2 items | A gets a grey icon, B is the accent one. |

An item's `at` is the start of the first word that names it, minus about 0.1 s. A scene's `at` is the first word of its sentence. Give the last item of a scene at least 1 s on screen: start the next scene later if needed.

A hook can take more than one card block. When a sentence between two blocks has nothing to show (a direct "if you're like most businesses..." line), cut back to the face for it and start a second block after: one spec and one Motion document per block. A stretch of 5 s or more of face between cards is good pacing, not a gap to fill.

If they recorded over slides, the cards cover those slides for the hook. That is intended: the slides return when the hook ends.

If the hook has none of these shapes, say so and propose what would fit before building. A new scene type goes into `scripts/intro_cmd.py` as a function, not as hand-written commands. For ideas on richer motion, read `references/motion-quality-notes.md`.

## Step 3: Build

Write the spec (format and a full example are in the docstring of `scripts/intro_cmd.py`; all times are clip seconds), then:

```bash
python3 <this skill>/scripts/intro_cmd.py <workdir>/spec.json <workdir>
```

It writes `batch_N.json` and prints the document duration and the layout timing.

1. `create_motion_document` with `videoId`, 1920x1080.
2. `apply_motion_editor_commands` once per batch file, in order.
3. `get_filmstrip` on the document (one frame after each item's time, `tileWidth` 480). Fix the spec and rebuild in a new document if a headline wraps, a row overflows or an item is missing.

## Step 4: Place

1. `add_layout` `{kind: "camera-only", style: "fullscreen"}`, `hardCut`, from 0 to the end of the hook (the last word before the video proper starts).
2. `add_layout` with `media: {type: "motion", documentId}`, `hardCut`, at the printed start and duration.
3. `list_layouts`: set every section that starts where the card ends to `hardCut` (`apply_video_edits` `update_layout`). A `spring` there flashes the clip background.

## Step 5: Verify and hand over

1. `get_filmstrip` on the video: one frame per item about 0.2 s after its word, plus 40 ms steps across the cut in and the cut out.
2. `export_video` (fps 30), poll `get_export_status` until `completed` and download from the `downloadUrl` it returns then (the URL in the `export_video` reply does not work), to `~/Downloads/<title> (intro).mp4`, and open it.
3. Tell the creator: the Tella link, the file, which icons are stand-ins, and that audio was not heard.

## The rest of the video: chapter cards and publish

When the creator asks for the rest of the video to be edited or published, after the intro is approved:

1. **Chapter cards.** One `chapter` scene per numbered section, placed on the sentence that names it ("Number 2 is..."), from its first word to its last. Build card 1 as a 6 s document, then `duplicate_motion_document` it for the others with `setTitle` on `s0nt` (number), `s0h` ("STEP N OF 5") and `s0t` (title and `fontSize`), `setEffect` on the title's ramp, and `setShape` on the progress dots. The layout's duration cuts each card off. Titles are the creator's words for the section, in caps.
2. **Hard cuts.** After placing them, `get_timeline` include `layouts` and set every section that starts where a card ends to `hardCut`.
3. **Tella chapters.** `set_chapters` with the description's chapter list (whole seconds).
4. **Captions.** `update_transcript_words` for names the transcript got wrong that the project files confirm (product names, domains). Leave anything that can only be settled by ear and tell the creator the timestamp.
5. **Creator review.** Stop here. Give them the Tella link to the edited copy and wait for a clear yes before anything goes to YouTube.
6. **Publish, only if asked and after that yes.** Rename the video to the locked title, then `publish_to_social` destination `youtube`, `privacy: "private"` (the closest thing to a draft), with the approved title and description, word for word. Poll `list_social_publications` until `completed` and give them the URL. Read `captionsError` in the result: Tella can run out of its daily YouTube quota, and then captions have to be added in YouTube Studio. Never publish above private unless told to.
7. **Thumbnail is the creator's.** Tella does not pass a thumbnail to YouTube, so do not upload one to Tella for that purpose. Point them to the chosen file and to `https://studio.youtube.com/video/<id>/edit`.

No pause tightening on a video the creator has already cut: the chapter times in the description depend on it.

## Gotchas

- Replacing a card's layout (a rebuilt document) resets the transition of the section after it to `spring`. Run Step 4.3 again after every swap.
- For a quick review of a long video, `duplicate_video` the edited copy with `startTime: 0, endTime: 45` and export that: it keeps the cards and renders in about a minute.
- `addPath` colours must be `#rrggbb` (no alpha); use a lighter solid colour for faint lines.
- Slide presets start at the canvas edge and leave stray shapes mid-flight. Use `fade` or `pop`.
- A headline's word reveal uses one even `stagger`. When the phrase is spoken slowly ("5 things ... before next year" over 3 s), raise the scene's `stagger` (around 0.75) so the last word does not sit waiting.
- Headlines over about 18 characters shrink automatically; check they still read at 124 px or less.
- `apply_motion_editor_commands` takes at most 256 commands; the script splits at 200.
- If a batch returns `fetch failed`, check `get_motion_document`: empty `nodes` means nothing was saved, so resend.
- After any later cut inside the hook, the word times move: rebuild from a fresh transcript instead of nudging nodes.

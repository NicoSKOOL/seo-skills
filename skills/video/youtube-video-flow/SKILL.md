---
name: youtube-video-flow
description: Use when someone wants to make a YouTube video from idea to upload, says /youtube-video-flow, "new video", "let's make a video about", "here's my run-through", "here's the transcript", or pastes a script or SRT for a video they are making. Also when resuming a video that has a projects/<slug>/state.md.
---

# YouTube video flow (run-through first)

The core idea: **slides follow the creator's words.** They talk first (a rough dry run), and every slide and reveal is built around a beat of what they actually said. No detailed outline or full script up front. This cuts unused slides, catches a weak hook before the real take, and keeps the creator's own voice.

Seven stages, a stop after each one for a yes. Keep each stop short.

| Stage | Who | Output |
|---|---|---|
| 1 Idea and title | Claude | 6 to 8 titles tied to the channel's own data, 2 picked for A/B, the free resource named |
| 2 Thumbnail | Claude | text options, then 2 image concepts, final 1280x720 under 2 MB |
| 3 Skeleton | Claude | 5 to 8 lines: hook, points, payoff, CTA; list of real assets needed |
| 4 Dry run + coaching | Creator records, Claude coaches | scorecard with timestamps, 2 to 3 tighter hooks, running order |
| 5 Build pass | Claude | slide-mapped script, deck, claims check, demos tested |
| 6 Record | Creator | the real take |
| 7 Post-record | Claude, then creator review | edit, description, chapters, community post, shorts ideas, hand-over (upload only if asked) |

## Setup (first run only)
Read `config.md` in the working folder. If it is missing, copy `templates/config.example.md` there and ask the creator to fill it in (channel name, niche, links, free-resource home, brand colours, tools they use). Every link and name in descriptions comes from `config.md`; never invent one.

Writing rule: no em dashes anywhere (titles, docs, slides, descriptions). Use colons, commas or full stops.

## State
Each video lives in `projects/<slug>/` with a `state.md`:
```
# <working title>
stage: 1-7
title: ...            # locked only at stage 7 if it names a runtime
thumb_text: [A, B]
free_resource: ...    # the named thing the viewer gets
script_doc: <link or path>
runtime: <final cut length>
open_claims: [...]
```
On start: if the user names an existing video, or a `state.md` was touched in the last 7 days, read it and continue from its stage. Otherwise create the folder.

## Stage 1: Idea and title shortlist
- Read `data/title_performance.md` (the channel's own long-form videos with views and x-median). If it is older than 30 days or missing, refresh it: `python scripts/title_performance.py --token <oauth token.json> --out data/`. No token: ask the creator to paste their recent titles and view counts instead.
- Do not try to get CTR from the API; it is not there. Rank by views x median.
- Read `references/packaging-rules.md` and apply it.
- Give 6 to 8 titles, each tied to a pattern in the table (cite the comparable video and its x-median). Recommend 2 to A/B test.
- Decide the **named free resource** now (skill, prompt pack, checklist, template, plan). No resource: say so and suggest one.
- A title that names a runtime ("in 8 minutes") is PROVISIONAL until Stage 7.

## Stage 2: Thumbnail text, then images
- First give 4 to 6 text options (2 to 4 words) that add mystery to the title rather than repeat it. Get a pick.
- Then 2 concepts only, max 2 rounds: `python scripts/generate_thumbnail.py "<prompt>" --photo <presenter photo> --logos <logo folder> --out output/thumbnails/<Topic>/` (or any image tool the creator prefers).
- Final file: 1280x720, under 2 MB, PNG or JPG (the script does this; otherwise `sips -Z 1280` and compress).
- Tool logos: always the real logo file, never a drawn stand-in.

## Stage 3: Skeleton
- 5 to 8 lines: hook, the points, the payoff, the CTA. Nothing more. This is NOT the script.
- The CTA is the named free resource, said in the hook ("you can have it free, link in the description") and again at the end, using the same word as the title (skill = skill).
- List everything that needs a real asset: a real site before/after, a screenshot, a live demo. Ask for the URLs now.

## Stage 4: Recorded dry run + coaching (BEFORE any slides)
- First prepare what the creator needs to run the demo: the prompt chain or steps for the demo (this often becomes the free resource too) and a pre-record checklist of anything to test.
- The creator records a rough dry run (talk + demo, no slides, mistakes fine) and gives you the transcript (Tella, SRT, or any transcript with timestamps). Suggest a findable name such as `DRY RUN - <slug>`. With the Tella MCP: find it with `list_videos`, read it with `get_transcript` (view `text` for the full read, `sentences` for timestamps), find dead air with `get_silences`.
- Give a short coaching scorecard, every point tied to a timestamp and their actual words:
  1. **Hook (0:00 to 0:30):** opens on the viewer's problem or a payoff, not a greeting. Does it say why now?
  2. **What they'll learn:** stated plainly by about 0:45.
  3. **Get to it fast:** first real demo or insight by about 1:30. Flag any wind-up before it.
  4. **Title promise:** the title's claim (number, result, runtime) shows up early and gets delivered.
  5. **Cuts:** repeated points, tangents, long pauses, sections that won't be recorded.
  6. **Runtime vs title:** if the title names a runtime, compare it to the dry run length now.
  7. **Claims:** every number and promise they said, to verify before the real take.
- Then 2 or 3 rewritten hook options **in their own words** (lifted from the transcript, tightened), plus the fixed running order. Don't rewrite the rest of their voice.
- Stop and get a yes on the running order before Stage 5.

## Stage 5: One build pass from the dry-run transcript
Slides only cover what the dry run covered. Do all of this in one pass, then stop:
1. **Slide-mapped script** (a doc the creator can edit: Google Doc, Notion or markdown): each beat of their words with the slide number it plays over. Bullets, not tables.
2. **Deck** at `projects/<slug>/build_slides.py` on the shared engine. Read `deck/README.md` first, start from its template, put only video-specific CSS in `d.style()`, and pass `note=` with the line they say on that slide.
   - One deck per video. One point per slide, no padding or repetition.
   - Reveals (`data-s`) land on the exact words they say, in order.
   - Tutorials: every tool or data source the video uses gets its connection explained BEFORE the build: what it unlocks, why it's needed, how to connect it.
   - Any slide naming a tool shows its real logo (copy to `projects/<slug>/assets/`). Ask for the file only if it's missing.
   - Before handing over: list every placeholder number in the deck and get the real value or an explicit OK.
   - Real before/after: screenshot the real page into `assets/`, mark it with `hotspot()`, rebuild the key screen as HTML with `hl()` on the words that matter.
3. **Check the deck:** `python3 deck/preview.py projects/<slug>/slides.html`, read the contact sheet, fix anything clipped, overlapping or empty. Then open `slides.html` as a file in the browser.
4. **Claims list:** every number, offer, count and promise in the run-through, each verified against its source. Put mismatches in `open_claims`.
5. **Demos run for real** before slides are built around them (a "broken" example must actually fail the real checker, or reframe the section).

## Stage 6: Record
The creator records with the deck (Right arrow = next reveal, N = speaker notes window). Nothing to do except answer questions.

## Stage 7: Post-record: edit, package, review, hand over
Input: the recording link (Tella) or the final cut's SRT.

Claude does the edit and all the packaging. By default the flow ENDS with the finished video file plus the title, description and chapters for the creator to review; the creator uploads to YouTube. Claude uploads only when `upload_mode` in `config.md` says so, or the creator asks for it explicitly in a later message.

**7a. Edit.** Whatever editor the creator uses. With Tella: duplicate the take first (never touch the raw), remove silences, cut retakes and false starts by transcript, fix misspelled names in the captions, set chapters on the edited copy. Report the new length and anything notable that was cut (flag any cut that removes a joke or an opinion).
- All timings (cuts, word cues, captions, chapters) come from the editor's word-level transcript of the edited copy (with Tella: `get_transcript` on the edited copy, or the caption export). Use a separate speech-to-text pass (for example Whisper) only as a last resort, when there is no editor transcript at all.
- If the edit is rendered outside the editor (for example with HyperFrames, a third-party HTML-to-video tool, or any motion-graphics pipeline), the deliverable is ONE full rendered file covering the whole cut. Do not animate only some parts and paste rendered sections back into the editor.
- Do not tighten pauses again on a take the creator already cut: the chapter times depend on it.

**7b. Package, in the same pass:**
- `runtime` = last timestamp. If the title names a runtime that doesn't match, give corrected title options now.
- `DESCRIPTION.md`, following `references/description-template.md`. Line 1 is the **tracked** link to the free resource, hosted where the viewer has to join or sign up (see packaging rules); never a placeholder at hand-over. If you do not have the tracked link, ask for it at 7c: an untracked video drops out of the click data. The same link goes in the pinned comment. Then a 2 to 3 line summary matching what they actually said, links from `config.md`, then chapters from the final file's timestamps (word times on the edited copy are the same clock; first at 0:00, 10 to 12 on a long video).
- Before 7c, scan the whole description: no Google Doc, prompt text, skill file or repo list given away directly (move it into the free post), and no bare unlinked domain text.
- Title: the one locked in `state.md`.
- Community post announcing the video and holding the free resource (format from `config.md`).
- 3 to 5 shorts ideas with exact timestamps.

**7c. STOP: creator review.** Give them:
- The edited copy (editor link) or the path to the final video file, and its runtime.
- The title, `DESCRIPTION.md` (with chapters) and the pinned comment text.
- Anything to check by ear (odd transcript words with timestamps, flagged cut seams), since Claude cannot hear the audio.
- The thumbnail file to use (`output/thumbnails/<Topic>/...-final.png`).

If they trim the description, their version is final, word for word. With `upload_mode: handover` (the default) this is the end of Claude's part.

**7d. Upload (optional), only when `upload_mode: tella-private` or the creator explicitly asks, and only after a clear yes on 7c.** With Tella: `publish_to_social`, destination `youtube`, `privacy: "private"`, approved title and description. Poll `list_social_publications` until done, report the URL and any `captionsError` (if Tella's YouTube quota ran out, captions go in through YouTube Studio). Never publish above private unless told to.

**7e. Thumbnail.** Tella does not carry the thumbnail to YouTube, and Claude does not set it. Tell the creator which `-final` file to use; once the video is on YouTube, point them to its Studio page (`https://studio.youtube.com/video/<id>/edit`).

**7f. Wrap up:** update `state.md` (edited copy id, final file path, YouTube URL once the creator shares it, what is still open) and add a reminder to check clicks per 1,000 views on the free resource at day 7 and day 30. A video that beats its median gets a sequel planned within 60 days.

## Common mistakes
| Mistake | Fix |
|---|---|
| Building slides from an outline before the dry run | Slides come after Stage 4; unused slides are the symptom |
| Rewriting the creator's whole script | Only hooks get rewritten, from their own words |
| Free resource decided after recording | Decide at Stage 1, say it in the hook |
| Google Doc, prompts or repo pasted straight into the description | Put it behind the community/signup post; the description links there |
| Runtime in the title never re-checked | Lock the title at 7b against the real cut |
| Placeholder numbers left in the deck | List them all before handing over |
| Uploading without being asked, or publishing public | Hand over by default; upload only on request, always private |
| Placeholder or untracked link on line 1 of the description | Ask for the tracked link at the review stop |

## Files
- `deck/`: slide engine (README, deck.py, engine.css, engine.js, brand.css, preview.py)
- `scripts/title_performance.py`: own-channel title table from the YouTube API
- `scripts/generate_thumbnail.py`: thumbnail concepts with the presenter's photo and real logos
- `references/packaging-rules.md`: title, free-resource and funnel rules
- `references/description-template.md`: description layout
- `templates/config.example.md`: per-channel settings

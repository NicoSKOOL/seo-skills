---
name: x-video-posts
description: Use when someone wants their older (or any published) YouTube videos turned into long X (Twitter) posts with the video attached, says "next batch of X posts", "draft tweets from my videos", "the X batch is reviewed", "schedule the approved X posts", or when a weekly X-posts reminder fires. Drafts posts for review, then schedules the approved ones on X through Zernio (video in the post, the free link in a reply).
---

# X video posts

Older long-form videos become long X posts (X Premium allows up to 25,000 characters) with the full video attached and a reply holding the free link. The creator approves every post on a review file; nothing posts without their approval.

Only use videos the creator owns and has the rights to repost.

## Setup (first run)
Read `config.md` in the working folder. If it is missing, copy `config.example.md` from this skill there and ask the creator to fill it in:
- `youtube_channel_url` (the `/videos` page of their channel)
- `zernio_x_account_id`: the X account in Zernio. Unknown: call Zernio `accounts_list` with platform `twitter` and ask which one.
- `timezone` and `slots` (default Mon, Wed, Fri 13:00)
- `default_free_link`: where viewers get the free resource when a video has no dedicated post
- optional `free_post_lookup`: how to find a video's own free post (for example a community platform search by YouTube id). Leave blank to always ask.
- optional `reference_posts`: paths or URLs to past X posts that worked, used as style examples
- `work_dir` (default `./x_posts`)

The Zernio API key comes from the environment variable `ZERNIO_API_KEY`. Never print it or write it to a file.

## Files (all under `work_dir`)
- `catalog.json`: every video already drafted, scheduled, posted or skipped, with its free link and Zernio id. Read it before picking; update it after every step.
- `videos/<id>/`: `x.mp4` (converted for X) and `transcript.txt`.
- `review/<batch-date>.md`: the review file. One section per video, each with the 3 hooks, the body, the reply, and these fields the creator fills in:
  ```
  decision:      # approve | skip
  hook:          # 1, 2 or 3
  text:          # optional: their own final text (overrides hook + body)
  reply:         # optional: their own reply text
  notes:         # optional: what to change (triggers a redraft)
  ```
  If the creator prefers another review surface (a shared doc, a Notion page, a web page with a small database), use it instead with the same fields.

## Stage 1: draft a batch (default 6 videos)
1. Pick: `yt-dlp --flat-playlist --playlist-end 120 --print "%(id)s|%(view_count)s|%(duration)s|%(title)s" <youtube_channel_url>`. Highest views first, skip anything in `catalog.json`, skip Shorts (< 120 s), anything over 30 min, and news that has gone stale (an old model launch, a dated sale). Keep `yt-dlp` updated (`python3 -m pip install -U "yt-dlp[default]"`) if downloads return 403.
2. Prepare each: `bash <this skill>/scripts/prepare_video.sh <id> <work_dir>/videos` (downloads the video, converts to H.264 under ~450 MB, Whisper transcript). YouTube serves AV1, which X rejects; the script converts.
3. Free link: find the video's own free post with `free_post_lookup`. None found: use `default_free_link` and flag it on the card (`own post: no`). Every post gets a free link; a gated free post beats a generic home page.
4. Write per video, from the transcript only (every number must be one the creator says on camera; no em dashes; plain text, no markdown):
   - 3 hooks (each 2 to 4 short lines: a tension line, then the concrete numbers, before X's "Show more" fold, about 280 characters). Style that works: a contrarian line plus numbers, for example "Your AI says yes to everything. That's why nothing is getting done."
   - body: short paragraphs, the method as numbered steps, one real example from the video, an honest close, then "Free <thing> in the first reply."
   - reply: one line naming the free thing plus the link.
   - Match the tone of `reference_posts` if given.
5. Write the batch to `review/<batch-date>.md` with `status: draft` per video. Add each to `catalog.json` as `drafted`. Tell the creator where the review file is.

## Stage 2: schedule approved posts ("batch is reviewed")
1. Read the review file. For each video: decision `skip` -> catalog `skipped`. `notes` filled -> redraft per the notes, write the new draft in place, clear `decision`, tell the creator which ones to re-check. Do not schedule those.
2. Approved: text = their `text` (else the chosen hook + body), reply = their `reply` (else the drafted reply). Check length <= 25,000.
3. Check the free slots: list what is already scheduled (`GET https://zernio.com/api/v1/posts?status=scheduled`, or Zernio `posts_list`). Never two posts in one slot.
4. Upload the video: Zernio `media_get_media_presigned_url` (video/mp4), then `curl -T x.mp4 -H "Content-Type: video/mp4" "<uploadUrl>"` (200 = ok).
5. Schedule through the REST API (the MCP `posts_create` cannot add the reply):
   ```
   POST https://zernio.com/api/v1/posts   (Authorization: Bearer $ZERNIO_API_KEY, Idempotency-Key: x-<id>-<date>)
   {"content": TEXT, "scheduledFor": "<UTC ISO>", "timezone": "<timezone>",
    "platforms":[{"platform":"twitter","accountId":"<zernio_x_account_id>",
      "platformSpecificData":{"threadItems":[{"content":TEXT,"mediaItems":[{"type":"video","url":PUBLIC_URL}]},{"content":REPLY}]}}]}
   ```
   Run `validate_post` (Zernio MCP) with the same platforms first.
6. Update the review file (`status: scheduled`, the slot, the Zernio id) and `catalog.json` (`scheduled`, date, Zernio id). Report the dates.
7. Ask before anything posts immediately; scheduling approved posts in the agreed slots needs no extra ask.

## After posting
Check a scheduled post with `posts_get <zernioId>` the day after; failed -> `posts_retry`. When X analytics is available in Zernio, compare slots and hooks before the next batch.

## Weekly reminder (optional)
A scheduled job can ask the creator when fewer than 2 approved posts remain unscheduled: "Want the next batch of 6?" It never drafts or posts on its own.

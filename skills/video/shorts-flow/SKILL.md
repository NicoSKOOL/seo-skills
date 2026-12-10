---
name: shorts-flow
description: Use when you want to turn a long-form YouTube video into short-form videos (TikTok, Reels, YouTube Shorts, Facebook) and post them, for example "make tiktoks from this video", "here's the tella link for the short", "post this short", "set up the comment keyword", or "how does the shorts flow work". Runs script, record, edit, review, export, posting to four platforms through Zernio and comment-keyword automations end to end.
---

# Shorts Flow

Long-form video in, posted shorts with working comment-to-link automations out. Proven end to end on a 13-short batch cut from one long-form video.

```
1 SCRIPT  ->  2 CREATOR RECORDS  ->  3 EDIT  ->  4 CREATOR REVIEWS
   ->  5 EXPORT  ->  6 POST x4 (Zernio)  ->  7 COMMENT AUTOMATIONS  ->  8 LOG
```

Stop and wait for the user after stages 1 and 4. Everything else runs without asking, because they asked for the whole flow.

**Before the first run, read `config.md`** in this skill folder (copy `config.example.md` and fill it in). It holds your Zernio profile and account ids, your posting slot, your style brief, your list of free resources, your fallback destination link and optional link tracking. If it is missing, ask the user for those values (`accounts_list` and `profiles_list` in Zernio give the ids) and offer to write the file. The Zernio API key goes in `.env` (see `.env.example`), never in config.md.

## 1. Script (from a long-form video)

- Source: the long-form video's transcript (Tella `get_transcript` sentences view, or any transcript) plus its project notes if you keep them (for example a `DESCRIPTION.md` that holds the links the video promised).
- One short per idea: a list short ("5 things...") and/or one deep-dive per strong section.
- **Read the style brief first** (path in `config.md`; the shorts-scout skill ships a template). Pick topics from the long-form video that fit its winner rules. A common pattern that wins: a free, named tool the viewer already has, shown on the real screen, with a hook that says they're missing it and a list to save. A section that is only a concept (no tool to open) becomes a short only if it can be shown on a real screen. Otherwise skip it, even if it's a good section of the long video.
- **Check what you already have before promising anything:** the free-resources list (path in `config.md`) has every free resource with its link. Each short's comment word points at one of those, and the CTA line promises what that resource actually is. Ideas with an existing resource go first. One with nothing there gets "needs a resource" in the doc and is not scheduled until the user makes it. When the user says "use what we have", only use entries from that list. If the list is over a month old, ask the user to refresh it (or refresh it from the source named in `config.md`).
- New lines are fine when the long video has no hook line that fits. Write them in the creator's voice and mark them `[NEW LINE]` so they know to record them.
- Use the creator's own wording, tightened. TikTok rules: 25 to 60 s, keyword in the first line and spoken, no "link below" lines, end on `Comment "<KEYWORD>"`.
- Mark every number / date / claim to check, and every phrase that is yours, not theirs.
- Each numbered point = one card later, so write one beat per point.
- For any point that explains *how something works*, note the diagram it needs (tree, converge, before/after, steps). See tella-short-edit "Concept cards".
- Deliver where the user can comment (a Google Doc via the Drive connector, a Notion page, or `scripts.md` in the project folder; see `config.md`). Save the link in the project notes.

## 1b. Lead magnet + tracked links (optional)

When a short's promise has nothing in the free-resources list, make the lead magnet before posting. Where it lives is up to you (`config.md`): a community post, a page on your site, a newsletter landing page, a Notion page.

1. Write the lead magnet (checklist, steps) as plain text with CAPS headings, 300 to 400 words, that works without the video. End with a "go deeper" link to a related deeper resource if you have one.
2. Publish it as a draft first (for a Skool community, SkoolKit `create_draft_post` in the category named in `config.md`). The user reads the draft. On their yes, publish and copy the live URL.
3. Tracked links (optional, if `config.md` names a link tracker): one short link per platform per short, slugs `<name>-ig`, `-fb`, `-tt`, `-yt`, each pointing at the live URL, with source instagram / facebook / tiktok / youtube and medium `dm` (ig, fb), `pinned-comment` (tt), `video-description` (yt). Check the slug is free first. A test click counts as a click.
4. Add the resource and its tracked links to the free-resources list. The comment automations (stage 7) use the tracked link for that platform: DM button on Instagram and Facebook, link as text on TikTok, first line of the description on YouTube.

## 2. Creator records

Camera only, in Tella (or any recorder). With Tella they send a tella.tv link. The video id is the tail of the URL (`.../<name>-video-ckpcct41` = the video whose id ends `ckpcct41`; find it with `list_videos`).

## 3. Edit

Use the edit skill named in `config.md`:
- `shorts-glass-build`: the Glass Canvas look, built and rendered locally in HyperFrames. Gives a rendered MP4.
- `tella-short-edit`: edit in Tella Motion, stays editable in Tella.
- `shorts-edit` from the Shorts Machine plugin, or your own.

## 4. Creator reviews

They comment in chat; fix in place (same video, same link). Any new rule they give goes into the edit skill, not just this video.

## 5. Export

HyperFrames builds: the render in `<project>/out/` is the file to post; skip the Tella export. Tella edits: `export_video` (subtitles true, fps 30), then `get_export_status` until `completed`. Use the `downloadUrl` from the COMPLETED status (a `prod-stream.tella.tv/download?...` URL); the URL returned at queue time can 404. Check it with `curl -sIL` (200, `video/mp4`) and save a copy to the export folder in `config.md`.

## 6. Post to all 4 platforms (Zernio)

Accounts: the Zernio profile id and one account id per platform (TikTok, Instagram, YouTube, Facebook) from `config.md`. Never guess an account: if the config is missing an id, run `accounts_list` and ask.

`posts_create` per platform with `media_urls` = the export URL, `publish_now: true`:
- TikTok / Instagram / Facebook caption: hook line with the keyword, the numbered points, `Comment "<KEYWORD>" and I'll send/DM you <the thing>.`, 5 hashtags.
- YouTube: `title` (with #shorts), description WITH the real link (YouTube is the one place a link in text works), plus the standard links from `config.md`.
- Keep the Zernio post ids. Instagram shows `publishing` for a few minutes; recheck with `posts_get`.

### Batch scheduling (proven on 13 shorts)
- Zernio rejects the Tella `prod-stream` download URL as "unrecognized file format" (no extension). Download the export, then `zernio media:upload <file>` (Zernio CLI, key from `ZERNIO_API_KEY`) to get a media.zernio.com URL.
- Uploads are SINGLE USE (deleted once a post uses them), so make ONE Zernio post per short with all accounts: `zernio posts:create --text "..." --accounts <tiktok>,<ig>,<fb> --media <url> --scheduledAt 2027-01-19T15:00:00Z`. The MCP `posts_cross_post` cannot set a date.
- Files over about 18 MB can die on a sandbox's 60 s upload limit: re-encode (`-crf 23 -maxrate 1300k`) first.
- Automations for scheduled posts: bind with `postId` (the Zernio post id); they arm when the post publishes. For many at once: curl `POST https://zernio.com/api/v1/comment-automations` (camelCase body, `Authorization: Bearer $ZERNIO_API_KEY`). If Python urllib fails on certificates, use curl.
- Default slot: the posting time in `config.md` (check `analytics_get_best_time_to_post` for your accounts).

## 7. Comment automations (where the viewer goes)

Destination = the exact thing the short promises. Find it in this order:
1. The long-form project's notes (for example the first line of its `DESCRIPTION.md`).
2. A link the user names.
3. Fallback when there is no specific link: the fallback destination in `config.md`.
Never invent a link. If the short promises something that has no link yet, ask the user before posting.

Create one automation per post with `call_tool` `comment_automations_create_comment_automation`, bound with `post_id` (the Zernio id), keyword = the spoken keyword, `match_mode: contains`, `repeat_policy: {mode: once}`:

| Platform | What the commenter gets |
|---|---|
| Instagram | DM (`dm_message`) with a URL button "Get the ..." to the destination, then public reply "Sent! Check your DMs" (`public_reply_policy: after_dm`, a few `comment_reply_variations`) |
| Facebook | Same as Instagram, via Messenger |
| TikTok | Public reply only (Zernio cannot DM on TikTok). Links are not clickable in TikTok comments, so the reply has the link as text plus "also in my bio": remind the user to put the link in their TikTok bio. Optional backup: a scheduled job that checks TikTok comments twice a day and replies to any keyword comment that got no reply |
| YouTube | Public reply only: "the link is in the description" |

Check stats later with `comment_automations_list_comment_automations` (`profile_id`): triggered, dmsSent, dmsFailed, linkClicks.

## 8. Log

Update the project notes (post ids, automation ids, keyword, destination) and report to the user: live links, what each platform's automation does, and anything they must do by hand (TikTok bio link).

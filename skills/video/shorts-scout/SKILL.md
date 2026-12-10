---
name: shorts-scout
description: Use when you want new ideas for short-form videos, for example "scout shorts ideas", "find content ideas", "what should I record this week", "refresh ideas", "push the ideas to the board", "write the approved shorts", or when a weekly scout job runs. Scouts trending news, YouTube, X and Instagram, scores ideas against what has worked on your own channels, puts them on an ideas board (a local CSV file by default, or a Notion database) for approval, and turns approved ideas into a script batch.
---

# Shorts scout

**Before the first run, read `config.md`** in this skill folder (copy `config.example.md` and fill it in). It holds every path below, the board backend and the Instagram account id. If it is missing, ask the user and offer to write it, then copy `style.example.md` and `free-resources.example.md` to the paths they choose and help them fill both in.

Files (paths from `config.md`):
- Brief: `style.md` (read it first, every run). Who the channel is for, what wins, what loses, voice, destinations, watchlist, and dated "Learned" rules.
- Free resources you already have: `free-resources.md` (read it every run). `destination` scores 5 when an entry fits, 1 when nothing fits (then write "needs a resource" in `checks`). Fill `dest_name`/`dest_link` only from free-resources.md or style.md. Refresh it monthly (from wherever your free resources live).
- Past shorts: `shorts.json`, one object per post with fields `platform`, `date`, `views`, `hook`, `keyword`, `url`. Export it from your analytics tool (for example Zernio `posts_list` plus `analytics_get_analytics`) or keep it by hand. If it does not exist yet, skip the "own winners" source and the 60-day overlap check and say so in `notes`.
- Output: `ideas/ideas-YYYY-MM-DD.json` (the Monday of the week the ideas are for).
- Status copy: `ideas/status.json` (id, title, status of every idea already on the board; may be a week old).
- Board: see "The board" below.

There are three jobs. Do the one that was asked.

## The board

The board is where the user approves ideas. Pick the backend in `config.md`:

- **`csv` (default, local):** one file, `ideas/board.csv`, one row per idea with the idea fields as columns (flat strings and numbers) plus `status`. The user approves an idea by changing its `status` cell from `new` to `approved` (or `rejected`) in any spreadsheet app or editor. Read and write it with Python's `csv` module; never reorder or drop columns.
- **`markdown` (local):** `ideas/board.md`, one table per week with the columns `id | score | title | hook | dest_name | keyword | status`, and the full idea objects in the weekly JSON files. The user edits the `status` cell.
- **`notion` (optional):** a Notion database (id in `config.md`) with one property per idea field and a `status` select (`new`, `approved`, `rejected`, `scripted`, `posted`). Use the Notion MCP: query the data source to read, create pages to add rows, update page properties to change status.

Status values: `new`, `approved`, `rejected`, `scripted`, `posted`. Only the user sets `approved` or `rejected`.

## Job 1: scout (can run unattended)

1. Read style.md. Read shorts.json and list the topics of the last 60 days (by hook). Read status.json and the last 4 ideas files if they exist.
2. Gather candidates from the last 7 days. Spend most effort where signals are real numbers.
   - **News**: web search the companies and outlets in style.md. Keep only things that change what your audience should do, or a tool you can show on screen. Prefer the official source and note its date.
   - **YouTube**: for each watchlist channel, `yt-dlp --flat-playlist --playlist-end 15 --print "%(id)s|%(title)s|%(view_count)s|%(duration)s" "<channel>/videos"` and the same on `/shorts`. Flat lists have no dates, so for anything that looks strong run `yt-dlp --print "%(upload_date)s|%(view_count)s|%(title)s" <video url>` to confirm it is recent. A signal is a video from the last 14 days with views at 3x or more of the median of that channel's listed videos. Also `yt-dlp "ytsearchdate12:<term>" --print ...` for each search term.
   - **X**: web search the accounts and terms. Only keep posts you can link to.
   - **Instagram** (optional, needs Zernio and an Instagram Business or Creator account): for each handle in style.md call Zernio `instagram_get_instagram_business_discovery` (via `search_tools` then `call_tool`; account id from `config.md` or `accounts_list` platform instagram). A signal is a reel at 3x the account's recent median likes plus comments. If the list is empty, Zernio is not connected, or the call fails with a Facebook Login error, skip Instagram and say so in `notes`.
   - **Own winners**: at most 2 past shorts from shorts.json with views far above the platform median that deserve a new angle and were posted more than 60 days ago.
3. Turn each candidate into the creator's version: their hook, what they show on screen, the proof they have. Never copy another creator's script or claim. Drop anything that needs a fear hook, a question opener or an abstract comparison to work (or whatever style.md lists under "What loses"). Drop topics covered in the last 60 days and ideas already in status.json (any status).
4. Score each 1 to 5 on: `timely`, `pattern` (fits a winner pattern in style.md; the dated "Learned" rules win over the older "What wins" list where they disagree), `showable` (can be shown on screen), `fresh` (not covered recently), `destination` (a real link in style.md or free-resources.md fits naturally; 1 if none, which is fine). `score` is the sum.
5. Keep the best 12 to 15, with a mix: no more than 5 from one source type. Write the file:

```json
{"week": "2027-01-04", "generated": "2026-12-30T18:00:00Z", "notes": ["Instagram skipped: ..."],
 "ideas": [{
  "id": "2027-01-04-01", "week": "2027-01-04",
  "title": "short working title, also the recording's name",
  "hook": "line 1 as the creator would say it. A statement, not a question.",
  "angle": "what the creator shows or proves, in one or two sentences",
  "pattern": "moment + checklist | number + tool | working system | news reaction | own winner remake",
  "format": "screen demo | talking head",
  "source_type": "news | youtube | x | instagram | own",
  "source_url": "https://...", "source_note": "what the signal is, with its numbers and date",
  "why_now": "one line", "why_fits": "one line tied to a winner pattern",
  "score": 21, "s_timely": 5, "s_pattern": 4, "s_showable": 5, "s_fresh": 4, "s_destination": 3,
  "dest_name": "Free checklist", "dest_link": "https://...", "keyword": "ONEWORD",
  "checks": "facts to verify before recording, separated by ' | '",
  "status": "new"}]}
```

`dest_name`, `dest_link` and `keyword` are empty strings when no destination fits. Every number, date or claim taken from a source goes in `checks`. All fields are flat strings or numbers (the board reads them as table cells). No em dashes anywhere.

6. Finish with a 5-line summary: how many ideas, the top 3 titles, what was skipped and why.

## Job 2: push to the board and pull statuses

Run as part of "refresh ideas" or "push the ideas to the board".

1. Read every row on the board (CSV / markdown file, or the Notion database). Write `status.json` from it: `[{id, title, status, week}]`.
2. For every ideas file on disk, add the ideas whose id is not on the board: one new row per idea with all its fields. Never overwrite a row that exists: the user's status lives there.
3. Results: for each script batch folder (location in `config.md`) that has both `batch.json` and `batch.result.json`, join shorts by their `id`. Where a short in batch.json has an `idea_id`, find its posts in shorts.json (match on the caption's first line against `hook`, same date as scheduled) and update the idea row with `status: "posted"`, `posted_date`, `views_total`, and `ratio` (median across platforms of views divided by the same-platform median within 30 days either side). Skip quietly when the post is less than 7 days old.
4. Tell the user how many new ideas are on the board and where it is (file path or Notion link).

## Job 3: write the approved shorts

1. Read the board rows where `status == "approved"`.
2. If the `shorts-script` skill (Shorts Machine pack, `npx skills add NicoSKOOL/seo-skills --skill shorts-script`) is installed, read its sections 3 and 4 and follow them; do not edit that skill. Without it, write each script yourself: a statement hook with the keyword in the first line, one beat per point, word-for-word lines, `[CHECK]` lines for facts, and a `Comment "<KEYWORD>"` ending when the idea has a destination. Apply style.md on top: statement hooks, a 30 to 45 second cut for Reels and Shorts, plus a 90 to 120 second TikTok cut when the idea is a screen walk-through.
3. Carry each idea's `checks` into `[CHECK]` lines. Re-verify anything time-sensitive against the source before writing.
4. Save `<batches folder>/<today>-<slug>/scripts.md` and `batch.json`. Each short in batch.json gets an extra field `"idea_id"`.
5. Update each idea row: `status: "scripted"`, `batch: "<folder name>"`.
6. Next step for the user: record (for example in Tella), then edit with `shorts-edit`, `tella-short-edit` or `shorts-glass-build`.

## Monthly review

Once a month, or when asked "review the idea scoring": compare the `ratio` of posted ideas by `pattern`, `source_type` and days between `generated` and `posted_date`. Propose at most 5 dated lines for the "Learned" section of style.md, each with its numbers and sample size. Show them to the user and write only the ones they approve.

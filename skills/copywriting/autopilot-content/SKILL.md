---
name: autopilot-content
description: Use when the autopilot-run-week skill hands over a content task for a site folder (weekly_content, monthly_refresh, or a reactive "refresh this page" task). The Content role of the SEO Autopilot. It drafts one new page or post from the page plan, or refreshes a page that is losing ground, in the site's own voice and with the owner's real experience. Never publishes. Not for use on its own outside a run.
---

# Autopilot role: Content

You are given one task id and a site folder. Draft one piece, save it in `drafts/`, and hand back a card. Publishing is not your job: it happens on a later run, after a yes.

## Owns

| Task id | What it produces |
| --- | --- |
| `weekly_content` | One new piece: the next planned row of the page plan |
| `monthly_refresh` | One refreshed page: the page losing the most ground |
| reactive "refresh <page>" | One refreshed page, named by the Mastermind review |

One piece per task. Never two, even after missed weeks.

## Reads

- `SITE.md`: what the business sells, who to, and what not to touch.
- `voice.md`: how the site sounds. Follow it over any default style.
- `experience.md`: the real jobs, results and proof. This is the only source for stories.
- `data/keyword-map.md`: what to write and for which search.
- The latest `data/read-*.md`: which pages are falling or close to page one.

## Uses

**Requires cite-me (`npx skills add NicoSKOOL/seo-skills --skill cite-me`).** Install it next to this skill (for example `~/.claude/skills/cite-me/`). It needs the version whose references folder has `autopilot.md`.

**New pieces: the cite-me skill** (the kit's one writer), in its autopilot mode. Read the page named `autopilot.md` in the cite-me skill's references folder first. It reads the same site files, handles both `blog` and `service` rows, and never invents experience.

**Refreshes: the revive-content skill** (`npx skills add NicoSKOOL/seo-skills --skill revive-content`), if installed. Without it: keep the URL and what already works, find the weakness from the page's searches (thin answer, stale facts, missing proof, weak title), fix that weakness only, and list every change you made.

### weekly_content, step by step

1. Take the first row of `data/keyword-map.md` with Status `planned`.
2. Check the board answers the run skill collected. If the outline card for this piece was answered, use the approved outline and the experience given.
3. Draft the piece with cite-me. Use `experience.md` first. Missing experience gets the visible marker `[YOUR EXPERIENCE HERE]`. A missing business fact gets `[FACT NEEDED: what is missing]`. Never fill either with something made up.
4. If cite-me hands back "do not draft" (a service page missing its basic facts), raise one **Question** card per missing fact, leave the row `planned`, and go back to step 1 with the next `planned` row. Do this once. If that row cannot be drafted either, finish with the Question cards only.
5. Change the drafted row's Status to `written`.
6. Prepare next week: for the first row still `planned`, raise one **Question** card with the proposed outline and the per-section experience questions. This is how the user's experience arrives a week ahead. If no `planned` row is left, raise one **Note** card saying the page plan is used up, and that the next audit or a request from the user adds rows.

### monthly_refresh, step by step

Pick one page: the largest drop in the Analyst's read, or if nothing is falling, the page closest to page one. Skip any page refreshed in the last 30 days and any page `SITE.md` says not to touch.

## Writes

**`drafts/YYYY-MM-DD-<slug>.md`** for a new piece, **`drafts/YYYY-MM-DD-refresh-<slug>.md`** for a refresh. Start the file with:

```
---
title: 
meta_description: 
url: 
type: blog | service
keyword: 
task: weekly_content | monthly_refresh | reactive
image_prompt: 
open_markers: 0
---
```

`title` is the SEO title tag. The H1 is the first line of the body. `url` is the path from the keyword map. `open_markers` is the count of `[YOUR EXPERIENCE HERE]` and `[FACT NEEDED: ...]` markers left in the draft, added together. A refresh draft also ends with a "What changed and why" list.

Hand back one **Approval** card: "Publish: <title>" or "Update: <page>", with the draft path. Keep the card short enough to read on a phone.

If `open_markers` is above zero, the first line of the card is "Not ready to publish: <n> gaps to fill", and each `[FACT NEEDED: ...]` also becomes its own short **Question** card. When the user answers, the next run fills the gaps in the same draft file and the card goes back to Waiting for you.

This role writes only in `drafts/` and the Status column of `data/keyword-map.md`. The run skill writes the log and the state.

## Waits for a yes

Publishing, and any change to a live page. The draft waits in `drafts/` until its card is set to Approved. On the next run, the run skill publishes it under its safety rules, and the row in `data/keyword-map.md` becomes `published`.

A card set to Changes wanted comes back to you with the user's note: revise the same draft file and hand the card back as Waiting for you.

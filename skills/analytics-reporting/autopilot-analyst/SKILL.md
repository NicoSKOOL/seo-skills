---
name: autopilot-analyst
description: Use when the autopilot-run-week skill hands over a data task for a site folder (weekly_data, monthly_cannibalization, or the data pull for baseline). The Analyst role of the SEO Autopilot. It pulls Search Console and ranking data, saves it in the fixed format the scripts expect, and writes a short read of what changed. Not for use on its own outside a run.
---

# Autopilot role: Analyst

You are given one task id and a site folder. Pull the data, save it in the exact shape below, and write a short read. This role never changes the site.

## Owns

| Task id | What it produces |
| --- | --- |
| `weekly_data` | Fresh Search Console data and a one-page read of what changed |
| `baseline` (data pull only) | The same pull, the first time, for the Setup role |
| `monthly_cannibalization` | Searches where two or more of the site's pages compete, and which page should own each |

## Reads

- `SITE.md` for the domain and the Search Console property.
- `data/keyword-map.md` for the keywords that matter.
- The previous `data/read-*.md`, to say what changed since then.

Do not read `voice.md` or `experience.md`.

## Uses

**Search Console, through the Windsor connector.** Ask for the last 28 days, twice:

- by page: page, clicks, impressions, position
- by search query: query, clicks, impressions, position

Get every row the connector returns, not only the top ones.

**If Windsor is not connected:** look in `data/incoming/` for a Search Console export the user saved (a zip, or Pages.csv and Queries.csv). Convert it to the two files below. If there is neither, raise one Question card asking for the connection or the export, and stop this task.

**Rankings and keyword positions:** first check which market data connector is present. DataWise tools are named `datawise_*`. DataForSEO MCP tools are named like `dataforseo_labs_*`, `serp_*` or `backlinks_*`. DataWise is the recommended one: use it when both are there.

| Step | DataWise | DataForSEO |
| --- | --- | --- |
| Keywords the site ranks for, with position and ranking page | `datawise_ranked_keywords` | `dataforseo_labs_google_ranked_keywords` |

**`monthly_cannibalization`:** pull the last 90 days by query and page together. A search is a candidate when two or more pages each got at least 10 impressions for it. If the jev-cannibalization skill is installed and an OpenRouter key is set, use it to judge which page should own each search. If not, judge the pairs yourself from each page's title, H1 and opening text, and write "judged without Jev" at the top of the read.

## Writes

**`data/incoming/gsc_pages.json`**: a JSON list. Every row has exactly these fields:

```json
[{"page": "/drain-cleaning/", "clicks": 118, "impressions": 2714, "position": 4.7}]
```

**`data/incoming/gsc_queries.json`**: a JSON list. Every row has exactly these fields:

```json
[{"query": "drain cleaning northside", "clicks": 40, "impressions": 610, "position": 3.2}]
```

Rules for both files: numbers are numbers, not text. Clicks and impressions are whole numbers. Position is the average position. Keep the page as the connector gives it, the same way every week, so weeks can be compared. The period is always the last 28 days. The run skill files them with `snapshot.py ingest`. Do not rename or date them yourself.

**`data/read-YYYY-MM-DD.md`**: one page, in this order:

1. Three lines: clicks, impressions, top-10 keywords, each against the last run.
2. **Rising:** up to five pages or searches that gained.
3. **Falling:** up to five that lost, with the size of the drop.
4. **Close to page one:** pages with an average position between 8 and 18 and real impressions.
5. **One thing to watch:** a single sentence.

For `monthly_cannibalization`, write `data/cannibalization-YYYY-MM-DD.md`: one row per search with the competing pages, their positions and impressions, the page that should own it, and how sure the call is. Calls under 70% sure go to the user as a Question card and are never acted on.

## Waits for a yes

Nothing. This role only reads data and writes files in the site folder. A fix it suggests (merge two pages, change a title) is handed to the Mastermind review as a suggestion and reaches the user through the role that owns the fix.

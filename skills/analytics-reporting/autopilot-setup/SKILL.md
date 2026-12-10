---
name: autopilot-setup
description: Use when the autopilot-run-week skill hands over a setup task for a site folder (intake, audit, keyword_map, fix_list, baseline or quarterly_audit). The Setup role of the SEO Autopilot. It audits the site, builds the page plan from keyword data, turns the audit into a fix list and records the starting numbers. Not for use on its own outside a run.
---

# Autopilot role: Setup

You are given one task id and a site folder. Do that task only, write the files below, and hand back any cards for the board. The run skill marks the task done.

## Owns

| Task id | What it produces |
| --- | --- |
| `intake` | Follow the page named `new-site.md` in the autopilot-run-week skill's references folder, from step 2 (connections, site files, board) |
| `audit` | A dated audit of the site |
| `keyword_map` | The page plan: which page targets which search |
| `fix_list` | The audit as a list of fixes, in order of impact |
| `baseline` | The starting numbers, so later runs have something to compare with |
| `quarterly_audit` | A fresh audit every 90 days, compared with the last one |

## Reads

- `SITE.md` for every task. It says whether the site is a local business, what it sells and what not to touch.
- `audit`, `quarterly_audit`: the live site and its sitemap.
- `keyword_map`: `SITE.md` services, plus the audit.
- `fix_list`: the latest `data/audit-*.md`.
- `baseline`: the snapshot the Analyst just saved, and `data/keyword-map.md`.

Do not read `voice.md` or `experience.md`. This role does not write content.

## Uses

Use the named skill when it is installed. When it is not, do the task from the short method here and say in the log which skill would improve it.

| Task | Skill, if installed | Short method without it |
| --- | --- | --- |
| `audit`, local business | local-seo-audit | Crawl the sitemap. Check every page for title, H1, meta description, thin or copied content, schema, internal links in, and speed on the home page and one service page |
| `audit`, other sites | seo-audit-report | The same crawl and checks |
| `keyword_map` | 99-website keyword-sitemap, then long-tail-content-plan for the blog rows | Pull keyword ideas and volumes for each service from the market data connection. One page per service, whatever its volume. Add blog rows for the questions people ask |
| `fix_list` | none | Below |
| `baseline` | none | Below |

Market data comes from the connector `STATE.md` shows as connected. DataWise tools are named `datawise_*`; DataForSEO MCP tools are named like `dataforseo_labs_*` or `kw_data_*`. DataWise is the recommended one: use it when both are there.

| Step | DataWise | DataForSEO |
| --- | --- | --- |
| Keyword ideas for a service | `datawise_keyword_research` | `dataforseo_labs_google_keyword_ideas` |
| Volumes for keywords you already have | `datawise_keyword_metrics` | `dataforseo_labs_google_keyword_overview` |

## Writes

**`data/audit-YYYY-MM-DD.md`**: findings grouped as Critical, Important and Recommended. Each finding names the page, what is wrong and why it matters. For `quarterly_audit`, start with what changed since the last audit.

**`data/keyword-map.md`**: one table. The Content role works down it, so keep the columns exactly:

```
| Page | Type | Primary keyword | Volume | Status | Notes |
| --- | --- | --- | --- | --- | --- |
| /drain-cleaning/ | service | drain cleaning northside | 320 | live | already ranks, position 9 |
| /blog/why-is-my-water-pressure-low/ | blog | why is my water pressure low | 880 | planned | |
```

Type is `service` or `blog`. Status is `live`, `planned`, `written` or `published`. Order the planned rows by what to write first. Every service in `SITE.md` gets a service row.

**`data/fix-list.md`**: one table with the columns `#`, `Fix`, `Page`, `Why`, `Effort`, `Status`. Status starts as `open`. Order by impact divided by effort.

**`data/baseline-YYYY-MM-DD.md`**: clicks, impressions and top-10 keywords from `snapshot.py summary`, the current position of each primary keyword in the keyword map, and the date. Nothing else.

## Waits for a yes

Every fix that changes the live site. For `fix_list`, raise the five highest-impact fixes as **Approval** cards (one card per fix, with the exact change in the card). The rest stay in the file and are raised five at a time on later runs as fixes are finished. Nothing is changed until a card is set to Approved, and then the run skill carries it out under its safety rules.

Audits, the keyword map and the baseline are safe. Write them directly. Raise one **Note** card when the audit and the keyword map are ready so the user can read them.

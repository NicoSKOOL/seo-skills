---
name: serp-autopsy
description: "Use when someone asks why a page ranks #1 for a keyword, wants to reverse engineer a SERP, compare the top 10 against their own page, or run a \"SERP autopsy\". Pulls the live top 10 plus links, anchors, page text, site-level proxies, demand, Lighthouse and SERP history from DataForSEO, maps them to the leaked Google ranking buckets (ABC, NavBoost, Q*), and renders a designed HTML report with explicit limits."
---

# SERP Autopsy

"Reverse Engineer Anything", but for a search result. Keyword in, an evidence report out:
what the #1 result has that positions 2 to 10 don't, bucketed the way Google's own engineer
described ranking in the DOJ case, and what your page is missing against the field.

Cost: about $0.60 per keyword (DataForSEO). Runtime: about 90 seconds.

## The framing (non-negotiable)

Every finding is a **difference between ranking pages**, never a cause. The report must never say
"X is why it ranks". Reasons, all verified in the research behind this tool:
- The 2024 leak lists 14,014 attributes with **no weights or thresholds**.
- Google's HJ Kim (DOJ notes, Feb 2025): the docs don't give curves and thresholds; **click and query
  logs**, not the docs, are what would allow reverse engineering. We don't have those logs.
- Google: third-party authority scores "don't correspond to any of Google's own signals";
  E-E-A-T "isn't a specific ranking factor"; "no preferred word count".
- One SERP is n of about 10. A pattern, not a statistic.

## Workflow

Run from the skill folder (`~/.claude/skills/serp-autopsy`) in a Python 3 environment with
`requests` installed. Needs `DATAFORSEO_USERNAME` / `DATAFORSEO_PASSWORD` set in the environment
(see `.env.example`) and `yt-dlp` on the PATH for video results.

1. **Collect** (API calls, about $0.60)
   ```bash
   python scripts/collect.py --keyword "<keyword>" --site <yourdomain.com> \
       [--page <your url for this keyword>] [--location 2840] [--language en]
   ```
   Writes `runs/<slug>/collected.json`. Without `--page`, the page is found from the live SERP or Labs.
   Locations: 2840 US, 2036 AU, 2826 UK, 2124 CA, 2152 CL.

2. **Analyze** (free, offline)
   ```bash
   python scripts/analyze.py runs/<slug>
   ```
   Prints every signal: leader value, median of the rest, leader rank, verdict, your gap.
   Read this output before writing anything.

3. **Write `runs/<slug>/narrative.json`** (Claude). Keys:
   - `your_channel`: the user's YouTube channel name, so their videos get flagged (e.g. "Acme SEO"). Leave empty if they have no channel.
   - `headline`: one sentence, the single biggest pattern. A difference, not a cause.
   - `dek`: 2 to 3 sentences with the key numbers.
   - `takeaways`: 3 to 5 `{title, body}`. Each one quotes numbers that exist in analysis.json.
     Include at least one counter-pattern (where #1 does NOT lead) when there is one.
   - `moves`: 2 to 4 `{title, body, tests}`. Framed as tests; `tests` names the signal to watch.

   Before rendering, **check every number in the narrative against analysis.json**: counts like
   "every other page has zero" must be true for every row. No em dashes anywhere.

4. **Render** (free)
   ```bash
   python scripts/render.py runs/<slug>
   open runs/<slug>/report.html   # macOS; use xdg-open on Linux or start on Windows
   ```
   Open the actual file in a browser, never a localhost URL.

## What the report contains
Hero verdict + the top 10 as numbered evidence markers; findings; the five leak buckets with a
verdict each (A anchors, B body, Q* site quality, C demand, page experience) plus a fixed
"can't see" row; one dot strip per signal; your gaps + moves; subtopic coverage matrix; SERP
history bump chart; video results; the "what this can't see" band; method, sources, full data table.

## Signal map (leak bucket → endpoint)
| Bucket | Signals | Endpoint |
|---|---|---|
| A Anchors | page referring domains, anchor/query match, domain rank, site referring domains | `backlinks/bulk_pages_summary`, `backlinks/anchors`, `bulk_ranks`, `bulk_referring_domains` |
| B Body | exact query in title, H1 terms, heading share, term mentions, shared-subtopic coverage, word count (context only) | `on_page/content_parsing` |
| Q* Site | site keywords, site traffic, cluster depth (site keywords containing every query term), domain age (context only) | `labs/bulk_traffic_estimation`, `labs/ranked_keywords`, `whois/overview` |
| C Demand | brand search volume, keywords the page ranks for, page traffic | `google_ads/search_volume`, `labs/bulk_traffic_estimation` |
| Page experience | mobile Lighthouse performance, LCP, CLS (lab, not CrUX) | `on_page/lighthouse/live` |
| History | top 10 per stored snapshot (roughly monthly) | `labs/historical_serps` |

## Known limits
- Platform results (YouTube, Reddit, GitHub) are kept out of page-level comparisons; videos get their own panel.
- Some pages block parsing (shown as "could not be read", never silently dropped).
- Labs history is roughly monthly and missing for small keywords; the live SERP can move between calls.
- To make a claim stronger than "pattern on one SERP", run the autopsy across a cluster of related
  keywords and look for differences that repeat.

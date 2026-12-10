---
name: ai-click-audit
description: Use when someone wants to see which of their pages get clicked from Google AI Overviews and AI Mode, asks about the Search Console "Search generative AI" report (launched Dec 1, 2026), AI clicks or AI CTR, pages AI cites but nobody clicks, which page types win AI clicks, or drops a Search Console export of the generative AI report. Compares AI against regular search page by page and writes one fix per page that AI reads but nobody clicks.
---

# AI Click Audit

Find out which of your pages get clicked from Google's AI answers, which ones AI reads but nobody visits, and what to change.

**Core idea:** AI answers send clicks to very specific pages. Pages where the visitor has to *do* something on the site (a tool, a template, a booking, an account, a giveaway, fresh specific info) get clicked. Pages AI can answer in a line (definitions, best-of lists, comparisons, generic guides) get read and not clicked. Every "read, not clicked" page needs a reason to click that the AI answer can't hand over.

Scripts live in this skill's `scripts/` folder. Run them with `python` (3.10+; `pip install openpyxl` only for .xlsx exports). Work in `./ai-click-audit/<domain>/`.

## Step 1: Get the two exports

The AI data is not in the Search Console API yet, so it starts with two exports. Same property, same dates, both from the **Pages** tab. If the user hasn't attached them, give them these steps:

1. Search Console → **Performance → Search generative AI** → set the dates (last 3 months is good; the data starts May 18, 2026) → **Pages** tab → **Export → Download CSV**.
2. Search Console → **Performance → Search results** → **the same dates** → **Pages** tab → **Export → Download CSV**.

Optional, for Step 5: open **Insights**, find the **Generative AI features** card (query groups), and paste the topics and their bands as text or a screenshot. It is still rolling out, so it may be missing. Then you skip that part.

If the user can't tell which file is which: the AI export has no Position column.

## Step 2: Prepare

```bash
python scripts/prepare.py --ai <ai-export.zip> --all <search-results-export.zip> --out ai-click-audit/<domain>
```

It joins the two by URL and works out **regular = total minus AI** for each page, because Search Console already counts AI clicks inside the normal totals. Comparing AI with the total would compare a part with a whole that contains it. It guesses a page type from each URL, writes `pages.json` and prints every page as `ai_impr|ai_clicks|ai_ctr|reg_ctr|type|url`. Read the whole listing.

Stop and tell the user about any WARNING (swapped files, different date ranges, the 1,000-row export limit).

## Step 3: Check the page types

The guesses come from the URL only. Check them, above all for the pages with the most AI impressions:
- Open the page (WebFetch, or `curl` the title and H1) when the URL doesn't say what it is.
- A page that lets the visitor *do* something is a **Tool / calculator** or **Template / download** even if it lives under /blog/.
- "Best X", "X vs Y", "top 10", "alternatives", reviews of several products: **Comparison / best-of**.
- "What is X", glossary, meaning: **Definition**.
- One service in one town: **Location / service area**.

Types to use: Homepage, Service, Location / service area, Product, Category / listing, Blog / guide, Comparison / best-of, Definition, Tool / calculator, Template / download, Support / account, Giveaway, Navigational, Other. Put corrections in `plan.json` under `"types"` (URL → type).

## Step 4: Write one fix per "read, not clicked" page

A page is flagged when it has 100+ AI impressions and under 0.5% AI click-through (change with `--min-impressions` and `--low-ctr`; on a small site lower `--min-impressions` to 30). `build_report.py` lists the URLs that still need a fix. For each, read the page and write **one** concrete fix, one or two sentences: the thing the AI answer can't give, named for this page.

Pick from what gets clicked:

| Page is... | Give it |
|---|---|
| Comparison / best-of | A downloadable comparison sheet, a "pick for me" quiz, live prices, your own test results with photos |
| Blog / guide | A free template, checklist or calculator for the job the guide describes; your own data or screenshots |
| Definition | A worked example on the reader's own numbers, a checker tool, or merge it into a page that does something |
| Service / location | Instant quote, booking, real local proof (named jobs, photos, reviews from that area), prices |
| Product / category | Stock, price, delivery date, a size or fit finder |
| Homepage | Usually fine: brand searchers click the blue link. Only fix if it ranks for non-brand terms |

Never "add more content", "improve E-E-A-T" or "add FAQs". Each fix names the exact thing to build.

## Step 5: Next click magnets to build

If the user pasted query groups: pick up to 5 topics that are trending up where the site sits in a low band (0 to 20% or 20 to 40%). For each, name one click magnet to build (a tool, template, checklist, live data page) and the topic it serves.

No query groups: base the list on the page types that already win AI clicks on this site (Step 2 listing, "click magnets") and the topics of the biggest read-not-clicked pages.

Write these into `plan.json` under `"magnets"`.

## Step 6: Build the report

`ai-click-audit/<domain>/plan.json`:

```json
{
  "types": {"https://site.com/fuel-calculator/": "Tool / calculator"},
  "fixes": {"https://site.com/best-crm-tools/": "Add a free CRM comparison sheet (Google Sheet) with your own test scores, and link it in the first screen."},
  "magnets": [{"topic": "diesel price today", "build": "Live diesel price map by town", "why": "Trending up, you're in the 0 to 20% band"}],
  "notes": ["AI is 14% of Google clicks here, about Siege's 13.6% median."]
}
```

```bash
python scripts/build_report.py ai-click-audit/<domain>
```

It writes `ai-click-audit.html` (page types against Siege Media and StudioHawk benchmarks, the read-not-clicked list with your fixes, the click magnets, the build list, and a line for client reports) and `pages.csv` with every page.

## Step 7: Deliver

Give the user the path to `ai-click-audit.html` and open it. If you can publish an artifact, publish the HTML too. Then report in a few lines:
- AI click-through vs regular, and AI's share of Google clicks, against the benchmarks (Siege: 1.07% vs 1.46%, 13.6% share)
- the page type that wins and the one that loses
- the top 3 fixes by AI impressions
- anything you weren't sure about (page types that could go either way)

## Common mistakes

| Mistake | Fix |
|---|---|
| Comparing AI CTR with the total CTR | Total includes AI. Use regular = total minus AI (prepare.py does this) |
| Exports from different date ranges | Re-export both with the same dates |
| Exporting the Queries or Dates tab | The AI report has no queries. Use the Pages tab of both |
| Trusting URL-guessed types on big pages | Open the top pages and correct the type |
| Vague fixes ("improve content") | Name the thing to build on that page |
| Treating a low homepage AI CTR as a problem | Brand searchers click the blue link; that's normal |
| Saying these are new clicks | They were always in the Search Console totals. Now they're shown on their own |

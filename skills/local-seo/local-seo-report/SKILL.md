---
name: local-seo-report
description: Produce a weekly local-SEO report for a client by joining Google Search Console, Google Analytics 4, and Google Business Profile data (Windsor.ai, Zernio or Treg) into week-over-week deltas. Outputs a structured snapshot JSON (consumed by the local-seo-workplan skill) and a polished client-facing HTML report. This is the measurement layer of the 1-person local SEO business, it tells you what changed; the workplan skill turns that into what to do.
version: 1.0.0
requires:
  - The local-seo-audit skill present alongside this one (its gsc/ga4 scripts are reused for the data pulls)
  - GSC + GA4 OAuth already set up (same credentials the audit skill uses)
  - One Google Business Profile connection for the client: Windsor.ai (recommended, the google_my_business connector), Zernio (CLI plus the Node SDK, npm install @zernio/node) or Treg
  - A client.md for the client (a short markdown file you write once per client: domain, GSC and GA4 property)
  - Optional, the DataWise SEO connector (recommended) or the Windsor.ai connector for the Search Console read (see Step 0b)
---

# Local SEO, Weekly Report

This is the **measurement loop**. Once a week it pulls the numbers that matter from the
three places a local business shows up, Google Search (GSC), the website (GA4), and the
map/profile (GBP), and reports **what changed since last week**. It does not re-run the
full audit; it tracks deltas and surfaces new problems.

**Two outputs each run:**
1. `clients/<name>/reports/week-<date>.json`, structured data, the input the
   **local-seo-workplan** skill reads to decide what to work on.
2. `clients/<name>/reports/week-<date>.html`, a polished client-facing report (reuse the
   `local-seo-audit` skill's HTML style).

> You are Claude following this document. Run the commands, assemble the snapshot, compute
> the deltas, and render the report.

## Cadence
Run **weekly**, same day each week (e.g. every Monday) so the week-over-week windows line up
with the posting and review cadence.

---

## Step 0, Resolve the client's GBP account
Read `client.md` for the business name/domain. Run `zernio accounts:list --pretty`, find the
`googlebusiness` account whose name matches, and note its account `_id` (`<accountId>`). If
none matches, note "GBP not connected" and continue with GSC/GA4 only.

## Step 0b, Check which data connectors are present
The default path reads GSC and GA4 with the audit skill's OAuth scripts and the profile with
Zernio. A connector can stand in for some reads. Check your tool list:
- **DataWise SEO connector (recommended):** tools named `datawise_*`.
- **Windsor.ai connector:** `get_data` with the `searchconsole`, `googleanalytics4` and
  `google_my_business` connectors. See `references/windsor-adaptation.md` in this skill folder.
- **Treg:** Search Console, GA4 and Business Profile endpoints through the team's own Google
  connections (`catalog_search` then `call`).

Use a connector only where the table below names a tool. Every other read stays on the
default path.

| Step | Default | DataWise tool | Windsor.ai | Treg |
|------|---------|---------------|------------|------|
| 2: GSC totals, queries, striking distance | `gsc_audit.py`, `keywords.py` | `datawise_search_console` | `get_data` (`searchconsole`) | Search Console "search analytics" endpoint |
| 2: Indexation (URL Inspection) | `gsc_audit.py --inspect` | none, keep the script | none, keep the script | "inspect URL" endpoint |
| 3: GA4 | `ga4_audit.py` | none | `get_data` (`googleanalytics4`) | GA4 "run report" endpoint |
| 4: GBP performance + search keywords | `gbp_pull.mjs` (Zernio) | none | `get_data` (`google_my_business`, performance and search keyword fields; `get_fields` lists them) | Business Profile "daily metrics" and "search keywords" endpoints |
| 4: Unanswered reviews, posts published | Zernio CLI | none | `get_data` (`google_my_business`, review and local post fields) | "list reviews" and "list local posts" endpoints |
| 4 (extra): local pack positions, new reviews vs last period | none | `datawise_gbp_audit`, `datawise_rank_tracking` | none | none |

With DataWise for Step 2: run `datawise_search_console` with `action: list_properties` to find
the client's property, then `action: overview` with `range_days: 7` for this week's totals, and
`action: queries` (raise `limit`, sort by `impressions`) for the query list. Keep queries in
positions 8 to 20 as striking distance. DataWise has no page view and no URL Inspection, so
work out top movers by query against last week's snapshot, and still run
`gsc_audit.py --inspect` (or skip it and say so) for indexation.

## Step 1, Define the two windows
- **This week:** the last 7 days (e.g. `--from <today-7> --to <today>`).
- **Last week:** the 7 days before that, for the comparison.
GSC data lags ~2-3 days; GA4 ~1 day. Note the lag in the report rather than treating the most
recent day as final.

---

## Step 2, Pull GSC (reuse the audit skill's scripts)
Use the `local-seo-audit` scripts windowed to 7 days. Capture for this week vs last week:
- Totals: **clicks, impressions, average position, CTR** (with WoW change).
- **Top movers:** pages and queries that gained or lost the most clicks/position.
- **Striking distance:** queries in positions 8-20 (page-2, close to page 1).
- **Indexation:** money pages that are **not indexed but should be** (URL Inspection), this
  is a high-priority signal for the workplan.

```bash
# from the audit skill directory. Use the client's gsc_property from client.md.
python scripts/gsc_audit.py --property <gsc_property> --recon --days 7 --out /tmp/gsc.json
# keywords.py uses its own ~3-month window (no --days); pass brand terms to split branded vs not
python scripts/keywords.py  --property <gsc_property> --brand "<brand terms>" --out /tmp/kw.json
```
Striking-distance entries use keys `q`, `pos`, `impr`, `clicks`, `ctr`.

## Step 3, Pull GA4 (reuse the audit skill's scripts)
Capture this week vs last week:
- **Sessions, conversions** (with WoW change), channel mix, and **AI-assistant referrals**.
- Whether conversions are being tracked at all (if not, that's the #1 workplan item).
```bash
python scripts/ga4_audit.py --property <ga4_property> --out /tmp/ga4.json
```
Note: `ga4_audit.py` returns 90-day totals (`totals_90d` vs `totals_prev_90d`), channels,
`ai_referrals`, and `top_landing`, it does not take `--days`. For week-1 reporting use these
as-is and label the window "90d"; a true 7-day GA4 variant is a future enhancement.

## Step 4, Pull GBP (Zernio)
**Performance + search keywords** (SDK-only, the CLI can't return these). Use the bundled
helper:
```bash
node scripts/gbp_pull.mjs --account <accountId> --from <today-7> --to <today>
```
It returns the GBP performance metrics (CALL_CLICKS, WEBSITE_CLICKS,
BUSINESS_DIRECTION_REQUESTS, BUSINESS_IMPRESSIONS_*, BUSINESS_CONVERSATIONS) and the search
keywords customers used to find the business.

**Reviews** (count this week, average rating, how many still unanswered):
```bash
zernio inbox:reviews --accountId <accountId> --platform googlebusiness --limit 50 --pretty
zernio inbox:reviews --accountId <accountId> --platform googlebusiness --hasReply false --pretty
```

**Posts published this week:**
```bash
zernio analytics:posts --platform googlebusiness --from <today-7> --to <today> --pretty
```

**Local pack (optional, DataWise only).** If the client is a DataWise local project, run
`datawise_rank_tracking` with `action: list_projects` to get its `project_id`, then
`datawise_gbp_audit` with `period: 7`. It adds local pack keywords and positions (improved and
declined) and new reviews this week versus last. Add them to the snapshot as `gbp.localPack`.
Unanswered reviews and posts still come from the Business Profile connection (Windsor, Zernio or Treg).

---

## Step 5, Assemble this week's snapshot
Write `clients/<name>/reports/week-<date>.json`. Keep it structured so the workplan skill can
act on each field:
```json
{
  "weekEnding": "2026-06-15",
  "gsc":  { "clicks": 0, "impressions": 0, "avgPosition": 0, "ctr": 0,
            "topGainers": [], "topDecliners": [], "strikingDistance": [], "notIndexedShouldBe": [] },
  "ga4":  { "sessions": 0, "conversions": 0, "conversionTracking": true,
            "channels": {}, "aiReferrals": 0 },
  "gbp":  { "callClicks": 0, "websiteClicks": 0, "directionRequests": 0, "impressions": 0,
            "searchKeywords": [], "newReviews": 0, "avgRating": 0, "unansweredReviews": 0,
            "postsPublished": 0 },
  "source_lag_note": "GSC ~2-3d, GA4 ~1d"
}
```

## Step 6, Compute deltas
Load the **previous** `week-*.json` snapshot in `clients/<name>/reports/`. For every metric,
compute the change vs last week (absolute + %). If there is no previous snapshot (first run,
or GBP only just connected), report this week's values and mark deltas as "baseline, no prior
week". Note that newly connected GBP listings will have thin history for
the first week or two.

## Step 7, Render the client-facing report
Fill the bundled template **`templates/report.html.template`** with this week's values and
save the result to `clients/<name>/reports/week-<date>.html`. The template already carries the
house style (Fraunces / Schibsted Grotesk, forest/cream, grain, load animation), do **not**
redesign it; just replace the `{{TOKENS}}` and duplicate the `BEGIN/END` repeatable blocks
(striking-distance rows, AI-referral rows, focus items) once per item.

Token rules:
- Striking-distance `POS_CLASS` = `near` if position < 11, else `mid`; bar width % =
  `round(impr / max_impr_in_table * 100)`.
- Conversions card: keep the `flag` class + tag when conversion tracking is off or conversions
  are 0; otherwise drop the `flag` class and tag.
- `WEEK_LABEL` = "baseline" on the first run, else e.g. "vs last week".
- Sections: Search (GSC), Website (GA4 + AI referrals), Profile (GBP). Label each section's
  data window honestly (`GSC_WINDOW` 7d, `GA4_WINDOW` 90d, etc.). Keep copy client-friendly:
  outcomes, not jargon. The "This week's focus" items mirror the top of the work order.

---

## Output is the workplan's input
The snapshot JSON is deliberately shaped so **local-seo-workplan** can map each signal to an
action (page slipped to page 2 → refresh; not-indexed-but-should-be → fix; 0 posts this week
→ run gbp-posts; unanswered reviews → run reviews; conversions not tracked → set it up).
This skill only measures; it does not decide the work.

## Config fields read from client.md
| Field | Purpose |
|-------|---------|
| `name`, `domain` | Match the GBP account; identify the property |
| `gbp_account_id` *(optional cache)* | Zernio account id; re-verify each run |
| `gsc_property`, `ga4_property` | The GSC/GA4 properties the audit scripts query |

## Pairs with
- **local-seo-audit**, the one-time deep diagnosis; this is the recurring lightweight version.
- **local-seo-workplan**, consumes this report's JSON to produce the week's work order.
- **local-seo-reviews / local-seo-gbp-posts**, the actions the workplan dispatches.

# 9. Backlink Finder

**Job:** find local and niche link prospects (sites linking to the rivals but not the business, plus local and industry list pages) and draft one outreach email per prospect in Gmail. Never sends.

**Why it matters (one line):** local and niche links are what usually separate the top 3 from everyone else.

Needs: DataWise or DataForSEO (see the table in `references/connectors.md`), web search and fetch, Gmail (drafts). About 6 to 10 data calls: say so in one line.

## Step 1: Who links to the rivals

- Rivals: the top 3 from business.md (run Rivals Lite first if empty). Drop any giant (national chains, government sites).
- `backlinks_domain_intersection` with the rival domains as targets and the business's domain excluded, or `backlinks_referring_domains` per rival (limit 100) and build the gap yourself: domains linking to 2 or more rivals and not to the business. With DataWise: `datawise_backlinks`, view `referring_domains`, per rival and the business, then build the same gap.
- `backlinks_summary` (DataWise: `datawise_backlinks`, view `summary`) on the business's own domain for the "you have <n>" line.

## Step 2: Local and niche pages (web search, 6 to 8 queries)

`<city> <industry> directory`, `best <service> <city>`, `<suburb> community resources`, `<industry> resources <city>`, `<city> local business association`, `<industry> "write for us"`, `<city> <industry> news`, `<industry> providers list <state>`. Keep list pages, resource pages, community sites, local news, associations, event sponsors.

Say the raw count before filtering.

## Step 3: Throw out the junk (count each reason)

Drop: spam score over 30 (`backlinks_bulk_spam_score`, DataForSEO only; with DataWise only, judge spam from the page itself), sites selling links or guest posts, link farms and spam TLDs (.xyz, .top, .site with "seo" or "backlink" names), off-topic pages, social networks and forums, directories the owner can join themselves (send those to sub skill 8 instead).

## Step 4: Open each page (top 15 at most)

Fetch it. Keep it only if it loads, is on topic, doesn't already link to the business, and has a real contact (email, contact page, form or named author). Blocked = "check manually". Keep the best 10 at most. Five strong prospects is a good result: never pad.

## Step 5: Draft the emails in Gmail

One `create_draft` per prospect. Never a send tool.
- To: the contact found. Form only: no recipient, first line `[NOTE: send via form at <URL>]`.
- Subject: specific to their page, under 60 characters.
- Body under 120 words: one line proving you read their page; one line on why the business fits (a real fact from business.md); the exact page URL to link to; an easy ask (add to the list, consider for the next update, an article idea with a working title). Sign with the owner's name.
- No flattery padding, no link swaps, no payment offers, no keyword anchor text.

## Output

Make the report artifact (`references/report.md`, row "9 Backlink Finder"): your linking sites against the rivals', checked vs kept, the prospects table (site, page, why they'd link, contact), the outreach emails as drafts, and what was dropped by reason. In chat, 3 to 5 lines ending with: "Open Gmail, Drafts. Read each one, fix anything that isn't true, then send. I never send for you." (Preview: "The emails are in the report. Nothing was drafted in Gmail.")

## What the owner still does
Read and send the drafts. Links come from people, not tools.

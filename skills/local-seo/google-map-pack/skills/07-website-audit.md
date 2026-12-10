# 7. Website Audit

**Job:** check that the website agrees with the Google profile and makes calling easy: name, address and phone match, LocalBusiness schema, title tags with service and city, one page per service, area pages, tap-to-call, mobile speed, AI crawler access.

**Why it matters (one line):** Google checks that the website agrees with the profile, and the website is where the call happens.

Needs: web fetch. DataForSEO adds speed scores and a cleaner crawl. Read only: it drafts fixes, it never changes the site.

## Step 1: Collect the pages

Fetch `/robots.txt` and `/sitemap.xml` (or `/sitemap-index.xml`, `/sitemap_index.xml`). List the homepage, contact page, every service page and every area page (cap at 25 URLs). Show the count.

## Step 2: Check each page

For each page (fetch it, or `on_page_instant_pages`; retry with `enable_javascript: true` if the text is empty):

1. **NAP match:** name, address and phone in the footer and on the contact page vs business.md, character for character. Missing street address = a finding.
2. **LocalBusiness schema** (`application/ld+json`): present? Right type (the most specific one, e.g. `MedicalBusiness`, `Plumber`)? Name, address, phone, url, openingHours, areaServed, sameAs (Google profile and socials) match business.md?
   - Flag `aggregateRating` copied onto many pages, or a rating with no reviews shown on that page: Google treats self-serving review markup as spam.
3. **Title tag:** has the service and the city? Under 60 characters?
4. **H1:** one per page, names the service.
5. **Service coverage:** every service in business.md has its own page; every profile service has a page. List the missing ones.
6. **Area pages:** pages for the main suburbs in the service area? Flag near-copies (the same text with only the suburb name swapped).
7. **Tap-to-call:** a `tel:` link in the header or first screen on mobile.
8. **AI crawlers:** does robots.txt block GPTBot, ClaudeBot, PerplexityBot, Google-Extended or OAI-SearchBot? Say what each block means in one line (blocked = that AI can't read or cite the site).

## Step 3: Speed (DataForSEO)

`on_page_lighthouse` on the homepage and the top service page. Report the performance score (x 100) and the two biggest issues it lists. If it errors, say "no data".

## Step 4: The report

Score each finding Critical / Important / Nice to have, biggest impact first.

Make the report artifact (`references/report.md`, row "7 Website Audit"): headline, pages checked, whether it matches the profile, then the findings grouped Critical / Important / Nice to have (each: the finding, the page, the fix), and the speed scores.

Then **drafted fixes** in the report as `drafts` (Copy buttons), ready to paste:
- The NAP block for the footer and contact page (from business.md).
- Corrected LocalBusiness JSON-LD for the homepage (only facts from business.md, no aggregateRating unless real reviews are shown on that page).
- New title tags for each failing page.
- The robots.txt lines to allow AI crawlers, if they are blocked and the owner wants AI search visibility.

Add the Critical items to business.md "Open to-do".

## What the owner still does
Put the changes on the site, or hand the drafted fixes to their web person.

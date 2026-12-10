---
name: schema-llms-check
description: Use when someone asks whether they need special "AI schema" or an llms.txt file to show up in AI search, wants their classic structured data (schema markup, JSON-LD) checked on key pages, or wants an llms.txt file written for their site. Triggers on "do I need AI schema", "llms.txt", "check my schema", "structured data for AI search", "write my llms.txt".
---

# Schema and llms.txt Check

Checks the classic structured data on a site's key pages, fixes what is missing, and writes a plain llms.txt file. It is honest about what each one does and doesn't do.

Part of the "SEO is outdated" free kit. The outdated belief it answers (number 3 of 6): "Add llms.txt and special AI schema".

## What to tell the user up front

- **There is no special AI schema.** Google's own guide on AI features in Search (2026) says you don't need special markup to appear in AI Overviews or AI Mode.
- **llms.txt is not a ranking factor.** Adding one won't make a page rank higher on its own.
- **Classic schema still matters.** Proper structured data (Organization, LocalBusiness, Product, Service, Article, FAQPage where it is real) helps Google and other search engines understand what is on a page, exactly and instantly.
- **llms.txt is still worth having.** It is a short, plain summary of the business that makes the site easier for AI tools to understand. Cheap to add, no downside.

## Step 1: Inputs

- The domain.
- The 3 to 6 most important pages: home, main product or service pages, the about or contact page. If not given, take them from the main navigation.
- Business type (shop, local service, SaaS, publisher) if it isn't obvious from the site.

## Step 2: Check the schema on each page

Fetch each page's HTML and read every `<script type="application/ld+json">` block (and note any microdata). For each page list:
- the types found (e.g. Organization, Product, BreadcrumbList)
- what the page actually is, and the type it **should** have
- missing required or useful properties (e.g. Product without `offers` or `brand`; LocalBusiness without `address`, `telephone`, `openingHours`; Organization without `logo` and `sameAs` links to the social profiles)
- anything wrong: markup describing content that isn't visible on the page, fake reviews or ratings, FAQPage for questions that aren't on the page. Flag these as **remove**, they can hurt.
- the `sameAs` list: it should link the brand's real profiles (LinkedIn, YouTube, Instagram, X, TikTok, Facebook). This ties the website to the rest of the brand (see the **entity-profile-check** skill).

If the HTML is rendered by JavaScript and you can't see the schema, say so and suggest checking with Google's Rich Results Test (search.google.com/test/rich-results) or the Schema Markup Validator (validator.schema.org).

## Step 3: Fix list

For each page give a ready-to-paste JSON-LD block with the fixes, using only facts visible on the site. Where a needed fact isn't on the site (price, opening hours, phone), put a clearly marked placeholder and list it under "Facts to fill in". Never invent ratings or reviews.

## Step 4: Write llms.txt

Check `https://<domain>/llms.txt` first. If it exists, review it; if not, write one in this format:

```
# <Business name>

> One or two sentences: what the business does, for whom, and where.

## Main pages
- [Page name](https://...): one line on what it covers
- ...

## Products or services
- [Name](https://...): one line each

## About
- [About](https://...): who runs it, since when
- [Contact](https://...): how to get in touch
```

Plain words, real URLs from the site, no keyword stuffing. Tell the user to upload it to the root of the site as `llms.txt`.

## Step 5: Output

1. The honest summary (the four points at the top, two lines each at most).
2. A table: Page | Schema found | Should have | Fixes | Remove.
3. The JSON-LD blocks, one per page, each in a code block.
4. The llms.txt file in a code block.
5. Facts to fill in.

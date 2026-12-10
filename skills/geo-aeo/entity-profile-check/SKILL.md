---
name: entity-profile-check
description: Use when someone wants to check that their business shows up as one consistent brand across their website and social platforms (LinkedIn, YouTube, Instagram, X, TikTok, Facebook) for AI search, link those profiles to the website and Search Console, and get a simple posting plan. Triggers on "check my social profiles", "entity SEO", "brand consistency for AI", "connect my socials in Search Console", "be everywhere AI looks".
---

# Entity Profile Check

Checks that a business looks like the same business everywhere AI answers pull from, and links all of it back to the website.

Part of the "SEO is outdated" free kit. The outdated belief it answers (number 5 of 6): "My own website is the only place that matters".

## Why this matters

AI answers pull from everywhere, not just your website. You're not ranking a website, you're ranking an entity: the business as a whole. And Google Search Console now lets you connect social channels next to your website, so Google treats those profiles as part of your search presence.

## Step 1: Inputs

- Business name (the exact name used on the website) and domain.
- The person behind it, if the business is built around a founder or expert.
- Their profile URLs, or ask them to list which platforms they're on. If they don't know, search for the business name on each platform and show what you find for them to confirm. Never assume a profile is theirs without a yes.

## Step 2: Check each profile

For the website and each of LinkedIn (company page and the founder's personal profile), YouTube, Instagram, X, TikTok and Facebook:

| Check | What good looks like |
|---|---|
| Exists | There is a profile |
| Same name | Exactly the business name used on the website (same spelling, no extra words) |
| Same one-line description | Says what the business does and for whom, matching the website |
| Links to the website | Website URL in the bio or link field |
| Active | Posted in the last 30 days |
| Website links back | The site's footer, about page or Organization schema `sameAs` lists the profile |

Fetch public profile pages where you can. Where you can't (logins, blocked pages), ask the user to paste the bio and last post date.

## Step 3: Search Console

Tell the user to connect their social channels in Google Search Console next to the website property, if it is available in their account (it is rolling out; if they don't see it, note it to check again later). Do not claim it is there if they say they can't find it.

## Step 4: The posting plan (keep it simple)

- **LinkedIn: post from the personal profile**, not only the company page. AI answers mostly cite people's posts.
- Every other profile: **same name**, same one-line description, link to the website.
- Publish on each platform as often as can be kept up. Reuse: one idea becomes a LinkedIn post, a short video for YouTube Shorts, Instagram and TikTok, and a post on X.
- Each post answers one real buyer question (take them from the **question-sorter** or **ai-answer-test** skills).

## Step 5: Output

1. A table: Platform | Profile URL | Exists | Same name | Same description | Links to site | Active | Fix.
2. A one-line description to use everywhere (written from the website, no new claims).
3. The `sameAs` list for the website's Organization schema, as JSON, with only the confirmed profile URLs.
4. The posting plan from Step 4, with the first 4 post ideas based on their real buyer questions.

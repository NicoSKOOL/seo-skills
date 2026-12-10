# 3. Posts

**Job:** point it at a blog post. It rewrites it as a Google post under 1,500 characters with a Learn More button back to the original.

**Why it matters (one line):** regular posts show Google the business is active, and each one sends people to a real page.

Needs: Windsor. Without it, give the post as copy-paste text plus the button link.

## Step 1: Find the source

- The owner gave a URL: use it.
- No URL: read the blog (business.md "Blog URL", or `/blog`, or the RSS feed) and list the 5 newest posts with dates. Skip any already used (run log). Pick the newest one about a top-3 service and say why.
- Read the last Google post date (Windsor Posts fields, newest `post_create_time`, or from the Profile Optimiser run). Say "Last Google post: <n> days ago."

## Step 2: Write the post

- 100 to 250 words, never over 1,500 characters. The first 2 lines show before "more", so the point goes first.
- Line 1: the benefit or the news, with the service and the city.
- 2 or 3 short lines from the article, in plain words. Nothing that isn't in the article or business.md.
- One next step that matches the button.
- No phone numbers or links in the text (the button does that). No hashtags, no emoji, no ALL CAPS.
- Sensitive businesses: no client details (see `references/rules.md`).
- Button: `LEARN_MORE` to the original blog post URL.
- Image: the article's own featured image (`og:image`) if it is a public JPG or PNG at least 250 x 250 px. Otherwise no image. Never stock, never AI-generated.

## Step 3: Approve, then publish

Put the draft in the report artifact (`references/report.md`, row "3 Posts"). In chat, show the short version:
```
GOOGLE POST DRAFT
<text>
(<n> characters)
Button: Learn more -> <URL>
Image: <URL or "none">
Source: <blog URL>
Reply "post", "post with: <your edit>", or "skip".
```
- The first 3 posts always wait for "post". After 3 approved posts (count in business.md "Approvals"), a scheduled run may publish on its own. The owner can say "back to drafts" any time.
- Publish with Windsor `execute_action`, action `create_local_post`: `summary`, `cta_type: "LEARN_MORE"`, `cta_url`, `photo_url` if there's an image.
- Read it back (Posts fields: `post_state` LIVE, `post_search_url`) and log: `<date> | posts | "<first 8 words>" | source <URL>`.

Weekly scheduled run: one post a week, newest unused blog post. Nothing new: say so in one line and stop.

## What the owner still does
Approve the first few posts, then let it run weekly.

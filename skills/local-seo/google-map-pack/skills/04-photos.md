# 4. Photos

**Job:** pull recent Instagram photos and upload the right ones to the Google profile, skipping duplicates.

**Why it matters (one line):** fresh photos keep the profile looking alive, and most businesses already take them for Instagram.

Needs: Windsor (Google profile, and the business's Instagram if connected). No Instagram connected: ask the owner to paste 3 to 5 Instagram post links or a shared photo folder link.

## Step 1: Read both sides

- **Instagram:** if `get_connectors` shows the business's Instagram under `instagram`, read its recent posts with `get_data` (`date_preset: "last_3m"`); take the media URL, permalink, caption, media type and date fields named by `get_fields`. Otherwise use the links the owner pasted (fetch each post page and take its `og:image`). Instagram image links expire: use them in the same run.
- **Profile:** Windsor Photos fields (`date_preset: "last_2years"`): count, newest photo date, which categories are empty.
- Say: "Profile: <n> photos, newest <date>. Instagram: <n> recent posts."

## Step 2: Pick

Keep a photo only if all are true:
- A real photo from the business (not a flyer, quote card, meme, text graphic or logo).
- Not already on the profile (compare captions, dates and the run log; never upload the same post twice).
- No client faces unless business.md says consent is OK. No house numbers, number plates, screens with personal data, or children. For NDIS, health and aged care: no identifiable clients at all unless the owner confirms consent for that photo.
- Video posts: skip (the connection uploads photos only), but tell the owner which video would be good to add by hand.

Pick up to 3 per run: an empty or thin category first, then a top-3 service, then the newest. Pick a category for each: AT_WORK (doing the job), TEAMS (staff), EXTERIOR, INTERIOR, PRODUCT, ADDITIONAL. Never COVER, PROFILE or LOGO without asking.

## Step 3: Approve, then upload

Put the picks and the skips in the report artifact (`references/report.md`, row "4 Photos"). In chat, show the short version:
```
PHOTOS READY: <n>
1. <Instagram post link> -> <category> (<why this one>)
2. ...
Skipped <n>: <reasons, e.g. "2 show clients' faces, 1 is a flyer">
Reply "upload", "upload 1 and 3", or "skip".
```
- The first batch always waits for "upload". After one approved batch, a scheduled weekly run may upload on its own.
- Upload with Windsor `execute_action`, action `upload_media` (`photo_url`, `category`). If a link has expired, fetch a fresh one once; still failing, skip and say why.
- Confirm each shows in the media list. Log: `<date> | photos | <category> | <Instagram post link>`.

## What the owner still does
Keep posting on Instagram. Skip anything with clients' faces you don't have consent for.

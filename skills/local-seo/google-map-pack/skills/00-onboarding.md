# 0. Onboarding

**Job:** learn the business once. Read the website and the Google profile, ask the owner only what you could not find, and write `business.md` from `references/business-template.md`.

**Why it matters (say this in one line):** every fix depends on one correct set of business facts. Without it, each skill guesses.

## Step 1: Ask for the starting point (one message)

"Give me your website and your business name as it shows on Google. If you have more than one location, tell me which one." Accept a Google Maps link instead of a name.

## Step 2: Read what already exists (no questions yet)

Do all of this in parallel, in one turn.

1. **Website:** fetch the homepage, the contact page, the about page, and every service page you can find from the menu and `/sitemap.xml` (cap at 8 pages). Collect: name, address, phone as written in the footer and contact page, services and their page URLs, areas named, hours, booking link, Instagram link, blog URL, and any `LocalBusiness` schema (look for `application/ld+json`).
2. **Google profile:**
   - With Windsor: find the location (`get_connectors`, connector `google_my_business`), then read the profile details, reviews (total, average, how many have no reply), photo count and last post date with the fields in `references/connectors.md`.
   - Without Windsor: `business_data_business_listings_search` with `title: "<name>"` near the city (`location_coordinate: "<lat>,<lng>,20"`, `limit: 5`). Confirm the match by website domain or phone. DataWise only: `datawise_local_reviews` with `business_name: "<name> <city>"` gives the name, rating, category and recent reviews.
3. **Tone of voice:** read the 5 most recent owner replies to reviews (if any) and the homepage wording. Describe the tone in 3 words.

## Step 3: Show what you found, then ask only the gaps

Show a compact block: what you found and where (website / profile), and every place they disagree. Disagreements between the website and the profile are findings: list them plainly, for example "Address: missing on the website and on the profile."

Then ask every gap in **one message** (never several rounds), each pre-filled with your best reading so the owner can reply "all fine" or fix only what's wrong. Skip any question the site or profile already answered. The full list to draw from:

- **Name, address, phone:** exact name as on signage; address, or "service-area business, address hidden"; the main phone; the page the profile should link to.
- **Services and area:** top 3 services; services they don't want calls for; prices to publish or "no prices"; suburbs served (20 max); the main search phrase (suggest "<top service> <city>").
- **Voice and alerts:** reply tone (your 3 words plus one sample reply from a real review); sign-off name; words to avoid; the email for bad review alerts; whether client faces are OK in photos.

In preview mode, or if the owner said "go" or "you decide", don't wait: write business.md with your best readings marked `(unconfirmed)` and carry on.

If the owner says "skip" or "you decide", fill the field with your best reading and mark it `(unconfirmed)`.

## Step 4: Write business.md

Fill `references/business-template.md`. Set the approval window end date to 14 days from today. Save it (see "Saving business.md" in `references/connectors.md`).

## Output

Make the report artifact (`references/report.md`, row "0 Onboarding"). In chat, 3 to 5 lines: the biggest gaps found, the guesses to confirm, then start Rivals Lite straight away (one line with the cost) unless the owner only asked for onboarding.

## What the owner still does
Confirm every field marked `(unconfirmed)`, the address above all.

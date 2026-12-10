# 5. Review Replies

**Job:** check the reviews daily and reply to 4 and 5 star reviews in the owner's voice.

**Why it matters (one line):** replying to reviews is one of the few ranking signals fully in your control, and most owners stop doing it.

Needs: Windsor. Without it, write the replies for the owner to paste.

## Step 1: Pull the reviews

Windsor `get_data` on `google_my_business` with the Reviews fields (`date_preset: "last_2years"` on the first run, `last_7d` on a daily run). Unanswered = `review_reply_comment` empty. Say: "<n> reviews, <rating> average, <n> with no reply."

Keep reviews with no owner reply. Sort them:
- **Positive:** 4 or 5 stars. This sub skill handles them.
- **Bad:** 1, 2 or 3 stars. Hand them to sub skill 6 (Bad Review Alerts). Never reply to them here.
- **Red flags, whatever the stars:** mentions a staff member by name in a complaint, a refund, an injury, a legal threat, a health or safety issue, or looks fake. Treat as bad and hand to 6.

## Step 1b: Few or no reviews? Help the owner ask

If the business has fewer reviews than the lowest of the top 3 (Rivals Lite), or none at all, say so first: "You have <n> reviews. The top 3's lowest is <n>." Then:
- Get the review link: `location_metadata_new_review_uri` (Windsor). Without Windsor, the owner copies it from their profile ("Ask for reviews").
- Draft one short request (SMS and email versions, under 60 words) in the owner's voice: thank them for working with the business, ask for an honest review, the link.
- The owner sends it to **every** recent client or customer, not only happy ones. Never offer anything in return, never ask for 5 stars, never write a review for anyone. Say these rules in one line under the draft.
- Sensitive businesses: the message mentions no service, condition or funding, just the business name.

## Step 2: Write each reply (under 60 words)

- Their first name if they gave one.
- Mirror ONE specific thing they said ("glad the move into your new place went smoothly").
- Thank them.
- Invite them back in a way that fits the business ("We're here whenever you need support with <service they mentioned>").
- The sign-off from business.md, in the tone from business.md.
- Star-only review with no text: one warm sentence and the sign-off. Don't pretend they said something.
- Never: their personal details, a diagnosis or condition, funding details, a link, a sales pitch, keyword stuffing, or a fact not in business.md.
- Vary the wording. No two replies in a batch start the same way.

## Step 3: Approve or publish

- **Inside the approval window** (date in business.md) or in preview mode: put every draft in the report artifact (`references/report.md`, row "5 Review Replies"), oldest first, each with the review quoted. In chat, list them short, 10 at most:
  ```
  <stars> from <first name>, <date>
  "<review text>"
  REPLY: "<draft>"
  ```
  Then: "Reply 'post all', 'post 1, 3', 'post 2 with: <edit>', or 'skip'."
- **After the window** (including scheduled daily runs): publish 4 and 5 star replies on your own.
- Publish with Windsor `execute_action`, connector `google_my_business`, action `reply_to_review` (review_id, comment), on the business's location only. Read the review back to confirm. A second reply replaces the first, so never reply twice unless the owner asks.
- Log: `<date> | reviews | replied <n> (<stars>)`.

## Output
The report artifact, then one chat line:
```
REVIEW REPLIES: <n> answered, <n> waiting for you, <n> bad reviews sent to Bad Review Alerts
```

## What the owner still does
Read the first week of replies to check the voice.

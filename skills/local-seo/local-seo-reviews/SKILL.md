---
name: local-seo-reviews
description: Monitor a client's Google Business Profile reviews on a regular cadence and draft on-brand replies. Auto-publishes replies to positive and neutral reviews; queues replies to negative reviews for the business owner's approval before publishing. Runs through Windsor.ai (recommended), Zernio or Treg. The "reviews" half of the GBP delivery system for a 1-person local SEO business.
version: 1.0.0
requires:
  - One Google Business Profile connection for the client, any of these. Windsor.ai (recommended, the google_my_business connector), Zernio (the CLI, npm install -g @zernio/cli, zernio auth:check returns success) or Treg (the profile connected as a Google connection)
  - A client.md knowledge base for the client (a short markdown file you write once per client)
---

# Local SEO, Google Business Profile Review Manager

Responding to Google reviews quickly and well is one of the highest-leverage recurring
tasks in local SEO: it lifts ranking signals, shows prospects the business is active and
cares, and turns a bad review into a recovery story. This skill runs that loop for you.

**What it does each run, for one client:**
1. Pulls reviews that have **not yet been replied to** from their Google Business Profile.
2. Classifies each (positive / neutral / negative / rating-only).
3. Drafts an on-brand reply for each.
4. **Auto-publishes** replies to positive and neutral reviews.
5. **Holds** replies to negative reviews and presents them to the business owner for
   explicit approval before anything is published.
6. Prints a short digest and flags any new negative review immediately.

> You are Claude following this document. Do the reasoning steps yourself (matching
> accounts, classifying, drafting). Run the commands for the connection you have (see
> "Pick the connection" below). There is nothing to `pip install`.

---

## How often to run it
Respond to reviews within **24-48 hours**. Run this skill on that cadence. Scale to the
client's review volume: a business getting a couple of reviews a week is fine daily or
every other day; a high-volume location may want it twice a day. The owner approval step
for negatives means a human is always in the loop, so a scheduled "morning GBP run" that
drafts everything and queues negatives is the intended model.

---

## Pick the connection
Check your tool list and use the first one present. The steps below show Zernio commands;
with Windsor or Treg, do the same step with the tool in this table.

| Step | Windsor.ai (recommended) | Zernio | Treg |
|------|--------------------------|--------|------|
| Find the client's location | `get_connectors`, the `google_my_business` account matching the business | `zernio accounts:list` | the team's Google Business connection, list its locations |
| Unanswered reviews | `get_fields` then `get_data` (`google_my_business`, the review fields: id, rating, text, reply) and keep rows with no reply | `zernio inbox:reviews ... --hasReply false` | the "list reviews" endpoint, keep reviews with no reply |
| Publish a reply | `execute_action` `reply_to_review` with `review_id` and `comment` | `zernio inbox:review-reply` | the "reply to review" endpoint |

Windsor's `reply_to_review` replaces an existing reply, the same as Google. **Treg:** the profile connected in Treg as one of the team's own Google connections. Over MCP use `catalog_search` then `call`; in a terminal `treg catalog search "<task>"` then `treg call`. Search by the task ("Google Business reviews", "reply to review", "local post", "business performance") and read the endpoint with `catalog_get` before calling it.

## Step 0, Identify the client's Google Business Profile account
Do not assume an account ID. Discover it.

1. Read the client's `client.md` to learn the business **name**, **domain**, and location.
2. List the connected accounts:
   ```bash
   zernio accounts:list --pretty
   ```
3. Find the entry where `platform` is `googlebusiness` and the `displayName` /
   `metadata.selectedLocationName` matches this client's business name (confirm with the
   domain/location if several could match). Note its account `_id`, this is the
   `<accountId>` used in every command below.
4. If no `googlebusiness` account matches this client, **stop** and tell the operator the
   client's GBP isn't connected in Zernio yet (it must be connected before this skill can publish).

> Read-only fallback: if the DataWise SEO connector is present (tools named `datawise_*`),
> `datawise_local_reviews` (with `place_id`, or `business_name` plus city) returns the newest
> reviews with text. You can classify them and draft replies (Steps 2 and 3) for the owner to
> post by hand. Nothing publishes this way: replies only go out through Windsor, Zernio or Treg. DataWise may not
> show which reviews already have an owner reply, so check each one on the profile first.

> Optional: cache the resolved account id as `gbp_account_id` in the client's `client.md`
> frontmatter so future runs skip the lookup. Always re-verify it still matches.

---

## Step 1, Pull un-replied reviews
Fetch only reviews that still need a reply:
```bash
zernio inbox:reviews --accountId <accountId> --platform googlebusiness --hasReply false --limit 50 --pretty
```
For each review you get back, record: `reviewId`, `rating` (1-5), `author`, review `text`
(may be empty), and `createdAt`.

### Maintain a state file (idempotency + audit trail)
Keep a JSON file at `clients/<name>/gbp/reviews.json`. It is the memory that stops you
re-drafting or double-replying, and it is the source for the monthly client report.

One entry per review, keyed by `reviewId`:
```json
{
  "reviewId": "<id>",
  "rating": 5,
  "author": "Jane D.",
  "text": "…",
  "createdAt": "2026-06-14T…",
  "classification": "positive",      // positive | neutral | negative | rating_only
  "draft": "…",                       // the reply you wrote
  "status": "published",              // new | drafted | published | awaiting_approval | approved
  "publishedAt": "2026-06-15T…"
}
```
On each run: add any review not already in the file. Skip reviews already `published`.
Never reply to a review whose `status` is already `published`.

---

## Step 2, Classify each new review
- **Positive**, 4-5 stars.
- **Neutral**, 3 stars.
- **Negative**, 1-2 stars.
- **Rating-only**, any rating with no written text (handle specially; you can't reference
  specifics that aren't there).

---

## Step 3, Draft a reply
Read `client.md` first for the business **name**, **brand voice**, the public
**`review_contact`** (phone/email the owner wants unhappy customers to use), and whether
this is a **`sensitive_niche`** (e.g. health, disability/NDIS, legal, finance).

General rules for every reply:
- Use the reviewer's first name if available.
- Reference something specific from their review so it never reads as a template.
- **Vary the wording**, do not send ten reviews the same "Thanks for your feedback!"
- Keep the business's brand voice. Sign off as the business, not as an agency.
- Keep it concise (2-4 sentences).

**Positive (4-5★):** acknowledge what they praised, thank them warmly, and invite them to
come back / use the service again.
> "Thanks so much, {name}, we're thrilled the {service} hit the mark. We'd love to help
> again whenever you need us!"

**Neutral (3★):** thank them, briefly acknowledge the concern they raised, and invite them
back to make the next experience a 5-star one.

**Negative (1-2★):** acknowledge the experience, thank them for taking the time to share
feedback, apologise that it fell short (without admitting legal fault), and direct them to
contact the owner at **`{review_contact}`** so it can be resolved directly.
> "Thank you for taking the time to share this, {name}. We're sorry your experience didn't
> meet the standard we aim for. We'd genuinely like to put it right, please reach out to
> us directly at {review_contact} so we can help."

**Rating-only:** keep it short and warm. For a positive rating-only, a brief thank-you. For
a negative rating-only, invite them to share what happened and give the `review_contact`.

### Privacy & safety guardrails (ALWAYS on; hard-enforced when `sensitive_niche: true`)
- **Never confirm the reviewer was a client/customer/patient.** ("Thank you for the
  feedback", not "thank you for being our client.")
- **Never reference health, personal, financial, or case details**, even if the reviewer did.
- **Never disclose private information** or argue the specifics publicly. Take it offline
  via `review_contact`.
- Never admit legal liability. Never be defensive or sarcastic.
- If a review looks **fake, spam, or policy-violating** (competitor, off-topic, abusive),
  don't reply, flag it to the operator to report to Google instead.

Write each draft into the review's `draft` field and set `status` to `drafted`.

---

## Step 4, Publish (approval gate)
Default approval policy is **negatives only**: positive and neutral replies publish
automatically; negative replies wait for the owner. The policy is per-client, read
`review_approval` from `client.md` (`negatives_only` default | `all` | `graduating`). For a
`sensitive_niche` client, recommend `all` to the operator.

**Auto-publish** each positive / neutral draft:
```bash
zernio inbox:review-reply <reviewId> --accountId <accountId> --message "<draft>"
```
On success set `status` to `published` and record `publishedAt`.

> Before publishing live to a real client's listing for the first time, do a **dry run**:
> show the operator the exact replies you are about to post and the commands, and only run
> them after they confirm.

**Negative replies:** do **not** run the publish command. Set `status` to
`awaiting_approval` and add them to the approval queue (Step 5).

---

## Step 5, Negative-review approval flow
Write pending negatives to `clients/<name>/gbp/pending_approval.md`, one block each:
- The original review (stars, author, date, full text)
- Your drafted reply
- The exact command that will publish it once approved

Present this to the operator (who relays to the business owner). When the owner approves a
reply (optionally with edits), publish it:
```bash
zernio inbox:review-reply <reviewId> --accountId <accountId> --message "<approved reply>"
```
Then set `status` to `published`, record `publishedAt`, and remove it from the queue. If the
owner edits the reply, publish their version verbatim.

---

## Step 6, Digest & alert
At the end of every run, print a short summary:
- New reviews found, by classification
- Replies auto-published (positive/neutral)
- Replies **awaiting owner approval** (negative), list them
- **🔴 ALERT** any brand-new negative review prominently so the owner hears about it fast

---

## Reporting (feeds the monthly client report)
Because every reply is logged in `reviews.json` with timestamps, you can report each month:
total reviews, average rating, number replied to, and approximate response time. This is the
proof-of-work that justifies the retainer, surface it in the client's monthly report.

---

## Config fields this skill reads from `client.md`
| Field | Purpose |
|-------|---------|
| `name`, `domain` | Match the client to the right `googlebusiness` account in Zernio |
| `gbp_account_id` *(optional cache)* | Resolved Zernio account `_id`; re-verify each run |
| `review_contact` | Public phone/email used in negative-review replies |
| `sensitive_niche` | `true` for health/disability/legal/finance → privacy guardrails hard-on |
| `review_approval` | `negatives_only` (default) · `all` · `graduating` |

## Multi-client
For an operator running several clients, repeat this whole flow per client (loop over each
`clients/<name>/`). Each client keeps its own `reviews.json` and approval queue.

## Pairs with
- **local-seo-audit**, its NAP / GBP cross-check.
- **local-seo-citations**, the "Build Authority" push (reviews + citations + links).
- **local-seo-gbp-posts** *(separate skill)*, the posting half of GBP delivery.

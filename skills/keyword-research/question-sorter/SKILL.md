---
name: question-sorter
description: Use when someone wants to find the questions people ask around a buying search (the fan-out questions AI answers are built from), sort each one into "answer it on the product or service page", "give it a blog post" or "skip it", and check which ones their website already answers. Triggers on "find the questions around my keyword", "fan-out questions", "what questions should my page answer", "sort these questions", "where does this question go", "topical authority gaps".
---

# Question Sorter

One buying search becomes the list of questions a buyer needs answered, each sorted into where it belongs on the site, then checked against the site. The output is the gap list: the questions nobody on your site answers yet.

Part of the "SEO is outdated" free kit. The outdated belief it answers (number 1 of 6): "I rank for the keyword I target".

## Why this matters

In Google AI Mode and ChatGPT search, one question can set off several searches behind the scenes, and the answer is built from all of them. Google's own example: someone asks how to deal with a lawn full of weeds, and Google also searches best weed killers, removing weeds without chemicals and stopping them growing back. The keyword you rank for is one piece of that answer. A site with one product page misses every other search the answer was built from.

## Be honest about the data

The questions this skill pulls are the "People also ask" questions Google shows around a search. They are NOT Google's internal fan-out searches: nobody outside Google can see those. They are the closest public view of the same kind of question. Say this in the output. Never call them "Google's fan-out queries".

## Step 1: Inputs

Ask for (or take from the message):
1. **What they sell and who buys it**, in one line (e.g. "commercial espresso machines for independent cafes").
2. **The top buying search**: the search someone types right before they buy (e.g. "best commercial espresso machine for small coffee shop"). Up to 3.
3. **Their website** (domain), so you can check what is already answered.
4. **Country and language** for the search data. Default: the country of the domain.

## Step 2: Pull the questions

Use the **DataWise** connector's People Also Ask tool (`datawise_people_also_ask`) for each buying search (depth 1 first; depth 2 only if depth 1 returns fewer than 8 questions, it is slow). Also take any related searches it returns.

No DataWise connector? Tell the user how to add it, once:
> In Claude: Settings > Connectors > Add custom connector > paste `https://mcp.datawiseseo.com/mcp` > Connect. It takes about 30 seconds. ChatGPT also takes it as a connector.

If they don't want to connect anything, ask them to paste the "People also ask" questions from a Google search of their buying search (open 3 or 4 so more load), and work from those.

Merge near-duplicates ("how much is a commercial espresso machine" and "commercial espresso machine price") into one question, keeping the clearest wording.

## Step 3: Sort every question

Use this rule, and give the one-line reason for each:

| Bucket | Rule | Example (espresso machines for cafes) |
|---|---|---|
| **Product or service page** | Asked right before someone buys the thing: price, fit, can I buy, what's included, delivery, warranty, setup | "How much is a commercial-grade espresso machine?", "Can I buy an espresso machine for my business?" |
| **Blog post** | A bigger research question (informational) asked while still deciding. Group similar ones: one post answers the group, not one post per question | "What espresso machines do most coffee shops use?", "Why is La Marzocco so expensive?" |
| **Skip** | Not your customer, or nothing you can honestly answer | "Is DeLonghi or Breville better?" (home machines, not your buyer) |

Rules while sorting:
- **No thin pages.** Google's own warning: don't make a page for every sub-question. Fewer real, concise answers beat a pile of empty pages. Group blog questions into a few posts; most product questions become a short section on the page that already exists.
- Never invent a question that wasn't in the data. You may add at most 3 obvious buying questions the user's own business clearly gets (pricing, delivery area, lead time), marked "(added, not from the data)".

## Step 4: Check the site

For each question kept (product page and blog buckets):
1. Find the page on the site that should answer it: fetch the sitemap (`/sitemap.xml`, `/sitemap_index.xml`) or the main navigation, and pick the closest product, service or blog page.
2. Fetch that page and look for a real answer: a heading or paragraph that answers the question directly. A passing mention is not an answer.
3. Mark it: **Answered** (quote the first sentence of the answer), **Weak** (mentioned but not answered clearly), or **Missing**.

If you can't fetch pages, say so and ask the user to paste the page text or URLs.

## Step 5: Output

A short summary first:
- how many questions were found, kept per bucket and skipped
- how many are Missing or Weak: **this is the gap**
- the 3 to 5 gaps to fix first (product page gaps before blog gaps, because they sit closest to the sale)

Then one table, sorted by bucket then status (Missing first):

| Question | Bucket | Why | Page it belongs on | Status | What to add |
|---|---|---|---|---|---|

"What to add" is one line: "a heading with this question and a 2-sentence answer under it" for product pages, or "add to the post on <group>" for blog questions.

Offer the table as a CSV file as well. End with the honest note about the data (Step "Be honest about the data") in one sentence.

## Next step

For writing the answers themselves, use the **paragraph-capsule-check** skill from the same kit: the question becomes the heading and the paragraph under it answers it straight away and makes sense on its own.

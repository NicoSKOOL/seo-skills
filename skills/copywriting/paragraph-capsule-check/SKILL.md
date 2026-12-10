---
name: paragraph-capsule-check
description: Use when someone wants to check whether the paragraphs on their pages make sense on their own (so Google AI Mode, AI Overviews or ChatGPT search can lift and cite them), find the weak ones and rewrite them with the content capsule technique. Triggers on "does this paragraph stand on its own", "check my paragraphs", "content capsule", "rewrite for AI citations", "passage test", "make my page citable".
---

# Paragraph Capsule Check

Takes the paragraphs that answer a business's most important buying questions, tests each one on its own with nothing above or below it, and rewrites the ones that fail with the content capsule technique.

Part of the "SEO is outdated" free kit. The outdated belief it answers (number 2 of 6): "Write a great page and I'll get picked".

## Why this matters

Google pulls specific passages from a page, not the whole page. A page can be great and the one paragraph it grabs can be useless on its own. ChatGPT search works the same way: it reads chunks of a page, and early ones count most, not the whole thing.

- **Weak:** "It also comes with these features, which make it perfect for a cafe like yours." On its own it means nothing. Which product? Which features?
- **Strong:** names the product, says who it is for, and puts the limit right next to the claim.

## The content capsule technique

1. **The heading is the question**, worded the way a buyer asks it.
2. **The paragraph right under it answers that question straight away**, in the first sentence.
3. **It makes sense on its own**, without the paragraph above or below it: no "it", "this", "these", "as mentioned above" pointing outside the paragraph.
4. **Names the thing**: product, service, brand, place. Says **who it is for**.
5. **The limit sits next to the claim** ("holds 2 litres, enough for about 40 coffees an hour, so it suits a small cafe, not a chain").
6. **Important answers come early on the page.** Don't make the reader (or the AI) dig: put the key buying questions near the top, as long as the page still reads naturally.

## Step 1: Inputs

Ask for:
- **The pages** (URLs) that answer the most important buying questions, or the paragraphs pasted in.
- **The buying questions** (up to 20). If they ran the **question-sorter** skill, use its "Product or service page" questions. If not, ask for them, or derive them from the page's headings and say so.

Fetch each URL. If you can't, ask for the text.

## Step 2: Find the paragraph for each question

For each buying question, find the paragraph on the page that answers it (usually right under the matching heading). If there is none, mark it **No answer on the page** and move on: that is a gap, not a rewrite.

## Step 3: The stand-alone test

Copy each paragraph out on its own, as if pasted into a blank document, and score it:

| Check | Pass when |
|---|---|
| Answers the question in sentence 1 | The first sentence gives the answer, not background |
| Stands alone | No pronoun or reference that needs the text around it |
| Names the thing | Product, service or brand named in the paragraph |
| Says who it's for | The buyer type is named |
| Limit next to claim | Any claim carries its condition or limit in the same sentence or the next |
| Length | About 40 to 90 words; one idea |

A paragraph that fails "Answers in sentence 1" or "Stands alone" is **Rewrite**. Fails only one of the others: **Tweak**. Passes all: **Keep**.

## Step 4: Rewrite

For every Rewrite and Tweak:
- Keep the facts. **Never add a number, feature, price or claim that isn't in the original page.** If the answer needs a fact the page doesn't have (a price, a capacity), leave a clearly marked blank like `[price range]` and list it under "Facts to fill in".
- Write the heading as the buyer's question, then the capsule paragraph.
- Keep the site's voice: same person (we / I), same spelling (US or UK).

Don't chop the whole page into tiny chunks. Only the important paragraphs need to stand on their own.

## Step 5: Output

Summary: how many paragraphs checked, Keep / Tweak / Rewrite counts, questions with no answer on the page.

Then for each paragraph:

**Question:** ...
**Page:** URL
**Verdict:** Rewrite (fails: stands alone, names the thing)
**Before:** the original paragraph
**After:**
### The question as a heading
The capsule paragraph.

End with "Facts to fill in" (if any) and "Questions with no answer on the page" (these need a new section, written the same way).

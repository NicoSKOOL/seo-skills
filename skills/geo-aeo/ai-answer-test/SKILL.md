---
name: ai-answer-test
description: Use when someone wants to check how AI search answers (Google AI Mode, Gemini, ChatGPT search) treat their business for the questions real buyers ask - whether they show up, are only cited or actually recommended, which customer the AI thinks they're for, what strengths and weaknesses it attaches, and which sources it pulls from - and track it week to week. Triggers on "am I being recommended by AI", "cited vs recommended", "AI answer test", "test set of buyer questions", "track AI search visibility weekly".
---

# AI Answer Test (10-question test set)

Runs the 10 questions a business's real buyers ask through the AI search engines and records, for each one, whether the business is cited, recommended, or missing, and why. Run the same 10 again every week.

Part of the "SEO is outdated" free kit. The outdated belief it answers (number 4 of 6): "Getting mentioned by AI means I'm winning".

## Why this matters

**Being cited isn't being chosen.** Your content can be used to build the answer while the answer recommends your competitor: you won the footnote but lost the sale. Even a mention can be the wrong one, for example recommending a supplier of cafe chains to someone with a home coffee machine.

So track three things separately:
1. **Cited**: your page is one of the sources.
2. **Recommended**: the answer tells the buyer to choose you.
3. **Converted**: the lead, call, sale or booking that actually came in (from their own analytics or CRM, not from the AI).

## Step 1: The 10 questions

Ask for the 10 questions real buyers ask. Best sources: their emails, DMs, contact-form messages, sales call notes, reviews. If they paste a dump (an email export, a list of messages), pull the questions out of it yourself, merge duplicates, and keep the 10 closest to a buying decision. Show the list and get a yes before running.

Also get: business name, domain, what they sell and to whom (the right customer), and 2 to 4 main competitors.

## Step 2: Run them

For each question, get the answer from each engine available:
- **Google AI Mode / AI Overviews**, **Gemini**, **ChatGPT search**.
- If the **DataWise** connector is connected, use its AI visibility / AI mentions tools (`datawise_ai_visibility`, `datawise_ai_mentions`) for the engines it covers.
- For engines you can't query, give the user the exact questions to paste and ask them to paste back each answer with its source links (a screenshot or copied text is fine).

Never guess an answer. If an engine wasn't checked, mark it "not run".

## Step 3: Record, per question and engine

| Field | What to write |
|---|---|
| Shows up? | Yes / No |
| Cited or recommended? | Cited only / Recommended / Both / Neither |
| Which customer it thinks you're for | e.g. "home baristas" vs "cafe chains" |
| Strengths it attaches | its own words, short |
| Weaknesses it attaches | its own words, short |
| Competitors recommended instead | names |
| Sources it pulls from | the URLs it lists (your pages, directories, reviews, Reddit, LinkedIn, YouTube...) |

## Step 4: Open the sources

For every answer where the description of the business is wrong (wrong customer, old product, old prices, old positioning), open the sources it cited and find where the wrong idea comes from. Usually it is:
- an old product or service page that was never updated
- a directory profile with old positioning
- an old review site, press mention or social bio

List each one as a fix: Source URL | What it says | What it should say | Who can change it (you / ask the site owner).

## Step 5: Output

1. **Scoreboard**: out of 10 questions per engine: shows up, cited, recommended. One line on the gap between cited and recommended.
2. **The table** from Step 3 (also as a CSV file named `ai-answer-test-<YYYY-MM-DD>.csv`, so next week's run can sit next to it).
3. **Fix list** from Step 4, wrong descriptions first.
4. **Reminder**: run the same 10 questions next week, same engines, and compare. Add a third column for conversions from their own data (leads, calls, sales): that is the number that matters.

## Weekly re-run

If a previous CSV is given, compare: for each question and engine, what moved (Neither > Cited > Recommended, or back), and which fixes from last week might explain it. Don't claim a fix caused a change from one week of data; say "possibly".

---
name: prompt-research
description: Use when someone wants to know what people ask ChatGPT about a service or product, do "prompt research" instead of (or next to) keyword research, find questions Google's keyword tools can't see, see the background searches (fan-out queries) ChatGPT runs and who it cites, or improve a service page so ChatGPT and AI search cite it. Takes a service page URL plus the service, and returns the real questions with volumes, the facts ChatGPT looks for, what the page is missing, sections to add and a drafted FAQ.
---

# Prompt Research

Find the questions people really ask ChatGPT about a service, the facts ChatGPT goes looking for when it answers them, and exactly what a service page needs to add to be the page it cites.

**Core idea:** on Google people type short searches ("water heater repair"). In ChatGPT they ask the whole question ("how much is a service call for a hot water heater?"). Keyword tools count the first kind and barely see the second. To answer, ChatGPT runs its own background searches (fan-out queries). Those show the facts it wants: a price, a call-out fee, a city, a brand, the year. A page that states those facts plainly is citable. A page that says "call us for a quote" is not.

Scripts are in this skill's `scripts/` folder. Python 3.10+, no extra packages. Work in `./prompt-research/<domain>/`.

## Step 0: What you need

1. **Data, one of two ways:**
   - **DataWise connector (recommended, easiest, no terminal):** if the `datawise_fan_out_queries` and `datawise_keyword_metrics` tools are available, use them (Step 1A). Works inside Claude or ChatGPT.
   - **DataForSEO API (alternative):** credentials from https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f (API Access), set as `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` (Step 1B). One full run costs a few cents.
   If neither is available, tell the user how to connect DataWise or get DataForSEO credentials, and stop.
2. **From the user:** the service page URL, the service in a few words ("water heater repair"), and the country (default United States). Ask only for what is missing.

## Step 1A: Pull the questions with DataWise

1. `datawise_fan_out_queries` with `keyword` = the core noun of the service (for "water heater repair" use "water heater"), `limit` 100. It returns the real ChatGPT prompts whose conversations touch the topic (`type: question`) and the background searches ChatGPT ran (`type: fan_out`), with monthly AI search volume. ChatGPT data is United States, English.
2. Call it again with `only_fan_out: true`, `include_volume: false`, `limit` 300 to read every background search.
3. `datawise_keyword_metrics` on the 30 to 50 most relevant questions (without the "?") to get Google volume. 0 or no data means Google's keyword tool doesn't see it.
4. Write `prompt-research/<domain>/questions.json` so the report can be built:
   `{"keyword": ..., "location": "United States", "platform": "chat_gpt", "total_questions": <prompts_matched>, "fan_out": [all fan-out queries], "questions": [{"question": ..., "ai_volume": ..., "google_volume": ..., "cited": [], "fan_out": []}]}`
   This path has no monthly trend or cited pages; don't claim either.

Then go to Step 2.

## Step 1B: Pull the questions with the DataForSEO API

Use the core noun of the service as `--keyword` (for "water heater repair" use "water heater"; for "emergency roof leak repair" use "roof leak"). A word that is too narrow finds few questions.

```bash
python scripts/fetch_questions.py --keyword "water heater" --location "United States" --out prompt-research/<domain>
```

It saves `questions.json` and prints the top 50 as `ai_vol|google|first->last|question|cited domains|fan-out`. Read all of it.

- `google` is the Google Ads monthly volume. `TOO LONG` means Google's keyword tool refuses the phrase (more than 10 words). `none` means Google has no data.
- `first->last` is the oldest and newest month of the ChatGPT trend (about a year apart).
- If the results drift off the service (for "water heater repair": brand lawsuits, solar heaters), ignore those rows and, if needed, rerun with `--must <word>` (for example `--must cost`) for a focused second pull.

## Step 2: Read the page

```bash
python scripts/read_page.py --url <service page URL> --out prompt-research/<domain>
```

It prints the title, headings, prices, phone numbers and years it found, and saves the full text in `page.json`. Read the full text before judging what the page covers. If the fetch fails, ask the user to paste the page text.

## Step 3: Pick the questions that belong on this page

From the top 50, keep the 10 to 15 that a customer of **this** service would ask before hiring (cost, symptoms, repair or replace, how long, which brand, who to call, timing). Drop questions about other services, lawsuits and news. Keep the volumes as given.

## Step 4: List the facts ChatGPT looks for

Read the fan-out queries of the kept questions (with DataWise: the full fan-out list from Step 1A) and the pages ChatGPT cites (DataForSEO path only). Name each fact it keeps searching for: price ranges, call-out or diagnostic fee, a city or area, the current year, brands serviced, how long the job takes, warranty, emergency or same-day service, licensing. For each one, check if the page states it.

Look at what the cited local pages have in common (open one or two with `read_page.py`): usually the city in the headings, real price ranges, the year, a phone number. Say so in the summary when it's true.

## Step 5: Check every kept question against the page

For each kept question: **covered** (name the heading), **partial** (mentioned but not answered plainly), or **missing**. Then write the action in one sentence.

## Step 6: Write plan.json and build the report

Write `prompt-research/<domain>/plan.json`:

```json
{
 "service": "water heater repair in Fairfax, VA",
 "summary": "Two sentences: the biggest gap and the one fact to add first.",
 "facts": [{"fact": "Call-out / diagnostic fee", "on_page": false, "why": "Fan-out: 'water heater plumber service call diagnostic fee cost 2026'", "fill_in": "Your call-out fee in $ and what it includes"}],
 "questions": [{"q": "how much is a service call for a hot water heater?", "status": "missing", "where": "", "action": "Add the call-out fee to the cost section"}],
 "add_sections": [{"h2": "What a Water Heater Service Call Costs in Fairfax", "covers": ["how much is a service call for a hot water heater?"], "notes": "What to put in it, in one or two sentences."}],
 "faq": [{"q": "Is it worth repairing a 10-year-old water heater?", "a": "Draft answer in plain words, with [FILL: your number] wherever a real fact is needed."}]
}
```

Then:

```bash
python scripts/build_report.py --dir prompt-research/<domain>
```

Open `report.html` and give the user a short summary: the top 3 questions with ChatGPT vs Google volume, the facts missing from the page, and the first section to add.

## Rules

- **Never invent prices, fees, years in business, reviews or guarantees.** Facts the user must supply go in as `[FILL: ...]`. Typical ranges from cited sources can be quoted only with their source.
- **AI volumes are DataForSEO estimates.** Say "about" or "estimated". Use them to rank questions, not as traffic forecasts.
- **Don't oversell the Google gap.** Short "near me" searches still live on Google. The point is the questions asked before the call.
- Write the FAQ in the business's voice, short answers first, no filler, no em dashes.
- A question on another service gets a note ("belongs on your tankless page"), not a section here.

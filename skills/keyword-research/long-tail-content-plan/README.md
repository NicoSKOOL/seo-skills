# Long-Tail Content Plan

Find the long questions Google already shows your site for, but your pages don't answer, and get a spreadsheet that tells you exactly what to write and where.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

A skill for [Claude Code](https://claude.com/claude-code) (also works in Codex). Built for Google's core updates on "longer and more complex questions".

Bundle: SEO is outdated free kit (seo-is-outdated-kit).

**Who it is for:** site owners, content leads and SEO consultants with a Google Search Console property who want a content plan from real long-tail queries.

## What it does

1. **Pulls your long questions** (6+ words) from Google Search Console, either through [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) or from a Search Console export you download.
2. **Cleans out the noise**: pasted spreadsheet headers, bot queries and other junk that shows up in Search Console.
3. **Reads your pages** to see what they already answer.
4. **Groups questions by answer.** If two questions get the same 2-sentence answer, they're one heading. A few hundred queries usually become 30 to 60 headings.
5. **Decides where each heading goes**: a new section on a page that already ranks, a rewrite, or a new page.
6. **Builds the sheet** (.xlsx, and a live Claude Sheet if your Claude has artifacts).

On one test site: 341 long questions → 55 headings across 33 pieces of content, including 3 new pages.

## What you get

| Tab | What's on it |
|---|---|
| **Read me** | What the numbers mean and how to use the sheet |
| **Content plan** | Your to-do list. One row per heading to write, grouped by page, with priority, action (Add section / Rewrite / New page) and why |
| **Search terms** | Every question Google showed you for, and the heading that answers it. Only one wording per heading is the one you write; the rest are covered by it |

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan -a codex` |
| claude.ai | Download [long-tail-content-plan.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/long-tail-content-plan.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `long-tail-content-plan.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO is Outdated Kit** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-is-outdated-kit.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan --skill question-sorter --skill paragraph-capsule-check --skill schema-llms-check --skill ai-answer-test --skill entity-profile-check --skill revenue-scoreboard
```

After installing, from the skill folder (needs Python 3.10+):

```bash
pip install -r requirements.txt
```

## Requirements

- Python 3.10+ and `openpyxl` (see `requirements.txt`).
- Google Search Console data: a Performance export, or a Search Console connection through [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) (optional).
- No API keys.

## Use

**Option A: with Windsor (best).** Connect Google Search Console in [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) and add the Windsor connector to Claude. Then ask:

> Build my long-tail content plan for example.com

Windsor gives the page Google showed for every question, so the "new page or existing page" call is exact.

**Option B: with a Search Console export.**
1. Search Console → Performance → Search results → last 3 months.
2. Add filter → Query → Custom (regex) → Matches regex → `^(\S+\s+){5,}\S+$`
3. Export → **Download CSV** (the .xlsx export stops at 1,000 rows).
4. In Claude Code: *"Here's my Search Console export, build my long-tail content plan"* and drop the .zip.

## How to write each heading

Put the question as a heading, the way people search it. Right under it, answer it in about two sentences that make sense on their own. Then add the detail. That's what gets picked up by AI Overviews and AI answers.

## License

MIT. See [LICENSE](LICENSE).

---

## Part of AI Ranking

This is one of the free tools from **AI Ranking**, the community where we learn how to get businesses found on Google and recommended by AI (ChatGPT, Google AI Overviews, Perplexity).

**Free community:** [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free)
Every free skill in one place, with setup guides.

**Premium:** [skool.com/ai-ranking](https://skool.com/ai-ranking)
For when you want help, not just tools:
- Support when a skill or a site gets stuck
- 1-1 sessions
- Live Q&A calls
- The full training on how to rank in AI search

**Live SEO data for Claude:** [DataWise SEO](https://datawiseseo.com) connects Claude to live keyword, ranking, backlink, local and AI visibility data.

Built by [Nico Gorrono](https://airankingskool.com/about/)

# AI Click Audit

See which of your pages get clicked from Google's AI answers (AI Overviews and AI Mode), which ones AI reads but nobody visits, and exactly what to change on each.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

A free skill for Claude, from AI Ranking. Built on the Search Console "Search generative AI" report Google launched on December 1, 2026.

## What it does

1. **Joins two Search Console exports** (the AI report and normal Search results, Pages tab, same dates).
2. **Compares like with like.** AI clicks were always inside your normal totals, so it works out regular = total minus AI for every page.
3. **Sorts every page by type**: homepage, service, location, product, category, blog, comparison, definition, tool, template, support and more.
4. **Shows your page types** against published benchmarks (Siege Media's 143 sites, StudioHawk's 30 sites, Lily Ray's patterns).
5. **Flags "read, not clicked" pages** (lots of AI impressions, under 0.5% AI click-through) and writes one concrete fix for each.
6. **Lists the click magnets** you already have, and the next ones to build from your query groups.

## What you get

An HTML report with five parts: your page types (AI vs regular click-through), read-not-clicked pages with a fix each, your click magnets, the next click magnets to build, and a line to paste into client reports. Plus `pages.csv` with every page.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill ai-click-audit
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill ai-click-audit -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill ai-click-audit -a codex` |
| claude.ai | Download [ai-click-audit.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/ai-click-audit.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `ai-click-audit.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

```bash
pip install openpyxl   # only needed for .xlsx exports
```

## Use

1. Search Console → Performance → **Search generative AI** → last 3 months → **Pages** tab → Export → Download CSV.
2. Search Console → Performance → **Search results** → the **same dates** → **Pages** tab → Export → Download CSV.
3. Optional: Insights → the **Generative AI features** card → screenshot your query groups (still rolling out, so you may not have it yet).
4. Drop both files (and the screenshot) into Claude and say:

> Run the AI Click Audit on my site

The AI data isn't in the Search Console API yet, which is why it starts with exports.

## Requirements

- Two Google Search Console exports (Search generative AI report and Search results, Pages tab). No API keys.
- Python 3.10+. `pip install -r requirements.txt` (`openpyxl`) only for .xlsx exports.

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

# autopilot-analyst

The Analyst role of the SEO Autopilot. It pulls 28 days of Search Console data by page and by query, saves it in the fixed JSON shape the run scripts expect, writes a one-page read of what rose and fell, and checks monthly for pages competing for the same search (cannibalization). It never changes the site.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** anyone running the SEO Autopilot. It is called by autopilot-run-week, not used on its own.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-analyst
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill autopilot-analyst -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill autopilot-analyst -a codex` |
| claude.ai | Download [autopilot-analyst.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/autopilot-analyst.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `autopilot-analyst.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO Autopilot** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-autopilot.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-content --skill autopilot-links --skill autopilot-analyst --skill autopilot-run-week --skill autopilot-setup --skill cite-me
```

After installing:

This skill is one of five that make up the SEO Autopilot. Install all five together, plus cite-me (`npx skills add NicoSKOOL/seo-skills --skill cite-me`).

## Requirements

- autopilot-run-week (it calls this skill and files the data with `snapshot.py`).
- Google Search Console through [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) or a similar connector. Without one, save a Search Console export (Pages.csv and Queries.csv, or the zip) in the site's `data/incoming/` folder.
- **Needs:** the [DataWise SEO](https://datawiseseo.com) connector (recommended) or the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector, for rankings.
- Optional: a cannibalization skill such as jev-cannibalization (with an OpenRouter key, env var `OPENROUTER_API_KEY`).

## Example prompt

Inside an Autopilot site folder:

> Run this week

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

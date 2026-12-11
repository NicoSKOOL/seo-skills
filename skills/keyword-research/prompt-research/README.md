# Prompt Research

Finds the questions people actually ask ChatGPT about a service, the background searches (fan-out queries) ChatGPT runs to answer them, and the sites it cites. Then checks your service page question by question and tells you which facts, sections and FAQ answers to add so the page becomes citable. Produces a clean `report.html`.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** local service businesses, SEO consultants and content writers improving service pages for ChatGPT and AI search.

## What you get

- The top real ChatGPT questions for your service, with an estimated monthly AI volume and a one-year trend
- Google's volume next to each one (most are near zero, or too long for Google's keyword tool)
- The fan-out queries ChatGPT runs and the sites it cites
- A page check: covered, partly answered or missing, question by question
- The facts to add (call-out fee, prices, city, brands), sections to add and a drafted FAQ with `[FILL: ...]` gaps for your real numbers

It never makes up your prices, fees or reviews. Anything only you know is left as `[FILL: ...]`.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill prompt-research
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill prompt-research -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill prompt-research -a codex` |
| claude.ai | Download [prompt-research.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/prompt-research.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `prompt-research.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Requirements

One data source:
- **Needs:** the [DataWise SEO](https://datawiseseo.com) connector (recommended, no terminal needed): uses its `datawise_fan_out_queries` and `datawise_keyword_metrics` tools.
- Or [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) API credentials (pay as you go): set the environment variables `DATAFORSEO_USERNAME` (or `DATAFORSEO_LOGIN`) and `DATAFORSEO_PASSWORD` (from app.dataforseo.com, API Access). The script calls the DataForSEO API directly and adds the monthly ChatGPT trend and the pages ChatGPT cites, which the DataWise path does not have. A full run costs a few cents. See `.env.example`.

Python 3.10+, standard library only.

## Example prompt

> Run prompt research on https://example.com/water-heater-repair/ for water heater repair in the United States.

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

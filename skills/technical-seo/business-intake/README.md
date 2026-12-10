# 99 Website: Business Intake

Step 2 of the 99 Website pack. Learns the business by interview (new build) or by crawling the old site and asking only about the gaps (rebuild), and writes everything into `sites/<slug>/business/`. Every later step reads those files and never asks again.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/technical-seo/business-intake/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill business-intake
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill business-intake -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill business-intake -a codex` |
| claude.ai | Download [business-intake.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/business-intake.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `business-intake.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **99 Website** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/99-website-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill 99-website --skill astro-build --skill auto-fix --skill business-intake --skill deploy-and-connect --skill gbp-sync --skill keyword-sitemap --skill seo-foundation --skill setup-check --skill site-audit --skill site-design --skill site-images
```

## Requirements

- **Needs:** Node 18+. No data tool.

## Use

> Start a 99 website build for example-plumbing.com.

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

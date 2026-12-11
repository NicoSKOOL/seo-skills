# 99 Website: Setup Check

Step 1 of the 99 Website pack. One screen that says what works, what does not, and the one-line fix for each problem: Node, Cloudflare login, Lighthouse, Chrome, keys, the design skills, Modern Web Guidance, and the keyword data connector. It changes nothing except `.99-website/setup.json` in the current folder.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/technical-seo/setup-check/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill setup-check
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill setup-check -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill setup-check -a codex` |
| claude.ai | Download [setup-check.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/setup-check.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `setup-check.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **99 Website** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/99-website-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill 99-website --skill astro-build --skill auto-fix --skill business-intake --skill deploy-and-connect --skill gbp-sync --skill keyword-sitemap --skill seo-foundation --skill setup-check --skill site-audit --skill site-design --skill site-images
```

## Requirements

- **Needs:** Node 18+. Checks the [DataWise SEO](https://datawiseseo.com) or [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector and fal.ai.

## Use

> Run the 99 website setup check.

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

# 99 Website: GBP Sync

Step 11 of the 99 Website pack. Makes the Google Business Profile and the website describe the same business: reads the profile (read only), compares name, phone, website, services, service area, categories and description, and proposes changes. Each change needs its own yes.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/technical-seo/gbp-sync/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill gbp-sync
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill gbp-sync -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill gbp-sync -a codex` |
| claude.ai | Download [gbp-sync.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/gbp-sync.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `gbp-sync.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **99 Website** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/99-website-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill 99-website --skill astro-build --skill auto-fix --skill business-intake --skill deploy-and-connect --skill gbp-sync --skill keyword-sitemap --skill seo-foundation --skill setup-check --skill site-audit --skill site-design --skill site-images
```

## Requirements

- **Needs:** a Google Business Profile connector: the [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) `google_my_business` connector or PostProxy.

## Use

> Check the Google Business Profile against sites/example-plumbing.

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

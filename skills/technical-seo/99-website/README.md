# 99 Website

The master command of the 99 Website pack. It builds a whole SEO website that scores 99 on Lighthouse (Astro on Cloudflare Pages) by running the other 11 skills in order: setup check, business intake, keyword site map, design, images, build, SEO foundation, audit, fix loop, deploy and Google Business Profile sync. It asks for the business details once, stops at each human checkpoint, and resumes where it left off.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/technical-seo/99-website/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill 99-website
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill 99-website -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill 99-website -a codex` |
| claude.ai | Download [99-website.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/99-website.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `99-website.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **99 Website** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/99-website-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill 99-website --skill astro-build --skill auto-fix --skill business-intake --skill deploy-and-connect --skill gbp-sync --skill keyword-sitemap --skill seo-foundation --skill setup-check --skill site-audit --skill site-design --skill site-images
```

## Requirements

- **Needs:** all 12 pack skills installed side by side (this skill reads `../<step>/SKILL.md`). Node 18+, a Cloudflare account, Chrome and Lighthouse. Keyword data for the keyword-sitemap step (DataWise SEO recommended, DataForSEO, or pasted keywords; see that skill). A fal.ai key (`FAL_KEY`) for generated images. The design skills `design-taste-frontend` and Impeccable. Run `setup-check` first.

## Use

> Build an SEO website for Ana's Paver Patios in Tampa.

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

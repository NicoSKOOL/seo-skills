# Local SEO Citations Finder (Claude Code skill)

Find the citation / business-directory listings (free **and** paid) a local business
should be on, using deep web research scoped to its exact niche and service area. Produces
a prioritized, submission-ready `citations.md`, the manual / Tier-1 lever in the
"Build Authority" push (alongside reviews and links).

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

> Built for the video: *How I'd Start a 1-Person Local SEO Business With Claude AI in 30 Days.*

## Why it exists
Generic "top 50 directories" lists waste the operator's time on listings that don't matter
for the niche. This skill researches the directories worth submitting to for *this exact*
business + location, and keeps the NAP consistent so the citations actually help ranking.

## What it does
1. **`build_query.py`** reads the client's `client.md` and writes a scoped research question
   covering four directory categories: general, industry-specific, local/regional, and data
   aggregators.
2. **deep-research skill** runs that query (parallel web search + source verification) and
   returns a cited report of real, currently-operating directories.
3. **`nap_block.py`** pulls the canonical NAP (name/address/phone/website) from `client.md`
   and flags anything missing, so every listing is submitted identically.
4. Distill the report into `clients/<name>/citations.md`: grouped by category, free-first,
   with a "do these first" priority block.

## Requirements
- A populated `client.md` (niche, services, areas and location, written once per client).
- The **deep-research** skill installed.
- Python 3 (standard library only, no pip install, no API keys).

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-citations
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill local-seo-citations -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill local-seo-citations -a codex` |
| claude.ai | Download [local-seo-citations.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/local-seo-citations.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `local-seo-citations.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Local SEO Pack** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/local-seo-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit --skill local-seo-citations --skill local-seo-gbp-posts --skill local-seo-recon --skill local-seo-report --skill local-seo-reviews --skill local-seo-workplan
```

After installing:

1. Make sure the **deep-research** skill is available.
2. Run the workflow in `SKILL.md`.

## Tiering
- **Tier 1 (DIY / < ~3 clients):** work the `citations.md` list by hand.
- **Tier 2 (scale / > ~3 clients):** push the same NAP through **BrightLocal** to build/clean
  citations at volume.

## Data
- **Needs:** no paid data tool. The deep-research skill and web search do the work.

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

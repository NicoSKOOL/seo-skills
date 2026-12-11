# Local SEO, Weekly Report (Claude Code skill)

A portable instructional skill that produces a **weekly local-SEO report** for a client by
joining **Google Search Console + Google Analytics 4 + Google Business Profile** data into
week-over-week deltas. It tells you *what changed*; the companion `local-seo-workplan` skill
turns that into *what to do*.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

> Built for the video: *How I'd Start a 1-Person Local SEO Business With Claude AI in 30 Days.*
> The measurement layer of the GBP/SEO delivery system.

## Two outputs each run
1. `clients/<name>/reports/week-<date>.json`, structured data (the `local-seo-workplan`
   skill's input).
2. `clients/<name>/reports/week-<date>.html`, a polished client-facing report (same visual
   style as the `local-seo-audit` report).

## How it works
Claude resolves the client's GBP account via `zernio accounts:list`, pulls GSC + GA4 with the
**audit skill's existing scripts** (windowed to 7 days), pulls GBP performance + search
keywords via the bundled `gbp_pull.mjs` (Zernio Node SDK), pulls reviews/posts via the Zernio
CLI, assembles a weekly snapshot, computes deltas vs the previous week, and renders the HTML.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-report
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill local-seo-report -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill local-seo-report -a codex` |
| claude.ai | Download [local-seo-report.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/local-seo-report.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `local-seo-report.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Local SEO Pack** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/local-seo-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit --skill local-seo-citations --skill local-seo-gbp-posts --skill local-seo-recon --skill local-seo-report --skill local-seo-reviews --skill local-seo-workplan
```

## Requirements
- The **`local-seo-audit`** skill present alongside this one (its `gsc_*`/`ga4_*` scripts are
  reused). GSC + GA4 OAuth set up as in the audit skill.
- **Zernio CLI** authenticated, plus the **Zernio Node SDK**:
  ```bash
  npm install -g @zernio/cli && zernio auth:check
  npm install @zernio/node
  ```
- The client's Google Business Profile connected in Zernio.
- A `client.md` with `gsc_property`, `ga4_property`, `domain`.

## Note on a freshly connected GBP
GBP performance has thin history for the first week or two after connecting a listing, so
early reports will show "baseline, no prior week" for the profile metrics. This is expected.

## Data
- **Needs:** Search Console and GA4 through the audit skill's OAuth scripts, or the [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) connector for both (see [references/windsor-adaptation.md](references/windsor-adaptation.md)), or the [DataWise SEO](https://datawiseseo.com) connector for Search Console. Plus one Business Profile connection: [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) (recommended), [Zernio](https://zernio.link/nicolas-gorrono) or [Treg](https://treg.to/?ref=nico-z9898).
- **Optional:** if the client is a DataWise local project, the [DataWise SEO](https://datawiseseo.com) connector also adds local pack positions and the review trend.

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

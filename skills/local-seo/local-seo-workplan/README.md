# Local SEO, Weekly Work Order (Claude Code skill)

A portable instructional skill that turns a client's **weekly report into a prioritized work
order**, the short list of what to actually do this week, each item tagged with the skill
that carries it out. This is the decision layer: the `local-seo-report` skill says what
changed; this one says what to do.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

> Built for the video: *How I'd Start a 1-Person Local SEO Business With Claude AI in 30 Days.*

## How it works
Claude reads the latest `local-seo-report` snapshot (GSC/GA4/GBP deltas) plus the audit's
fix-list, applies a fixed priority order (measurement first → index recovery → stop declines
→ capture striking-distance keywords → build authority → stay active on GBP → coverage gaps),
and writes `clients/<name>/workplan/week-<date>.md`: a capped, executable to-do list mapped to
the other skills (`local-seo-reviews`, `local-seo-gbp-posts`, `local-seo-citations`,
`revive-content`).

## Pure reasoning, no scripts
This skill has no code, it reads JSON/markdown the other skills produced and reasons over it.
The only dependency is that a `local-seo-report` snapshot exists for the client.

## Requirements
- A weekly snapshot from `local-seo-report` (`clients/<name>/reports/week-*.json`).
- The client's `client.md` (and ideally the original audit fix-list).

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-workplan
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill local-seo-workplan -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill local-seo-workplan -a codex` |
| claude.ai | Download [local-seo-workplan.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/local-seo-workplan.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `local-seo-workplan.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Local SEO Pack** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/local-seo-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit --skill local-seo-citations --skill local-seo-gbp-posts --skill local-seo-recon --skill local-seo-report --skill local-seo-reviews --skill local-seo-workplan
```

After installing:

Ask Claude to build this week's work order for a client.

## Data
- **Needs:** no data tool. It reads the report snapshot and the audit fix-list.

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

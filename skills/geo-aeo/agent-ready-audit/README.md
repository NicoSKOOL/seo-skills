# Agent-Ready Audit

Is your website ready for AI agents that read, compare, book and buy? This skill checks, with real tests, and gives you one prioritised fix list.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

## What it checks

1. The [isitagentready.com](https://isitagentready.com) scan (level 1 to 5, with evidence per check).
2. Google Lighthouse's agentic browsing audit (accessibility tree, WebMCP, layout shift, llms.txt).
3. AI crawler access: training bots vs the agents acting for a customer (ChatGPT-User, Claude-User, Perplexity-User), and whether a block comes from robots.txt or a firewall.
4. llms.txt: present, well formed, links that work.
5. Schema on each page type (home, service, location, blog).
6. WebMCP tools: are they there, and does each one point somewhere that works.
7. A task walk: an agent tries to book, refer or get a quote, and stops before submitting.

Every finding shows the command or URL behind it, marked **Ran** or **Inferred**.

## What you get

A report with a verdict, a scorecard, then **Fix now / Fix soon / Optional**, plus the exact code for each Fix-now item. It also tells you which checks should stay red on purpose (never publish a discovery file that points at something that doesn't exist).

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill agent-ready-audit
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill agent-ready-audit -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill agent-ready-audit -a codex` |
| claude.ai | Download [agent-ready-audit.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/agent-ready-audit.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `agent-ready-audit.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Needs

- Command line access for `curl` and `npx lighthouse` (Claude Code, or code execution in the app).
- Optional: a browser agent (Claude in Chrome) for the task walk. Without one, that check is marked Inferred.

## Use

> Is example.com ready for AI agents?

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

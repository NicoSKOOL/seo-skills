# LinkedIn Article Skill

Get cited by ChatGPT and Google AI Overviews while your own website is still too new to matter. This skill picks a search you can win, finds the page AI cites for it right now, and writes the LinkedIn article that beats it.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

## Why

A new domain has no authority and takes months to get any. LinkedIn already has it. Earlier in 2026, LinkedIn was the second most cited source in AI search (Semrush, Meltwater), and 75% of the LinkedIn content AI cites comes from personal profiles, not company pages (Meltwater, May 2026).

## What it does

1. **Picks the search:** long-tail and close to buying (alternatives, X vs Y, reviews, best for), and waits for your pick.
2. **Finds the page to beat:** what the AI Overview cites right now, how old and thin it is, and what it misses.
3. **Interviews you first:** five quick questions, so the article carries your real experience. It never invents stories in your name.
4. **Writes the article:** answer in the first lines, headed sections, a comparison, how to choose, FAQ. 800 to 1,500 words, every number sourced.
5. **Gives you the publishing kit:** SEO title and description, the feed post, and an outline if you want a rewritten version for your site.
6. **Tells you how to check:** a daily incognito search, no waiting on Search Console.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill linkedin-article
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill linkedin-article -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill linkedin-article -a codex` |
| claude.ai | Download [linkedin-article.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/linkedin-article.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `linkedin-article.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Use

> Write me a LinkedIn article that gets me cited. I'm [name], [title] at [business], we sell [service] to [audience].

Already know the search? Add: "The search is [keyword]."

## Data

- **Free:** Claude's web search. You paste the AI Overview sources from an incognito search when it asks.
- **Better (optional):** the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector (`https://mcp.dataforseo.com/mcp`) adds real search volumes and the live AI Overview sources. Pay as you go, a few cents per run.

## Good to know

- Built for B2B and service businesses. The citation data is B2B; a local shop should look elsewhere.
- Publish on your personal profile. The company page can reshare it.
- AI answers change. Check daily for a week, and if you're not cited after two weeks, compare your article with the cited page.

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

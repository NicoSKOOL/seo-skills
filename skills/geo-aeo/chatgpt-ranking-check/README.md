# chatgpt-ranking-check

Checks whether ChatGPT and other AI search tools and agents can find, read and cite a website. It scores key pages against the patterns seen in ChatGPT's leaked search debug data (freshness, the first 200 words, chunking, duplicate URLs, proof pages) and runs agent-readiness checks (AI crawler access, robots.txt, sitemap, llms.txt, schema, WebMCP). Output is one scorecard plus a prioritised fix list with the exact code for each fix.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** site owners, SEOs and agencies asking "why doesn't ChatGPT mention us?".

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill chatgpt-ranking-check
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill chatgpt-ranking-check -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill chatgpt-ranking-check -a codex` |
| claude.ai | Download [chatgpt-ranking-check.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/chatgpt-ranking-check.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `chatgpt-ranking-check.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

- Works in any Claude client with web fetch; the script is an optional extra.

## Requirements

- Web fetch / `curl`. No API keys.
- Optional helper: `python3 scripts/what_chatgpt_sees.py <url>` (standard library; `pip install html2text` for a closer plain-text view).
- Optional: `npx lighthouse` for the agentic browsing check.
- `CHECKLIST.md` is a one-page printable version of the checks.

## Example prompt

> Will ChatGPT pick and cite example.com? Run the ChatGPT ranking check.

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

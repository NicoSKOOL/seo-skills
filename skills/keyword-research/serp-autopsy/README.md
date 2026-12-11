# serp-autopsy

Reverse engineers a Google result page. Give it a keyword and your domain: it pulls the live top 10 plus links, anchors, page text, site-level signals, demand, Lighthouse and SERP history from DataForSEO, maps them to the ranking buckets described in the 2024 Google leak and the DOJ case (anchors, body, site quality, demand, page experience), and renders a designed HTML report. Every finding is framed as a difference between ranking pages, never as a proven cause.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** SEOs and site owners who want to know what the #1 result has that positions 2 to 10 (and their own page) do not.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill serp-autopsy
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill serp-autopsy -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill serp-autopsy -a codex` |
| claude.ai | Download [serp-autopsy.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/serp-autopsy.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `serp-autopsy.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Requirements

- **Needs:** [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) API credentials (pay as you go, about $0.60 per keyword). The scripts call the DataForSEO API directly (live SERP, backlinks, page parsing, Lighthouse, SERP history), which DataWise has no equivalent for. Set `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` in your environment (see `.env.example`).
- Python 3.10+ with `pip install -r requirements.txt` (`requests`, `yt-dlp`). `yt-dlp` is used for video results.
- Runs are written to `runs/<keyword-slug>/` inside the skill folder.

## Example prompt

> Run a SERP autopsy on "best crm for small business" for my site example.com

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

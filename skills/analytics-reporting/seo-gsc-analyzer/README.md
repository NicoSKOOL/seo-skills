# seo-gsc-analyzer

Turns a Google Search Console property connected through Windsor.ai into a one-command SEO deep dive. It produces three self-contained HTML reports: a 30-day performance overview, an insights digest, and a page-2 action plan that classifies every page stuck at positions 11 to 20 as blog or service and says what to do with each.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** site owners, SEOs and agencies who want a monthly Search Console review without building dashboards.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill seo-gsc-analyzer
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill seo-gsc-analyzer -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill seo-gsc-analyzer -a codex` |
| claude.ai | Download [seo-gsc-analyzer.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/seo-gsc-analyzer.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `seo-gsc-analyzer.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Requirements

- **Needs:** the [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) MCP connector with a **Google Search Console** (`searchconsole`) account authorized for your site. The skill discovers the property itself; nothing is hardcoded.
- Optional: an artifact tool in your Claude client (Cowork's `create_artifact`). Without one, the reports are written as local HTML files.
- No API keys or Python packages needed.

## Example prompt

> Analyze my GSC performance and find page 2 opportunities

## Files

- `SKILL.md`: the workflow.
- `references/analysis-methodology.md`: page classification, opportunity scoring, recommendation templates.
- `references/artifact-templates.md`: structure and styling for the three reports.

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

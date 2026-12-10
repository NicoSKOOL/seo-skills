# Local SEO Recon

A **public-data-only** first look at any local business. No client logins, no Google access, no
permission needed. Run it on a cold prospect or to prep a discovery call.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

It produces four things from one pass:

| File | For | What it is |
|---|---|---|
| `recon.html` | The client | A polished "Local Search Health Check", your door-opener / Loom companion |
| `recon_brief.md` | You | Top opportunities, the hook line, build-vs-optimize verdict |
| `questions.html` | The call | A styled discovery-session agenda |
| `discovery_questions.md` | The call | The same questions in plain markdown |

## Why it exists
The full `local-seo-audit` needs Search Console + GA4 access, which you only get *after* a client
signs. The recon is the step before that: it shows up to the first conversation already knowing the
prospect's reviews, rankings, speed, and competitor gap, then asks only the questions public data
can't answer.

## How it relates to the other skills
```
local-seo-recon   →  (prospect / pre-call, PUBLIC data)
   → local-seo-onboarding  →  (client signed, pre-fill knowledge base + Fathom call)
      → local-seo-audit    →  (access granted, the paid deliverable)
         → reviews / gbp-posts / report / workplan  →  (delivery + retention)
```

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-recon
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill local-seo-recon -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill local-seo-recon -a codex` |
| claude.ai | Download [local-seo-recon.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/local-seo-recon.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `local-seo-recon.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Local SEO Pack** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/local-seo-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit --skill local-seo-citations --skill local-seo-gbp-posts --skill local-seo-recon --skill local-seo-report --skill local-seo-reviews --skill local-seo-workplan
```

## What you need
Only **DataForSEO credentials**. See `SETUP.md`. (Lighthouse and first-fold screenshots are optional.)

## Quick start
```bash
pip install -r requirements.txt
# then follow the workflow in SKILL.md, writing JSON into prospects/<slug>/recon/
```

## The two rules that make it work
1. **Show the problem, not the fix.** The client report creates urgency; the fix plan is the paid audit.
2. **Never ask what you already found.** The discovery questions only cover the gaps the recon couldn't see.

## Data
- **Needs:** [DataForSEO](https://app.dataforseo.com/?aff=182182) API credentials (`DATAFORSEO_USERNAME`, `DATAFORSEO_PASSWORD`; pay as you go, cents per run). The bundled scripts call the DataForSEO API directly, so an MCP connector does not replace them.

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

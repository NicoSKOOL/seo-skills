# Shorts Machine: Post

Exports approved shorts from Tella, writes the captions, schedules one short a day to TikTok, Instagram and Facebook (YouTube optional), and creates comment-to-DM automations for every short with a keyword. On TikTok it replies with the link instead, since TikTok can't DM.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/video/shorts-post/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-post
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill shorts-post -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill shorts-post -a codex` |
| claude.ai | Download [shorts-post.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/shorts-post.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `shorts-post.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Shorts Machine** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/shorts-machine.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-edit --skill shorts-ideas --skill shorts-post --skill shorts-script --skill shorts-setup
```

## Requirements

- **Needs:** [Tella](https://refer.tella.com/nicolas-gorrono) and [Zernio](https://zernio.link/nicolas-gorrono) (CLI and API key). Run `shorts-setup` first.

## Use

> Approved, schedule them one a day.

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

# Shorts Machine: Script

Writes a batch of short-form video scripts (TikTok, Reels, Shorts): word-for-word lines with facts to check marked, ready to record in Tella. Shorts that point somewhere also get a comment keyword and a real link.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/video/shorts-script/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-script
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill shorts-script -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill shorts-script -a codex` |
| claude.ai | Download [shorts-script.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/shorts-script.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `shorts-script.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Shorts Machine** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/shorts-machine.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-edit --skill shorts-ideas --skill shorts-post --skill shorts-script --skill shorts-setup
```

## Requirements

- **Needs:** no data tool. Run `shorts-setup` first for your default link and brand.

## Use

> Write my shorts for this week from this blog post: https://example.com/blog/post/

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

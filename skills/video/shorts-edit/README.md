# Shorts Machine: Edit

Turns raw talking-head recordings in Tella into finished 9:16 shorts: cuts retakes and silences, builds a different animated visual idea per short (icons, real tool logos, mock screens, counters, sound), adds captions and a comment-keyword pill, and checks frame by frame. Everything stays editable in Tella. When an edit is not right, the fix goes into your own `style.md`.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/video/shorts-edit/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-edit
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill shorts-edit -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill shorts-edit -a codex` |
| claude.ai | Download [shorts-edit.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/shorts-edit.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `shorts-edit.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Shorts Machine** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/shorts-machine.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-edit --skill shorts-ideas --skill shorts-post --skill shorts-script --skill shorts-setup
```

## Requirements

- **Needs:** [Tella](https://refer.tella.com/nicolas-gorrono) with its MCP connector, ffmpeg, Python 3.9+ with Pillow. Run `shorts-setup` first. Editing is token-heavy: about 250,000 to 300,000 tokens per short in testing.

## Use

> Edit my shorts. Here is the Tella link: https://www.tella.tv/video/...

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

# blog-to-video

Turns one finished, sourced article into a recordable YouTube video kit: 3 title and hook options, a talking-point outline with on-screen cues, a slide spec where every slide carries its source, 3 to 5 short-form scripts, optional chapters and description, and two paste-ready thumbnail prompts. Built around one idea: the long-form video is the asset AI answer engines cite, so it must keep the article's sources intact.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** bloggers, SEO and content teams, and local businesses who want to repurpose written content into video without inventing claims.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill blog-to-video
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill blog-to-video -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill blog-to-video -a codex` |
| claude.ai | Download [blog-to-video.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/blog-to-video.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `blog-to-video.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

Optional: copy `config.example.md` to `config.md` in your working folder to set your CTA links, brand colour and brand constraints.

## Requirements
- No API keys or data tools required. Works from the article text alone.
- Optional companion skills (installed separately): `cite-me` (in NicoSKOOL/seo-skills) to produce a sourced article first; a frontend design skill to render the slide deck as HTML; an image-generation skill such as `nano-banana-pro` or `gpt-image-2` to render the thumbnail.

## Example prompt
```
Turn this article into a YouTube video package: <paste article or path>
```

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

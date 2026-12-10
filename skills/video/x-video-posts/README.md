# x-video-posts

Turns your published YouTube videos into long X (Twitter) posts with the full video attached and a reply holding your free link. It drafts a batch of posts from the video transcripts, you approve or edit them in a review file, and it schedules the approved ones on X through Zernio in fixed weekly slots.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** YouTube creators with an X Premium account who want to get more reach from their back catalogue without writing every post by hand.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill x-video-posts
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill x-video-posts -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill x-video-posts -a codex` |
| claude.ai | Download [x-video-posts.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/x-video-posts.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `x-video-posts.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

Then copy `config.example.md` to `config.md` in your working folder and fill it in.

## Requirements
- Zernio account with your X account connected, the Zernio MCP server, and `ZERNIO_API_KEY` in the environment (see `.env.example`).
- X Premium (long posts up to 25,000 characters).
- `yt-dlp`, `ffmpeg`/`ffprobe`, and `openai-whisper` (the `whisper` command) on your PATH.
- Only repost videos you own.

## Example prompt
```
Draft the next batch of X posts from my YouTube videos.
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

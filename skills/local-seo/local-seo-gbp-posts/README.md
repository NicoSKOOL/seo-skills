# Local SEO, Google Business Profile Posts (Claude Code skill)

A portable instructional skill that keeps a client's **Google Business Profile** active with
regular Google Business posts, from two sources:
- **(A) Blog → GBP**, repurpose the website's latest blog into a post (<1500 chars) with the
  article's hero image and a **"Learn more"** button. Cadence 2-3×/week, paced to publishing.
- **(B) Instagram → GBP**, reshare the client's recent Instagram photos into the profile
  (requires the client's IG connected in Zernio). Fills the gaps between blog posts with
  authentic job imagery.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

> Built for the video: *How I'd Start a 1-Person Local SEO Business With Claude AI in 30 Days.*
> The "posts" half of the GBP delivery system (pairs with `local-seo-reviews`).

## How it works
This is an **instructional document Claude follows**. Claude matches the client to the right
Google Business Profile (via `zernio accounts:list`), finds the next blog post not yet reused
(tracked in a local `posts_log.json`), scrapes it, rewrites it, prepares the hero image,
and publishes the post with a Learn more CTA.

## Requirements
One Google Business Profile connection: Windsor.ai (recommended), Zernio or Treg. See "Pick the connection" in SKILL.md. The Zernio setup:
- **Zernio CLI**, authenticated:
  ```bash
  npm install -g @zernio/cli
  zernio auth:set --key "sk_..."   # or zernio auth:login
  zernio auth:check
  ```
- **Zernio Node SDK** for the call-to-action button (the CLI alone can't set one):
  ```bash
  npm install @zernio/node
  ```
- The client's Google Business Profile connected in Zernio.
- A `client.md` for the client (a short markdown file you write once per client).

## Why the SDK
Google Business "Learn more / Book / Call" buttons are a platform-specific field
(`platformSpecificData.callToAction`). The CLI's `posts:create` doesn't expose it, so posts
that need a button are created via the Node SDK's `posts.createPost`. Plain text+image posts
can still use the CLI.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-gbp-posts
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill local-seo-gbp-posts -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill local-seo-gbp-posts -a codex` |
| claude.ai | Download [local-seo-gbp-posts.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/local-seo-gbp-posts.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `local-seo-gbp-posts.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Local SEO Pack** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/local-seo-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit --skill local-seo-citations --skill local-seo-gbp-posts --skill local-seo-recon --skill local-seo-report --skill local-seo-reviews --skill local-seo-workplan
```

After installing:

Ask Claude to run the GBP posting run for a client.

## Data
- **Needs:** one Google Business Profile connection: [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) (recommended), [Zernio](https://zernio.link/nicolas-gorrono) or [Treg](https://treg.to/?ref=nico-z9898). The Instagram mode needs Zernio.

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

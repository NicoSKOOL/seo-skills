# Local SEO, GBP Review Manager (Claude Code skill)

A portable instructional skill that monitors a client's **Google Business Profile** reviews
on a 24-48h cadence and drafts on-brand replies. It **auto-publishes** replies to positive
and neutral reviews and **queues negative-review replies for the business owner's approval**
before anything goes live.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

> Built for the video: *How I'd Start a 1-Person Local SEO Business With Claude AI in 30 Days.*
> The "reviews" half of the GBP delivery system (pairs with `local-seo-gbp-posts`).

## How it works
This is an **instructional document Claude follows**, there are no scripts to install.
Claude itself matches the client to the right Google Business Profile (by reading
`zernio accounts:list`), pulls un-replied reviews, classifies them, drafts replies,
publishes the allowed ones, and maintains a local state file for idempotency + reporting.

## Requirements
One Google Business Profile connection: Windsor.ai (recommended), Zernio or Treg. See "Pick the connection" in SKILL.md. The Zernio setup:
- **Zernio CLI**, installed and authenticated:
  ```bash
  npm install -g @zernio/cli
  zernio auth:set --key "sk_..."   # or: zernio auth:login
  zernio auth:check                # should return success
  ```
- The client's Google Business Profile connected inside Zernio.
- A `client.md` for the client (a short markdown file you write once per client) with `review_contact`,
  `sensitive_niche`, and optionally `review_approval`.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-reviews
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill local-seo-reviews -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill local-seo-reviews -a codex` |
| claude.ai | Download [local-seo-reviews.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/local-seo-reviews.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `local-seo-reviews.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Local SEO Pack** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/local-seo-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit --skill local-seo-citations --skill local-seo-gbp-posts --skill local-seo-recon --skill local-seo-report --skill local-seo-reviews --skill local-seo-workplan
```

After installing:

Ask Claude to run the review manager for a client.

## Safety
Negative replies never publish without explicit owner approval. Privacy guardrails are always
on and hard-enforced for sensitive niches (health, disability/NDIS, legal, finance): replies
never confirm someone was a client or reference personal details.

## Data
- **Needs:** one Google Business Profile connection: [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) (recommended), [Zernio](https://zernio.link/nicolas-gorrono) or [Treg](https://treg.to/?ref=nico-z9898). It reads reviews and publishes replies.
- **Optional:** the [DataWise SEO](https://datawiseseo.com) connector, to read the latest reviews and draft replies before the profile is connected in Zernio. Replies still only publish through the Business Profile connection.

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

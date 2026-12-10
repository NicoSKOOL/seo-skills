# Content Revival

Two skills that work as a pair. `revive-content` works out what to change on a slipping post or page, locks what already works, and stops for approval. `cite-me` does the writing: a TL;DR, question headings that open with a direct answer, sources inline on the claim, one table, a short FAQ and your own experience. `cite-me` also works alone for new posts and service pages, and it is the writer the SEO Autopilot calls.

## Install the pack

```sh
npx skills add NicoSKOOL/seo-skills --skill cite-me --skill revive-content
```

Install one skill on its own with `npx skills add NicoSKOOL/seo-skills --skill <name>`. Each skill's README has the per-host steps.

## Skills

| Skill | What it does | Data tools |
|---|---|---|
| [revive-content](../../skills/geo-aeo/revive-content) | Revives a slipping post or page: finds the weakness from search data and fixes only that. | Search Console (optional) |
| [cite-me](../../skills/geo-aeo/cite-me) | Writes posts and service pages that rank and get cited by AI search, with sources inline. | None |

## Data

Best with Search Console data for the page (a connector, an export, or numbers you paste). Without it, `revive-content` diagnoses from the search results and labels that as inferred.

## Use

> Revive https://example.com/blog/my-post/

## Where it came from

Imported from https://github.com/NicoSKOOL/content-revival at commit `b3ef6bf21ceea67c540ba7e62aaec6c9b97a9c79`. The old repo stays online as a snapshot; see [the migration map](../migration-map.md).

---

Part of [Skills for SEO](https://skillsforseo.com) by [AI Ranking](https://skool.com/ai-ranking-free). Free community: [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free). Premium: [skool.com/ai-ranking](https://skool.com/ai-ranking). Live SEO data for Claude: [DataWise SEO](https://datawiseseo.com). Built by [Nico Gorrono](https://airankingskool.com/about/).

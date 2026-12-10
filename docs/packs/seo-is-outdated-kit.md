# SEO is Outdated Kit

Seven small skills, one for each SEO belief that no longer holds in AI search, plus one for Google's shift toward longer, more complex questions. Each works on its own; together they go from finding the questions, to writing answers AI can cite, to checking whether AI recommends you, to reporting in revenue.

## Install the pack

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan --skill question-sorter --skill paragraph-capsule-check --skill schema-llms-check --skill ai-answer-test --skill entity-profile-check --skill revenue-scoreboard
```

Install one skill on its own with `npx skills add NicoSKOOL/seo-skills --skill <name>`. Each skill's README has the per-host steps.

## Skills

| Skill | What it does | Data tools |
|---|---|---|
| [question-sorter](../../skills/keyword-research/question-sorter) | Sorts the questions around a buying search into service page, blog post or skip, and checks what the site already answers. | DataWise SEO (optional) |
| [paragraph-capsule-check](../../skills/copywriting/paragraph-capsule-check) | Finds paragraphs that don't stand on their own and rewrites them so AI search can lift and cite them. | None |
| [schema-llms-check](../../skills/technical-seo/schema-llms-check) | Checks classic schema on key pages, explains what llms.txt does and doesn't do, and writes one if wanted. | None |
| [entity-profile-check](../../skills/geo-aeo/entity-profile-check) | Checks a brand is consistent across the site and social profiles, builds the sameAs list. | None |
| [ai-answer-test](../../skills/geo-aeo/ai-answer-test) | Runs real buyer questions through AI search: missing, cited or recommended, with a fix list. | DataWise SEO (optional) |
| [revenue-scoreboard](../../skills/analytics-reporting/revenue-scoreboard) | Monthly scoreboard of leads, customers and revenue by channel instead of traffic alone. | Sales or CRM export |
| [long-tail-content-plan](../../skills/keyword-research/long-tail-content-plan) | Turns the long questions a site shows up for in Search Console into a plan of headings, each on the right page. | Search Console export, Windsor.ai (optional) |

## Outdated belief to skill

| Outdated belief | Skill |
|---|---|
| I rank for the keyword I target | question-sorter |
| Write a great page and I'll get picked | paragraph-capsule-check |
| Add llms.txt and special AI schema | schema-llms-check |
| Getting mentioned by AI means I'm winning | ai-answer-test |
| My website is the only place that matters | entity-profile-check |
| Traffic is the scoreboard | revenue-scoreboard |
| (Longer, more complex questions) | long-tail-content-plan |

## Suggested order

1. `question-sorter` to find the questions.
2. `paragraph-capsule-check` to write answers that stand on their own.
3. `schema-llms-check` and `entity-profile-check` to tidy what AI reads about you.
4. `ai-answer-test` weekly to see if AI recommends you.
5. `revenue-scoreboard` monthly to see if it makes money.
6. `long-tail-content-plan` whenever you have fresh Search Console data.

## Where it came from

Built for the "SEO is outdated" video as a free kit (never a public repo). `long-tail-content-plan` was also published at https://github.com/NicoSKOOL/long-tail-content-plan; the copy here is the newer staged one.

---

Part of [Skills for SEO](https://skillsforseo.com) by [AI Ranking](https://skool.com/ai-ranking-free). Free community: [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free). Premium: [skool.com/ai-ranking](https://skool.com/ai-ranking). Live SEO data for Claude: [DataWise SEO](https://datawiseseo.com). Built by [Nico Gorrono](https://airankingskool.com/about/).

# Page Schema

Looks at one page of your website, tells you which schema it needs, and writes the JSON-LD, ready to paste. One rule: schema describes this page, not your whole business. The homepage gets the business "ID card", service pages get a Service, location pages a Service for that area, the About page a Person for each real person, blog posts a BlogPosting, and every page points back to the business instead of repeating it. Templates for each page type are in `page-types.md`.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/technical-seo/page-schema/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill page-schema
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill page-schema -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill page-schema -a codex` |
| claude.ai | Download [page-schema.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/page-schema.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `page-schema.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Page Schema** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/datawise-schema-skill.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill page-schema --skill page-schema-check
```

## Requirements

- **Needs:** no data tool. A page URL, or the page's HTML pasted in.

## Use

> What schema does https://yoursite.com/your-service-page/ need?

## ChatGPT or any other AI

Copy [`assets/chatgpt-prompt.md`](assets/chatgpt-prompt.md) and paste it as the first message of a chat, or into a Custom GPT's instructions. Then send a page URL or HTML.

## Check the result

- [Schema Markup Validator](https://validator.schema.org): every type listed and 0 errors. This is the main check.
- [Google Rich Results Test](https://search.google.com/test/rich-results): only shows schema Google uses for search features. Service and Person schema will not show there, and that is normal.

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

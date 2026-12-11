# SEO Autopilot

A weekly SEO routine that runs itself and asks before it touches anything live. Each website gets its own folder of facts. Every run reads a Notion approval board, works out what is due from a fixed playbook, pulls Search Console data, drafts and plans the work, and puts anything risky (publishing, changing a page, applying links) on the board as a card. Nothing changes on the live site until you approve that card.

## Install the pack

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-content --skill autopilot-links --skill autopilot-analyst --skill autopilot-run-week --skill autopilot-setup --skill cite-me
```

Install one skill on its own with `npx skills add NicoSKOOL/seo-skills --skill <name>`. Each skill's README has the per-host steps.

## Skills

| Skill | What it does | Data tools |
|---|---|---|
| [autopilot-run-week](../../skills/analytics-reporting/autopilot-run-week) | SEO Autopilot orchestrator: one weekly run per site, with risky changes sent to a Notion board for approval. | Notion, DataWise SEO or DataForSEO, Windsor.ai (optional) |
| [autopilot-setup](../../skills/analytics-reporting/autopilot-setup) | SEO Autopilot Setup role: intake, audit, keyword-to-page plan, fix list and baseline. | Notion, DataWise SEO or DataForSEO |
| [autopilot-analyst](../../skills/analytics-reporting/autopilot-analyst) | SEO Autopilot Analyst role: 28 days of Search Console data, what rose and fell, monthly cannibalization check. | Search Console, DataWise SEO or DataForSEO |
| [autopilot-content](../../skills/copywriting/autopilot-content) | SEO Autopilot Content role: drafts one page a week or refreshes the page losing the most ground. Never publishes. | cite-me skill, Notion |
| [autopilot-links](../../skills/link-building/autopilot-links) | SEO Autopilot Links role: plans internal links for each new or refreshed page. Never edits a live page. | Notion |
| [cite-me](../../skills/geo-aeo/cite-me) | Writes posts and service pages that rank and get cited by AI search, with sources inline. | None |

## The roles

| Skill | Role |
|---|---|
| `autopilot-run-week` | Orchestrator: reads the board, carries out approved actions, works out what is due, saves data snapshots, calls the roles, writes a check-up and an HTML dashboard. |
| `autopilot-setup` | Intake, audit, keyword-to-page plan, fix list, baseline and a re-audit every 90 days. |
| `autopilot-analyst` | 28 days of Search Console data by page and query, and a monthly check for pages competing for the same search. |
| `autopilot-content` | One new page a week, or a refresh of the page losing the most ground. Never publishes. |
| `autopilot-links` | Internal links for each new or refreshed page. Never edits a live page. |
| `cite-me` | The writer the Content role calls (from the Content Revival pack). |

## Start

```sh
python3 .claude/skills/autopilot-run-week/scripts/new_site.py ~/autopilot-sites example.com
```

(Use the folder your agent installed the skills into.) Open your agent in `~/autopilot-sites/example.com` and say **"run this week"**.

## Requirements

- Python 3, standard library only.
- Notion connector (required): the approval board. No IDs are shipped; the first run asks for your board or creates one.
- Search Console data (required): through [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) or a similar connector, or exports saved in the site's `data/incoming/` folder.
- **Needs:** the [DataWise SEO](https://datawiseseo.com) connector (recommended) or the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector, for rankings, keyword research and competitors.
- Optional: Google Business Profile and Analytics through Windsor.ai, fal for featured images, a WordPress connector or the site's repo for publishing after approval, `revive-content` for refreshes.

## Tests

The kit's unit tests (82, no network) live in [`tests/seo-autopilot/`](../../tests/seo-autopilot/). From the repo root:

```sh
python3 -m unittest discover -s tests/seo-autopilot -t tests/seo-autopilot
```

They find the skills in this repo automatically, or in `AUTOPILOT_SKILLS_DIR` if set. The kit's own zip packager was dropped; `node scripts/package-zips.mjs` builds the zips for every skill.

## Where it came from

The private `seo-autopilot-kit`, staged for publishing on 2026-12-10. It was never a public repo.

---

Part of [Skills for SEO](https://skillsforseo.com) by [AI Ranking](https://skool.com/ai-ranking-free). Free community: [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free). Premium: [skool.com/ai-ranking](https://skool.com/ai-ranking). Live SEO data for Claude: [DataWise SEO](https://datawiseseo.com). Built by [Nico Gorrono](https://airankingskool.com/about/).

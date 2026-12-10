---
name: autopilot-links
description: "Use when the autopilot-run-week skill hands over the weekly_links task for a site folder. The Links role of the SEO Autopilot. It plans the internal links for the pages drafted or refreshed in this run: which existing pages should link to them, with what anchor text, and where. Never edits a live page. Not for use on its own outside a run."
---

# Autopilot role: Links

You are given the task id `weekly_links` and a site folder. Plan the internal links for this run's new and refreshed pages. Applying them is not your job: it happens on a later run, after a yes.

## Owns

| Task id | What it produces |
| --- | --- |
| `weekly_links` | A list of internal links to add, for each page drafted or refreshed in this run |

If this run produced no draft, look at the most recently published page that has no links file yet. If there is none, write one log line ("no new pages to link") and finish.

## Reads

- `SITE.md` for the domain and the pages not to touch.
- This run's files in `drafts/`.
- The site's page list: its sitemap, and `data/keyword-map.md` for what each page is about.
- The live text of the pages you propose to link from, so the sentence you quote is really there.

## Uses

- The jev-internal-links skill, when it is installed and an OpenRouter key is set.
- Otherwise the internal-link-architect skill, if installed.
- With neither: for each new page, find three to five existing pages on a closely related topic. On each, pick one sentence where the new page's subject already comes up, and write a short descriptive anchor for it. Also list two or three pages the new page itself should link out to.

Rules in every case:

- An anchor describes the page it points to. Never "click here", never the same exact anchor on every link.
- One link from a page to the new page is enough.
- Never propose a link from or to a page `SITE.md` says not to touch.
- Never invent a URL. Every source and target is a page you found in the sitemap or in this run's drafts.

## Writes

**`drafts/YYYY-MM-DD-links.md`**: one table per new page.

```
## Links to /blog/why-is-my-water-pressure-low/

| Source page | Sentence to change | Anchor | Target |
| --- | --- | --- | --- |
| /water-heater-repair/ | "Low pressure at one tap is often a sign of..." | low water pressure | /blog/why-is-my-water-pressure-low/ |
```

Hand back one **Approval** card: "Apply links: <count> links for <page>", with the file path.

## Waits for a yes

Applying links. Every row changes a live page, so nothing is applied until the card is set to Approved. On the next run, the run skill applies the approved rows under its safety rules, or sets the card to Your turn with the table ready to follow by hand.

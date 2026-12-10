---
name: local-seo-workplan
description: "Turn a client's weekly local-SEO report into a prioritized work order: the short list of what to actually do this week and which skill does it. Reads the local-seo-report snapshot (GSC/GA4/GBP deltas) plus the audit's fix-list, applies a fixed priority order, and writes an executable weekly plan. This is the decision layer of the 1-person local SEO business."
version: 1.0.0
requires:
  - A weekly snapshot from the local-seo-report skill (clients/<name>/reports/week-*.json)
  - The client's original audit fix-list (from local-seo-audit), if available
  - A client.md for the client
---

# Local SEO, Weekly Work Order

The report tells you what changed. This skill decides **what to do about it**. It reads the
latest weekly snapshot, applies a fixed priority order, and produces a short, executable work
order for the week, each item tagged with the skill that carries it out. The goal is a
1-person operator's realistic week, not an exhaustive list.

**Output:** `clients/<name>/workplan/week-<date>.md`, the week's to-do list (the canonical,
editable plan). Optionally also render the viewable version (below).

> You are Claude following this document. Read the data, apply the priority rules, write the
> work order. Do not invent work the data doesn't support.

## Inputs
1. The latest `clients/<name>/reports/week-<date>.json` (from **local-seo-report**) and the
   previous one for the deltas.
2. The audit's prioritized fix-list, if present (`clients/<name>/audits/…`).
3. State from the other skills: `gbp/reviews.json`, `gbp/posts_log.json`.

---

## Priority order (apply top-down)
Work the highest tier that has open items. Don't spread thin, a focused week beats a long list.

1. **Measurement is broken → fix it first.** If GA4 `conversionTracking` is false, setting up
   conversion tracking is the #1 item. You can't optimize what you can't measure.
2. **Index recovery (quick, high ROI).** Any `gsc.notIndexedShouldBe` money page → diagnose and
   fix indexing (request indexing, fix noindex/canonical/internal links). Small effort, direct
   traffic impact.
3. **Stop the bleeding.** `gsc.topDecliners`, pages that lost the most position/clicks this
   week, especially ones that fell from page 1 to page 2 → refresh the page
   (**revive-content** skill).
4. **Capture striking distance.** `gsc.strikingDistance` (positions 8-20) → optimize the
   ranking page (title/meta/content/internal links) to push it onto page 1.
5. **Build Authority (batch as one push).** For authority-constrained clients, treat these
   together: unanswered reviews (`gbp.unansweredReviews` → **local-seo-reviews**), citation
   gaps (→ **local-seo-citations**), and link opportunities.
6. **Stay active on GBP.** If `gbp.postsPublished` is below the 2-3/week target → run
   **local-seo-gbp-posts** (next unused blog). If the blog well is dry, flag a content need.
7. **Coverage gaps.** Missing service/area pages from the audit's coverage analysis → create
   the page (separate website upsell if it's net-new build work).

## Sizing the week
- Cap the work order at roughly **5-7 actions**, what one person can realistically ship.
- Each item gets: **what**, the **signal** that triggered it (cite the metric), the **skill /
  action** that does it, and a rough **effort** (S/M/L).
- Anything that doesn't fit drops to a "Next up" list at the bottom, so nothing is lost.
- Always include the recurring baseline even on a quiet week: respond to any new reviews, and
  keep GBP posting at cadence.

---

## Output format (`week-<date>.md`)
```markdown
# Work Order, <Client>, week ending <date>

## Do this week
1. **<action>**, _Why:_ <signal + metric, e.g. "‘emergency plumber austin’ sits at pos 11 (GSC)">
   _Skill:_ local-seo-gbp-posts · _Effort:_ S
2. …

## Recurring (every week)
- Respond to new reviews (local-seo-reviews), <n> unanswered
- Keep GBP posts at 2-3/week (local-seo-gbp-posts)

## Next up (deferred)
- <items that didn't make the cut, with their signal>

## Notes
- Data lag: GSC ~2-3d, GA4 ~1d. <any caveats, e.g. thin GBP history week 1>
```

---

## Render the viewable work order (optional)
For a shareable internal view, fill the bundled template
**`templates/workorder.html.template`** with the same items and save to
`clients/<name>/workplan/week-<date>.html`. It's the dark "command-center" counterpart to the
client report, never sent to the client. Replace the `{{TOKENS}}` and duplicate the
`BEGIN/END` blocks (one `task` per action, plus recurring / next-up items). Set each task's
`TASK_PRIO_CLASS` to `p1` (do-first/red), `p2` (gold) or `p3` (moss) by tier, add a
"Priority 1" chip via `TASK_EXTRA_CHIP` on the top item only, and put the triggering metric in
`TASK_METRIC` (e.g. `GA4 · conv=0 / 1008 sess`).

## Closing the loop
The work order is meant to be executed immediately: each "Do this week" item names the skill
that runs it. After writing the plan, offer to start on the top item. Next week's report will
show whether the actions moved the numbers, that delta is the proof-of-work for the retainer.

## Config fields read from client.md
| Field | Purpose |
|-------|---------|
| `name` | Label the work order; locate the client folder |
| `sensitive_niche`, `review_contact` | Passed through to the reviews skill when it's dispatched |

## Pairs with
- **local-seo-report**, produces the snapshot this skill reads.
- **local-seo-reviews / local-seo-gbp-posts / local-seo-citations / revive-content**, the
  skills this work order dispatches.

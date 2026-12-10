# Autopilot mode

Read this when the SEO Autopilot Content role calls this skill inside a run. In a run nobody is watching the chat, so the two stops in SKILL.md cannot be answered there. They move to the board. Everything else in SKILL.md stays: the research is real, sources are opened and confirmed, and the verification scan must pass.

## How the two stops work in a run

The outline and the experience questions are asked **one run ahead**, on one **Question** card.

**For the piece being drafted in this run:**

0. **Do not draft a service page that is missing its basics.** Check `SITE.md` for the four things a service page needs (how to get in touch, what the service includes, where it is offered, a price or how pricing works). If two or more are missing, write no draft. Hand back one Question for each missing fact, and tell the Content role to leave the row `planned` and take the next row.
1. Do Phase 1 research in full. Save the Phase 1 report as `drafts/YYYY-MM-DD-<slug>-research.md`, with inferred questions labelled "(inferred, not sourced)". It never goes into the draft.
2. If the Content role passed you an answered outline card for this piece, use the outline and the experience on it.
3. If there is no answered card (the first run, or the member did not reply), build the outline yourself and go on. Do not stop the run.
4. Take experience in this order: the card's answers, then `experience.md`. Where a section needs experience and neither has it, write `[YOUR EXPERIENCE HERE]` in the draft. Where a business fact is missing, write `[FACT NEEDED: what is missing]`. Never invent either.
5. Draft, run the verification scan, write the publish package.

**For the next piece (the next `planned` row in `data/keyword-map.md`):**

The next piece is the first row still `planned` after the one you just drafted, in table order. If none is left, say so and prepare no card. Base the outline on a quick look at what ranks for that keyword (a search and the headings of the top results). The full Phase 1 research happens in the run that drafts it.

Prepare the card text and hand it to the Content role to raise. Keep it short enough to answer on a phone:

```
Question: outline and your experience for "<title>"

Proposed outline:
1. <H2 question>
2. <H2 question>
...

Reply with changes to the outline, or "fine".

Your experience, one line each is enough:
- Section 2: do you have a number or a result from a real job on this?
- Section 4: what mistake do you see people make here?
```

Ask only about sections `experience.md` does not already cover. If it covers all of them, ask only for the outline check.

## Where the files go

- The draft: `drafts/YYYY-MM-DD-<slug>.md` in the site folder, starting with the front matter block the Content role defines.
- In this mode the front matter is the publish package. `title` is the SEO title tag (the H1 is the first line of the body). `url` is the path from the keyword map. `image_prompt` is the feature image prompt. Do not add a publish package section after the draft.
- `open_markers` is the number of `[YOUR EXPERIENCE HERE]` and `[FACT NEEDED: ...]` markers left, added together. Count them with a search. Do not guess.
- The HTML version with its JSON-LD: `drafts/YYYY-MM-DD-<slug>.html`.
- The feature image prompt follows `image-style.md` when the folder has one with content. If it holds only empty headings, use the formula in SKILL.md.

## What you hand back to the Content role

- The draft path.
- The count of open markers, which sections they are in, and one short question for each `[FACT NEEDED: ...]`.
- The card text for the next piece.

## What never changes in this mode

- Nothing is published. The draft waits for a card set to Approved.
- No Sources or References section, no em dashes, no invented experience.
- If research finds nothing solid for the topic, say so and hand back a question in place of a weak draft.

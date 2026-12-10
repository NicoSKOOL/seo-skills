# Service pages

Read this when the page type is `service`: a service, product or location page whose reader wants to hire or buy. The method in SKILL.md still applies in full (real research, question headings, answer capsules, inline sources, the verification scan). This page lists only what changes.

## What changes

| Part | Blog | Service page |
| --- | --- | --- |
| Opening | TL;DR block | No TL;DR label. A two-sentence statement of what the service is, who it is for and where, then the call to action |
| Call to action | Soft, after the value | Above the fold and again at the end. One action only (call, book, quote), taken from the site's own wording |
| Headings | Questions a reader types | Questions a buyer asks before hiring: what is included, what it costs, how long it takes, which areas are covered, what happens next |
| Experience | One anecdote per section that needs it | Proof a buyer checks: a real job, a number, a review. From `experience.md` or the user, never invented |
| Table | One, where a grid beats prose | One: what is included, or price ranges, or service against service. With no facts for any of those, another grid a buyer needs |
| FAQ | 4 to 5 questions | 4 to 6 questions a buyer really asks. Price and timing are always among them |
| Schema | FAQPage | Service (with the business as provider) plus FAQPage. LocalBusiness is only for the business's own location or contact page. A service-in-an-area page is still Service |
| Sources | Primary studies, official documents | The same bar, but fewer are needed. Cite regulations, standards, licensing bodies and official price or safety data. The page's own facts come from the business |

## Rules for service copy

- **Specific to this service in this place.** Cut any sentence that would read the same on a competitor's page in another city. Name the area, the real constraints there, and what this business does about them.
- **One service, one page.** Do not fold a second service in. Link to its own page.
- **Location pages are not copies.** If the same service has pages for several areas, each needs facts that are true only there: a job done in that area, a local rule, travel time, a nearby landmark the team works around. If you have nothing specific for an area, ask. Do not swap the place name into the same text.
- **Facts come from the site files.** Prices, areas, guarantees, opening hours, licences and contact details come from `SITE.md` or the user. If one is missing, ask. When nobody can be asked (an autopilot run), write `[FACT NEEDED: what is missing]`. Never guess a price.
- **Check the facts before you outline.** A service page needs four things: how to get in touch (the call to action), what the service includes, where it is offered, and a price or a clear line on how pricing works. If two or more are missing, the page cannot be written well yet. Ask for them first. In an autopilot run, follow the "Do not draft" rule in `autopilot.md`.
- **Keyword placement.** The primary keyword goes in the H1, the title tag, the first 100 words and one H2. A close, natural form is fine where the exact phrase reads badly ("blocked drain plumber in Northside"). Do not repeat it mechanically after that.

## The page, top to bottom

1. H1 with the service and, for a local business, the area.
2. Two-sentence statement, then the call to action.
3. Body: buyer questions as H2s. Most open with an answer capsule, as in SKILL.md.
4. Proof block: the real job, result or review.
5. One table.
6. FAQ.
7. Closing call to action.

## Publish package

Title tag (60 characters or fewer: service, area, one benefit), meta description (155 characters or fewer, ends with the action), and JSON-LD for Service or LocalBusiness plus FAQPage. Only put facts in the schema that are stated on the page. An FAQ answer that is still a marker stays out of the FAQPage schema.

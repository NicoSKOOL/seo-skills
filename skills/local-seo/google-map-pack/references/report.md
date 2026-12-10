# The report (every sub skill ends with one)

Every sub skill ends with an **HTML artifact report**, not a wall of text in chat. The chat gets 3 to 5 lines and the report holds the detail.

## How to make it (fast)

1. Read `references/report-template.html`.
2. Make **one HTML artifact**: copy the template exactly and change **only** the JSON inside `<script id="report-data">`. Do not restyle it, rewrite the script, or add sections outside the JSON. This keeps every report the same and keeps it quick to write.
3. Title the artifact `<Sub skill>: <Business name>`, for example "Rivals Lite: Acme Plumbing".
4. In Cowork, also save it as `reports/<YYYY-MM-DD>-<sub-skill>.html` in the working folder.
5. In chat, write at most 5 lines: the headline, the 2 or 3 biggest findings with real numbers, and the next step. Don't repeat the report.

The JSON must stay valid: double quotes, no trailing commas, and inside strings write `<\/` instead of `</`. Every number comes from a tool call in this chat (see `rules.md`). If a value came back empty, use `null` and the report shows "No data".

Scheduled runs (no-chat mode) skip the artifact: log to business.md and end with the 3-line summary.

## The JSON

```json
{
  "skill": "Rivals Lite",
  "business": "Acme Plumbing",
  "date": "2026-12-08",
  "context": "plumber dallas",
  "preview": true,
  "headline": "Three businesses hold the top 3. All three have reviews and hours, and you don't.",
  "summary": "One or two plain sentences.",
  "stats": [ { "value": "0 of 6", "label": "suburbs where you're in the top 3", "tone": "bad" } ],
  "notes": [ "Maps results depend on where the search comes from." ],
  "sections": [ ... ],
  "next": "Next: Profile Optimiser fixes the hours gap in 5 minutes.",
  "footnote": "optional, replaces the default footnote"
}
```

- `preview`: true in preview mode (shows a "nothing was changed" badge).
- `stats`: 3 or 4 tiles. `tone` is `bad`, `good` or empty.
- `notes`: caveats only (a location the data source rejected, a phrase with no map pack). Leave it empty when there are none.

### Section types

Each section has `type`, `title`, and optionally `sub` (small grey text) and `intro` (one line above the content).

| type | Use for | Fields |
|---|---|---|
| `ladder` | The top 3 plus you | `items`: `{pos, name, detail, rating, reviews, you}` (`you: true` gives the red row; `pos` null for you shows "You") |
| `table` | Comparisons, audits, directory lists | `columns`: [..], `rows`: [[..]], `highlight`: the column index for "You" (red tint). Cells: `true`/`false` (Yes/No), a string, a number, `null` (No data), `{"text","url"}` (a link) or `{"text","tone":"bad"|"good"}` |
| `actions` | To-do lists with a checkbox | `items`: `{title, detail, tag, tone, fix}`. `tone`: `now` (green), `later` (amber), `lead`, `skip`, `ask`, `bad`. `fix`: which sub skill fixes it, for example "Sub skill 2" |
| `list` | Short lists | `items`: strings, or `{text, url, tag, tone}` |
| `drafts` | Anything the owner copies: replies, posts, descriptions, schema, emails, NAP block | `items`: `{title, meta, quote, text, code}`. `quote` = the review being answered. `code: true` gives monospace (schema). Each gets a Copy button |

## What each sub skill puts in its report

| # | Headline is about | Stats | Sections, in order |
|---|---|---|---|
| 0 Onboarding | The biggest gap found while reading | pages read, facts found, questions asked, guesses to confirm | `table` "What I found" (Fact, Website, Google profile, Match?) · `actions` "Gaps to fix" · `list` "Guesses to confirm" (tone `ask`) |
| 1 Rivals Lite | Who holds the top 3 and the shared gaps | your position, suburbs in the top 3, shared gaps, where you lead | `ladder` "Where you stand" · `actions` "Do these first" (the gaps all three share, `fix` = sub skill) · `table` "Side by side" (signal rows, rivals + You, `highlight` on You) · `table` "Suburbs" (Suburb, In the top 3?, Top 3 there) · `list` "You already lead on" · `list` "Don't copy / can't change" |
| 2 Profile Optimiser | Fields filled and the biggest missing one | fields filled, unanswered reviews, photos, days since last post | `actions` "Ask you first" (tone `ask`, re-verification risk) · `drafts` "Ready to apply on your OK" (description, services, hours) · `table` "Profile vs website" · `list` "For the other sub skills" |
| 3 Posts | The post and where it came from | posts in 90 days, characters, source | `drafts` "Post draft" (meta: button + link) · `list` "Sources used" |
| 4 Photos | Photos picked and why | profile photos, newest photo, picked, skipped | `table` "Picked" (Instagram post link, Category, Why) · `list` "Skipped" (with reasons) |
| 5 Review Replies | Unanswered reviews and drafts | unanswered, 4 to 5 stars, 1 to 3 stars (sent to alerts), oldest unanswered | `drafts` "Reply drafts" (`quote` = review, meta = stars + name + date) · `list` "Sent to Bad Review Alerts" · if few reviews: `drafts` "Ask for reviews" (SMS + email) |
| 6 Bad Review Alerts | Bad reviews waiting | count, oldest, average stars | `drafts` "Suggested replies (not posted)" · `list` "What to do" |
| 7 Website Audit | The most critical finding | pages checked, critical, important, speed score | `actions` "Critical" / "Important" / "Nice to have" (each finding: page in `detail`) · `table` "Profile vs website" · `drafts` "Fixes ready to paste" (NAP block, JSON-LD with `code: true`) |
| 8 Citation Finder | Listed vs missing vs wrong | listed, wrong details, missing, rivals on directories you're not | `drafts` "Paste this everywhere" (NAP) · `actions` "Fix first (wrong details)" · `table` "Missing" (Directory as a link, Price, Rivals on it, Why) |
| 9 Backlink Finder | Sites kept and outreach ready | your linking sites, rivals' lowest, checked, kept | `table` "Prospects" (Site as a link, Page, Why they'd link, Contact) · `drafts` "Outreach emails" (in preview, or say "in Gmail drafts" in meta) · `list` "Dropped" (counts by reason) |

Keep it tight: 3 to 6 sections, and only rows that matter to the owner.

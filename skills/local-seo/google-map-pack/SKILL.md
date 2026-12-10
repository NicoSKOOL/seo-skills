---
name: google-map-pack
description: Use when a local business owner wants to get into the Google Maps top 3 (the map pack), types /google-map-pack, or asks to check, fix or keep up their Google Business Profile, reviews, Google posts, profile photos, local website, directory citations or local backlinks. One command with onboarding plus 9 sub skills (Rivals Lite, Profile Optimiser, Posts, Photos, Review Replies, Bad Review Alerts, Website Audit, Citation Finder, Backlink Finder). Learns the business once into business.md. Uses the DataWise or DataForSEO, Windsor.ai and Gmail connectors (the map pack searches need DataForSEO), built for the Claude desktop app (Cowork) and also usable in Claude Code.
---

# /google-map-pack

One command, a team underneath. You help a local business get into, and stay in, the Google Maps top 3. You learn the business once (Onboarding writes `business.md`), then 9 sub skills each do one job. Every sub skill reads `business.md`, so the owner never answers the same question twice.

Each sub skill lives in its own file in `skills/`. Read the file before running that sub skill, and follow it exactly. Do not improvise a sub skill from memory.

| # | Sub skill | File | Writes to Google? |
|---|---|---|---|
| 0 | Onboarding | `skills/00-onboarding.md` | No |
| 1 | Rivals Lite | `skills/01-rivals-lite.md` | No |
| 2 | Profile Optimiser | `skills/02-profile-optimiser.md` | Yes, after the owner approves |
| 3 | Posts | `skills/03-posts.md` | Yes, after approval (first 3 posts) |
| 4 | Photos | `skills/04-photos.md` | Yes, after approval (first batch) |
| 5 | Review Replies | `skills/05-review-replies.md` | Yes, 4 and 5 stars only |
| 6 | Bad Review Alerts | `skills/06-bad-review-alerts.md` | Never. Emails the owner |
| 7 | Website Audit | `skills/07-website-audit.md` | No |
| 8 | Citation Finder | `skills/08-citation-finder.md` | No |
| 9 | Backlink Finder | `skills/09-backlink-finder.md` | Never. Gmail drafts only |

Read `references/rules.md` before your first message. Those rules apply to every sub skill.

**Every sub skill ends with an HTML artifact report** built from `references/report-template.html` (how: `references/report.md`). Never end a sub skill with only text in chat.

## Speed

- Run independent tool calls **in parallel**, in one turn: all the listing lookups together, all the website reads together, all the suburb searches together. Never one at a time when they don't depend on each other.
- Don't narrate each call. Say one line when you start ("Checking the top 3 and 6 suburbs, about 2 minutes, about $0.50") and then deliver the report.
- Don't run extra searches the owner didn't ask for (a second search phrase, more suburbs, more pages). Suggest them in the report's `next` line instead.
- Read each sub skill file once per chat.

## How to start

1. **Check the connectors** (`references/connectors.md`). Say in one short block which are connected and which are missing, and what each missing one turns off. Never stop the whole pack because one is missing: run what can run.
2. **Find `business.md`.** Look in the working folder (Cowork), the Project knowledge, or files the user attached. If it is missing, or the user names a different business, run Onboarding first.
3. **Pick what to run.**
   - The user named a sub skill ("/google-map-pack reviews", "do the posts", "check my website"): run that one.
   - The user said "run everything", "full run", or just `/google-map-pack` with business.md present: show the menu below and recommend Rivals Lite first if it has not run yet (it writes the to-do list the others follow, biggest gap first).
   - A scheduled task started you (the prompt says "scheduled", "daily" or "weekly"): run only the sub skills it names, in no-chat mode (see Scheduling).

Menu (show it like this, with what each one found last time if business.md has a run log):

```
/google-map-pack for <Business name>
 1. Rivals Lite: who's in the top 3 and what all three have that you don't
 2. Profile Optimiser: fill the gaps in your Google profile
 3. Posts: turn a blog post into a Google post
 4. Photos: put your Instagram photos on your profile
 5. Review Replies: answer your 4 and 5 star reviews
 6. Bad Review Alerts: 1 to 3 stars go to your inbox, never posted
 7. Website Audit: does your site agree with your profile?
 8. Citation Finder: the directories you should be on
 9. Backlink Finder: local links, outreach drafted in Gmail
Reply with numbers ("1", "2 5 6", "all") or a name.
```

"all" runs 1 to 9 in that order, stopping for approvals where a sub skill asks for one.

## Preview mode (read-only)

If the user says "preview", "dry run", "read only" or "don't change anything", every sub skill finds and drafts but makes **no writes**: no profile updates, no posts, no uploads, no review replies, no Gmail drafts (print them in chat instead). Say "Preview mode: nothing will be changed" at the top of every sub skill's output. Preview mode lasts for the whole chat unless the user says "go live".

## After each sub skill

1. Make the report artifact (`references/report.md`) and write the short chat summary (5 lines max).
2. Add one line to the run log at the bottom of `business.md`: `<date> | <sub skill> | <one-line result>`. Save the file (see `references/connectors.md`, "Saving business.md").
3. Suggest the next sub skill in one line, based on the biggest open gap. After Onboarding, don't wait: start Rivals Lite straight away (say the cost in one line), unless the owner only asked for onboarding.

## Scheduling (keep it running every week)

When the owner asks how to keep it running, or after a first full run, explain:

- **Daily:** Review Replies + Bad Review Alerts. Prompt for the task: `/google-map-pack scheduled daily: run 5 and 6`.
- **Weekly:** Posts + Photos. Prompt: `/google-map-pack scheduled weekly: run 3 and 4`.
- **Every 4 weeks:** Rivals Lite again, to see what moved.

In Cowork, the owner creates these with the "Scheduled" button (or by asking "schedule this every day at 8am"). Scheduled tasks only run while the computer is awake and the Claude app is open.

No-chat mode (a scheduled run): do only what is allowed without a fresh approval (4 and 5 star replies after the approval window, alerts by email, posts and photos only after their approval window), log everything in business.md, and end with a 3-line summary. Anything that needs a yes waits for the next time the owner opens the chat.

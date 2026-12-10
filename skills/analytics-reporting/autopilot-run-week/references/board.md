# The board

The board is one Notion database for all of a user's sites. Use the Notion connector of the app you are running in.

## The database

Name: **SEO Autopilot Board**

| Property | Kind | Values |
| --- | --- | --- |
| Name | title | short, starts with a verb: "Publish: How much does a plumber cost" |
| Type | select | Approval, Question, Done, Note |
| Status | select | Waiting for you, Approved, Your turn, Changes wanted, Skipped, Done, Failed |
| Site | select | the domain, one value per site |
| Role | select | Setup, Analyst, Content, Links, Outreach, Local, Reports |
| Due | date | when the user should look at it |
| Draft | text | path of the file in the site folder, or a link |
| Result | text | written by the kit after it acts |
| Answer | text | typed by the user on a Question card |

Use these names and values exactly. Scripts and other runs depend on them.

Views:

- **Waiting for you**: Status is Waiting for you or Your turn, grouped by Site. This is the user's Monday view.
- **All sites**: grouped by Site, filtered to Waiting for you. An agency owner sees the count per client here.
- One view per site, filtered by Site.

## When there is no board yet

The kit ships with no board and no Notion IDs. Each user gets their own board, created in their own workspace on the first run.

If `board_url` in the state is empty, ask the user whether they already have an SEO Autopilot Board and, if so, for its link. If they give one, use it. If not, search Notion for a database named SEO Autopilot Board. If it exists, confirm with the user that it is theirs and use it. If not, ask which Notion page the board should live under, then create it there with the properties above and the views. Then save its address:

`python3 scripts/state.py board <site> <url>`

Add the site's domain as a Site value. Create one page titled with the domain, next to the database, for the check-up.

## Reading the board (step 1)

Query cards where Site is this site. Act on:

| What you find | What it means |
| --- | --- |
| Status Approved | Carry out the action in step 2 |
| Status Changes wanted | Read the user's comment or note on the card, revise the draft in step 6, set it back to Waiting for you |
| Status Skipped | Do nothing. Do not raise the same card again for 30 days |
| Type Question with an Answer | Save the answer to the right site file, set the card to Done |
| Status Your turn, later marked Done by the user | Log it as done by the user |

## Writing to the board

One card per risky action or question. Put the user's decision first in the card body, then the detail.

**Never raise a card that is already open.** Before creating one, look for a card for this site with the same Name or the same Draft whose Status is Waiting for you, Your turn or Changes wanted. If there is one, update it. A question that was asked and not answered is not asked again: leave the open card as it is.

| Situation | Type | Status | Also set |
| --- | --- | --- | --- |
| A draft needs a yes | Approval | Waiting for you | Draft, Role, Due |
| Only the user knows a fact | Question | Waiting for you | Role. Ask one thing, in plain words |
| The kit carried out an approved action | Approval | Done | Result: what happened, with the link |
| The action failed | Approval | Failed | Result: the error in plain words and what to try |
| The app cannot do the action itself | Approval | Your turn | Draft: the ready-to-copy file. Result: the steps to do by hand |
| Something the user should know, no action | Note | Done | |

Never raise more than one new content Approval per run. Reactive refreshes are capped at three.

## The check-up

On the site's page, replace the check-up text at the end of every run:

```
Check-up, <date>
Clicks: <n> (<change> against the run before)
Impressions: <n> (<change>)
Keywords in the top 10: <n> (<change>)
Watch: <the one thing that most needs attention, or "nothing unusual">
Done this run: <short list>
Next: <what is due next and when>
Dashboard: data/dashboard.html in the site folder
```

On the first run there is nothing to compare with. Say "first snapshot" in place of the change.

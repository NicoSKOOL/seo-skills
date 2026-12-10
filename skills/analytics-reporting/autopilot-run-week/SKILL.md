---
name: autopilot-run-week
description: Use when someone says "run this week", "run the autopilot", "what is due for this site", "set up a new autopilot site", or a scheduled run starts in a folder that holds state.json or an AGENTS.md naming the SEO Autopilot. Runs one SEO Autopilot run for one website folder. It picks up approvals from the Notion board, works out what is due, pulls data, runs the due roles, and puts anything risky back on the board for a yes.
---

# Autopilot: run this week

One run, one site folder. The folder holds the facts about the site. This skill holds the order of work. Every site uses the same steps.

**Needs the other SEO Autopilot skills installed next to it:** autopilot-setup, autopilot-analyst, autopilot-content and autopilot-links, plus cite-me from github.com/NicoSKOOL/seo-skills (`npx skills add NicoSKOOL/seo-skills --skill cite-me`) (the writer the Content role calls).

**Scripts** live in this skill's `scripts/` folder. Call them with their full path and plain `python3`. `<site>` below means the site folder.

## Before anything

1. **No `state.json` in the folder?** First look for `SITE.md` or `AGENTS.md`. If either is there, this is an existing site that lost its state: stop, tell the user `state.json` is missing and should be restored from a backup or sync history, and do nothing else. Never start a new site inside it. If the folder holds neither, this is a new site. Read `references/new-site.md` and follow it. It creates the folder with `new_site.py` and runs the connection check in `references/connections.md`.
2. Run `python3 scripts/state.py render <site>`. If it stops with an error, tell the user what it said and end the run. Never repair or overwrite `state.json` yourself.
3. Read `<site>/SITE.md`. Do not read the other site files yet. Each role reads only the ones it needs.

## The seven steps

Do them in order. Say one short line to the user at the start of each step.

### 1. Read the board

Read `references/board.md`. Collect, for this site only: cards set to **Approved**, cards set to **Changes wanted**, cards set to **Skipped**, **Question** cards with an Answer, and **Your turn** cards the user marked Done. If state lists drafts under `not_on_board`, put those on the board first.

If the board cannot be reached, read `references/safety.md` (the section on Notion) and continue with safe work only.

### 2. Carry out what was approved

Read `references/safety.md`. For each Approved card, do the action, then write the result on the card. For each Changes wanted card, hand the note to the role that made the draft in step 6. For each answered Question, write the fact into the right site file (`SITE.md`, `voice.md`, `experience.md` or `image-style.md`) and set the card to Done. Log each action:

`python3 scripts/state.py log <site> "<what was done>"`

### 3. Work out what is due

`python3 scripts/due.py <site>`

The list is the plan for this run. The rules are in `PLAYBOOK.md`. If `intake` is the step listed, follow `references/new-site.md` from step 2. Do not add tasks of your own, and do not run a task that is not on the list. If a setup step is listed, it is the only thing due. When a setup step is finished and marked done, run `due.py` again and go on to the next setup step in the same run. Stop the run when a step needs the user (the intake interview, or a missing connection) or when setup is complete. The weekly rhythm starts on the next run.

### 4. Pull fresh data and save the snapshot

Only when `weekly_data` or `baseline` is on the list. Open the autopilot-analyst skill and let it write the incoming files. If the Analyst could not pull data, skip the rest of this step. Otherwise:

`python3 scripts/snapshot.py ingest <site>`

If it lists a problem, the file was not saved: tell the user what it said, log it, and go on without new data. When step 6 reaches `weekly_data`, the pull is already done: only the Analyst's read is left.

### 5. Mastermind review

Read `references/mastermind.md`. It compares the new snapshot with the last one and may add reactive tasks to the queue. Then run `due.py` again and use the new list.

### 6. Run the due roles, in list order

For each item, open the skill named in its `skill` field and give it the task id and the site folder. Open a role's skill only when it is on the list. One task at a time.

- Safe work (research, drafts, reports, data) is done directly.
- Risky work (anything that changes the live site or reaches someone outside) is drafted into `<site>/drafts/` and becomes a card set to **Waiting for you**. Nothing risky happens in this step.
- A fact the role cannot find in the site files becomes a **Question** card. Never invent it.

After each finished task: `python3 scripts/state.py done <site> <task id>`, or for a reactive item `python3 scripts/state.py queue-done <site> <queue id>`. Then one log line. If a task fails, log why, leave it not done, and move to the next one.

### 7. Close the run

1. `python3 scripts/state.py ran <site>`
2. `python3 scripts/snapshot.py summary <site>` and write the check-up on the site's page on the board (format in `references/board.md`).
3. `python3 scripts/dashboard.py <site>`. In an app that can show an artifact, show the dashboard there too.
4. Tell the user, in this order: what is waiting for them (with the board link), questions for them, what was done, what is next and when. Keep it under 12 lines.

## Rules that never bend

- Nothing changes the live site, and nothing reaches an outsider, without a card set to Approved.
- Approvals act on the next run. Nothing fires at the moment of the click.
- Nothing about one site is copied into another site's folder, or into any skill.
- A missed week is caught up, never stacked: each task runs at most once per run.

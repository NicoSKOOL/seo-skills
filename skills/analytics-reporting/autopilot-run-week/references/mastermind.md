# Mastermind review

This is step 5 of every run. It is a review, not a separate agent. Its job is to change the order of work when the data says so.

## What to do

1. `python3 scripts/snapshot.py droppers <site>`
   Each item is a page whose clicks fell at least 30% and at least 10 clicks against the snapshot before. On the first run the list is empty. That is normal.
2. If the script warns that the pull looks broken, queue nothing and write the warning as the one thing to watch. Otherwise queue a refresh for the three largest droppers only (the list is worst first):
   `python3 scripts/state.py queue-add <site> content "refresh <page>" "clicks fell from <prev> to <curr>"`
   The script refuses a page that is already queued or was refreshed in the last 30 days. Accept that.
3. Read the Analyst's latest `data/read-*.md`. If it names something that changes the plan (a page stuck just off page one, two pages competing for one search), queue it for the role that owns the fix, with the reason. Keep to what the data shows.
4. Run `due.py` again. Reactive tasks are placed before the new piece of content, and at most three run per run. The rest wait.

## Rules

- A dropped page is refreshed before a new page is written.
- Never queue more than the data supports. No dropper, no reactive task.
- Do not reorder the setup track. It runs in its fixed order.
- A fact you cannot find in `SITE.md`, `voice.md` or `experience.md` becomes a Question card. Never invent a fact, a result, a client or a number.
- One line in the log for each task queued, with the reason.

## The one thing to watch

Pick one line for the check-up: the largest dropper, or the thing in the Analyst's read that most needs the user's eye. If nothing stands out, say "nothing unusual".

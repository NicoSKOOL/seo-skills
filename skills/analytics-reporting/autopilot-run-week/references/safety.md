# Safe and risky

## The line

**Safe, done directly:** research, audits, keyword work, data pulls, reports, drafts saved in the site folder, cards and check-up text on the board.

**Risky, needs a card set to Approved first:** publishing or changing a page, applying internal links to live pages, changing a title or meta description on the live site, sending an email, replying to a review, posting to a Google Business Profile, submitting to a directory, anything else that changes the live site or reaches a person outside.

If you are not sure which side something is on, it is risky.

## Carrying out an approved action

1. Check the card is for this site and its Status is Approved now. Read it again right before acting.
2. Open the draft file. If its `open_markers` is above zero, or the text still holds a `[YOUR EXPERIENCE HERE]` or `[FACT NEEDED: ...]` marker, do not publish it, even when the card says Approved. Set the card back to Waiting for you and say which gaps are still open.
3. Check the draft file on the card still exists and matches what was approved. If the draft changed after approval, set the card back to Waiting for you and say why.
4. Record it before you act: `python3 scripts/state.py acting <site> <draft path, or the card name when there is no draft>`. If the script stops and says it was already carried out, do not act again. A run was cut off after the action: find the result (the live page, the pull request), write it on the card, set the card to Done, and move on.
5. Do the action once.
6. Write the Result on the card and set it to Done, or to Failed with the reason. If it failed and nothing on the live site changed, clear the record so it can be tried again after a new yes: `python3 scripts/state.py not-acted <site> <the same key>`.
7. Add a log line.

## Publishing

Look at how `SITE.md` says pages get published.

- **A WordPress connector is connected:** create or update the post or page after approval. Publish it only if the card says publish. Otherwise leave it as a draft in WordPress and say so in the Result.
- **The site is a code repo you can reach:** add the content on a new branch and open a pull request. Put the link in the Result. Do not merge unless `SITE.md` says posts may be merged.
- **Neither:** set the card to **Your turn**. The Draft is the finished, ready-to-copy file. The Result lists the steps to paste and publish it by hand.

Never guess a login, a domain or a repo.

## When the app cannot do an action

Anything the app has no connector for becomes a Your turn card with a prepared draft and plain steps. The user does it and marks the card Done.

## When Notion cannot be reached

1. Finish all safe work. Keep every draft in `<site>/drafts/`.
2. Do nothing risky. Without the board there is no Approved card to act on.
3. For each draft that should have a card: `python3 scripts/state.py hold <site> <draft path>`, with the path relative to the site folder. This adds it to `not_on_board`. A question has no draft, so hold its text: `python3 scripts/state.py hold <site> "question: <the question in one line>"`.
4. Say so plainly at the end of the run: which drafts are waiting and that the board could not be reached.
5. On the next run, before anything else, create the cards, then `python3 scripts/state.py release <site> <the exact text held>` for each, as `STATE.md` shows it.

## When a connection is missing

Read `references/connections.md`. A role that needs a missing connection is skipped with a log line and one Question card. It is not a failure, and the rest of the run goes on.

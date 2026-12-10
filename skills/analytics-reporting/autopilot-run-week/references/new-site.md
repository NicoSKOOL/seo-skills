# Starting a new site

Do this when the folder has no `state.json`.

## 1. Create the folder

Ask for the domain if you do not have it. Then:

`python3 scripts/new_site.py <parent folder> <domain>`

The usual parent folder is `~/autopilot-sites`. The script refuses a folder that already exists. If it refuses, stop and ask the user. Never write into an existing folder by hand.

If the user already opened an empty folder for this site, create the site next to it and tell them which folder to open from now on.

## 2. Check the connections

Read `references/connections.md` and run the check. Do not start the interview until the required connections work or the user has chosen to continue without one.

## 3. Fill in the site files

Interview the user. One question at a time, in plain words. Read the live site first so you only ask what you could not find.

| File | What to collect |
| --- | --- |
| `SITE.md` | The business, the website and how it publishes, local or not, services (and what each includes), contact and call to action, prices or how pricing works, guarantees and licences, opening hours, customers and area, competitors, goals, what not to touch |
| `voice.md` | How the site sounds, words to use and avoid, person and spelling, two or three passages that sound right |
| `experience.md` | Real jobs and results, mistakes and lessons, credentials, photos, people |
| `image-style.md` | Light, lens, mood, palette, and what never to show |

Write what the user says. Leave a heading empty if they have nothing for it yet. Empty is fine. Invented is not.

Show the four files to the user and ask them to correct anything wrong.

## 4. The board

Follow "When there is no board yet" in `references/board.md`.

## 5. Finish

`python3 scripts/state.py done <site> intake`

Tell the user the next run will start the audit, and that saying "run this week" in this folder is all they need to do.

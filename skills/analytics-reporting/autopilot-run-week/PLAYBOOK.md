# Playbook

This is the order of work for every site. The machine version is `playbook.json`. If the two ever differ, `playbook.json` wins.

## Setup track (once, in order)

Each step unlocks the next. While a setup step is open, it is the only thing due.

| Step | What happens | Role |
| --- | --- | --- |
| intake | Connections are checked and the site files are filled in | Setup |
| audit | The site is audited | Setup |
| keyword_map | The page plan is built from keyword data | Setup |
| fix_list | The audit becomes a list of fixes, each waiting for a yes | Setup |
| baseline | The first data snapshot is saved | Setup |

## Rhythm (repeating, in this order)

| Task | Role | How often |
| --- | --- | --- |
| weekly_data | Analyst | every 7 days |
| monthly_cannibalization | Analyst | every 30 days |
| monthly_refresh | Content | every 30 days |
| weekly_content | Content | every 7 days |
| weekly_links | Links | every 7 days |
| quarterly_audit | Setup | every 90 days |

## Rules

- A task is due when it has never been done, or when its interval has passed.
- A task is due once per run, however many weeks were missed. Missed weeks never stack.
- Reactive tasks (for example "this page dropped, refresh it") wait in a queue. At most 3 run per run, oldest first, and they run before the new piece of content.
- `python3 scripts/due.py <site folder>` gives the list for today.

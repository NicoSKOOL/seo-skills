# 6. Bad Review Alerts

**Job:** 1 to 3 star reviews (and any red-flag review) are never posted. The owner gets an email with the review and a suggested reply.

**Why it matters (one line):** a bad review answered badly, or not at all, costs more than the review itself.

Needs: Windsor (reviews) and Gmail (the alert). Without Gmail, show the alert in chat.

## Step 1: Find them

Same pull as sub skill 5 (reuse it if 5 just ran): reviews with no owner reply that are 1, 2 or 3 stars, or carry a red flag (staff named in a complaint, refund, injury, legal threat, health or safety, looks fake). Skip any already alerted (run log).

No bad reviews: say "No bad reviews waiting. Nothing sent." If the owner wants to see how an alert looks, offer a test alert marked TEST in the subject, built from an invented review that is clearly labelled as invented.

## Step 2: Write the suggested reply (under 80 words)

- Thank them for the feedback.
- Acknowledge what they said in neutral words, without accepting blame ("I'm sorry your experience fell short of what you expected").
- No defence, no details of the job, no facts in dispute, no client details.
- Never offer a refund, discount or anything in return. Never ask them to change or remove the review.
- Invite them to get in touch privately: "Please email me at <owner email> so I can look into this personally."
- The sign-off from business.md.
- A 3-star review: thank them for the good part first, then the same pattern.

## Step 3: Send the alert to the owner (a Gmail draft addressed to the owner)

Create a Gmail draft with `create_draft`:
- To: the alert email in business.md.
- Subject: `<stars> star review needs you: <first name>`
- Body:
  ```
  New <stars> star review on Google, <date>
  From: <name>
  "<review text>"

  Suggested reply (not posted):
  <draft>

  What to do: edit the reply if you want, then post it from your Google Business Profile, or tell Claude "post the reply to <name> with: <your text>".
  Why I didn't post it: bad reviews always wait for you.
  ```
Make the report artifact (`references/report.md`, row "6 Bad Review Alerts") with each review and its suggested reply. In preview mode the alert email goes in the report as a draft instead of Gmail.

Tell the owner in chat: "Alert for <n> review(s) is in your Gmail drafts. I never post these." (Preview: "Alert email is in the report, nothing was drafted or posted.")

In a scheduled run, the draft in Gmail is the alert. Never use a send tool.

## Step 4: If the owner asks you to post it

Only when the owner writes "post the reply to <name>" (with or without their edit) in this chat: post exactly that text with Windsor `reply_to_review`, read it back, and log it.

## What the owner still does
Decide on the reply and post it (or tell Claude to post their exact words).

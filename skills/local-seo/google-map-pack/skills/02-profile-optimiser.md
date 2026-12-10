# 2. Profile Optimiser

**Job:** compare every field of the Google Business Profile with business.md and with the top 3, then fill the gaps the owner approves: description, services, attributes, hours, website link.

**Why it matters (one line):** the profile is what Google shows in the map pack. Empty fields are free points left on the table.

Needs: Windsor (reads and writes) and DataForSEO (rival categories, if Rivals Lite has not run). Without Windsor: read the public profile from DataForSEO and give copy-paste text instead of writing.

## Step 1: Read

- Profile details, services, attributes, photo count, latest post date, reviews summary (tools in `references/connectors.md`).
- Current attributes: `location_attributes`. Google rejects attributes that don't fit the category, so suggest common ones for the category and let Google's answer decide.
- Rivals' categories from business.md (Rivals Lite). If missing, look them up with `business_data_business_listings_search` on the top 3.

## Step 2: Check, in this order

Write each finding as: FIELD | NOW | SHOULD BE | WHY | RISK (none / re-verification).

1. **Name, address, phone:** profile vs website vs business.md, word for word (suite numbers, abbreviations, old numbers). Flag keywords or city names in the name that aren't on the signage.
2. **Primary category:** the most specific category that matches the top service. Show what the top 3 use. Owner decides.
3. **Additional categories:** only services the business really offers and has a page for. Flag ones 2 or more rivals share and the business lacks. Flag ones it doesn't really do.
4. **Services:** every service page on the website has a matching service on the profile, each with a plain description under 300 characters taken from the website. Prices only if business.md allows. The update REPLACES the whole list: always resend the existing items with the changes.
5. **Attributes:** fill the ones business.md says are true. Ask about the rest. Never set one you're unsure of.
6. **Description (750 characters max):** what they do, where, for whom, why them, in plain words. Lead with the top service and the main city. No links, no prices, no offers, no "best". Show the current one next to the new one, with the character count.
7. **Website, phone, hours:** the link goes to the right page; the phone matches; hours match; holiday hours set for the next 3 months.
8. **Activity (for the other sub skills):** last post date, photo count and newest photo date, review count, rating, unanswered reviews.

## Step 3: The gap report

Make the report artifact (`references/report.md`, row "2 Profile Optimiser"). Every change you'd make goes in it as a numbered draft, with the new text in full (description with its character count out of 750, services, hours, attributes). Name, address, categories and service area go in "Ask you first" with the risk in one line.

In chat: 3 to 5 lines, then "Reply 'approve all', 'approve 1, 3', or tell me what to change." (In preview mode, end with "Preview: nothing will be applied.")

## Step 4: Apply (after approval only, never in preview mode)

- One change at a time with the Windsor actions in `references/connectors.md` (`validate_only: true` first where the action has it). Then read the profile back and confirm it shows. Google reviews some edits: if it doesn't show yet, say "pending Google review".
- Name, address, categories, service area: only after the owner writes "yes, change <field>".
- Log each change in business.md: `<date> | profile | <field>: <old> -> <new>`.
- Finish with: "Applied <n> changes. <n> pending Google review. <n> waiting for your decision."

## What the owner still does
Approve any change to name, address, categories or service area. The skill never changes those alone.

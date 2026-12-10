---
name: local-seo-citations
description: Find the citation / business-directory listings (free AND paid) a local business should be on, using deep web research scoped to its exact niche + service area. Produces a prioritized, submission-ready citations list. The manual/Tier-1 half of the "Build Authority" push.
version: 0.2.0
requires:
  - A populated client.md (niche/services/areas/location), from the onboarding skill
  - The deep-research skill (fan-out web research + verification)
---

# Local SEO Citations Finder

Citations (consistent NAP listings across directories) are a core local-ranking and
authority signal, and the manual lever in the "Build Authority" push (alongside reviews
+ links). This skill finds the directories worth the operator's time, tailored to the
business, instead of a generic copy-paste list.

## Workflow

1. **Build the research query** from the client knowledge base:
   ```bash
   python scripts/build_query.py --client clients/<name> --industry "<niche>"
   ```
   Reads `client.md` (services, areas, location_code) and emits a scoped question covering
   four directory categories: general, industry-specific, local/regional, data aggregators.

2. **Run deep research.** Invoke the **deep-research** skill with that query (it fans out
   parallel web searches, fetches + verifies sources, and returns a cited report). This is
   how we find *as many real, currently-operating* free + paid listings as possible rather
   than guessing.

3. **Lock the NAP first.** Pull the canonical name/address/phone/website the operator
   will paste into *every* directory, and confirm nothing is missing:
   ```bash
   python scripts/nap_block.py --client clients/<name>
   ```
   It prints a paste-ready block and ⚠️ flags any blank/placeholder field (e.g. a missing
   address). **Do not start submissions until the NAP is complete**, fixing inconsistent
   listings afterward is slow and costs ranking.

4. **Distill into the client folder.** Turn the research report into
   `clients/<name>/citations.md`:
   - Grouped by the four categories, **free-first** within each.
   - Columns: directory · URL (submission page) · free/paid (+ price) · why it matters.
   - A "do these first" priority block (highest local-ranking impact, NAP-consistent).
   - Paste the canonical NAP block from step 3 at the top so every listing stays consistent.

## Tiering (from the video brief)
- **Tier 1 (DIY / < ~3 clients):** work the `citations.md` list by hand, submit NAP to each.
- **Tier 2 (scale / > ~3 clients):** push the same NAP through **BrightLocal**, which
  builds/cleans citations at volume so it stops eating the operator's time.

## Notes
- Always submit the **same NAP** everywhere (the #1 citation mistake is inconsistency).
- Re-run periodically; new niche/local directories appear and dead ones should be dropped.
- Pairs with the audit's NAP cross-check and Zernio (GBP) so the profile + citations agree.

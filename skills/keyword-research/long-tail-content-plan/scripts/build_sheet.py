"""Build the long-tail content plan workbook (.xlsx) from plan.json.

plan.json:
{
  "site": "example.com",
  "source": "Google Search Console, last 3 months to 2026-12-01, 6+ word queries",
  "groups": {
    "<group name>": {"action": "Add section" | "Rewrite" | "New page",
                     "target": "/existing/url/ or short name of the new page",
                     "page_title": "Only for New page: the new page's title",
                     "link_from": "Optional: page(s) that should link to it, e.g. the page Google shows now"}
  },
  "terms": [
    {"query": "...", "impressions": 120, "position": 8.4, "page": "/url/ or null",
     "group": "<group name>", "heading": "The question heading that answers it"},
    {"query": "...", "impressions": 40, "position": 3.1, "page": "/url/", "answered": true},
    {"query": "...", "impressions": 90, "position": 30, "page": null, "skip": "pasted spreadsheet header"}
  ]
}

Groups with the same action and target are shown as one block on the Content plan,
so a page appears once with all its headings.

Usage: python build_sheet.py plan.json OUT.xlsx
Prints the row ranges for adding dropdowns in a live Sheet.
"""
import json, sys
from collections import OrderedDict, defaultdict
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

ACTIONS = {"Add section", "Rewrite", "New page"}
WHY = {
    "New page": "No page fits these questions. Google shows a different type of page, or ranks it 20+.",
    "Add section": "Google already shows this page for these questions. It just doesn't answer them yet.",
    "Rewrite": "This is the right page, but it's too thin, or Google shows another page instead.",
}
PRIO = {"1 Quick win": 0, "2 High": 1, "3 Later": 2, "-": 3}
ROLE = {"Write this heading": 0, "Covered by that heading": 1, "Already answered": 2, "Skip": 3}


def fail(msg):
    sys.exit(f"plan.json problem: {msg}")


def main(plan_path, out_path):
    plan = json.load(open(plan_path))
    groups, terms = plan["groups"], plan["terms"]
    for g, v in groups.items():
        if v.get("action") not in ACTIONS:
            fail(f"group '{g}' has action {v.get('action')!r}; use one of {sorted(ACTIONS)}")
        if v["action"] == "New page" and not v.get("page_title"):
            fail(f"group '{g}' is a New page but has no page_title")
    for t in terms:
        t["query"] = " ".join(str(t["query"]).split())
        if t.get("skip"):
            t["role"] = "Skip"
        elif t.get("answered"):
            t["role"] = "Already answered"
        else:
            if t.get("group") not in groups:
                fail(f"term '{t['query']}' has group {t.get('group')!r}, which is not in groups")
            if not t.get("heading"):
                fail(f"term '{t['query']}' has no heading")
            t["role"] = None

    def block_of(g):
        v = groups[g]
        return (v["action"], v.get("page_title") or v["target"])

    work = [t for t in terms if t["role"] is None]
    total = sum(t["impressions"] for t in work) or 1
    bimp, bpos = defaultdict(int), defaultdict(float)
    for t in work:
        b = block_of(t["group"])
        bimp[b] += t["impressions"]
        bpos[b] += t["impressions"] * float(t["position"] or 0)
    prio = {}
    for b, B in bimp.items():
        P = bpos[b] / B
        share = B / total
        if b[0] == "Add section" and ((P <= 10 and share >= 0.01) or share >= 0.07):
            prio[b] = "1 Quick win"
        elif share >= 0.02:
            prio[b] = "2 High"
        else:
            prio[b] = "3 Later"
    gimp = {g: bimp[block_of(g)] for g in groups}
    lead = {}
    for t in work:
        k = (t["group"], t["heading"])
        if k not in lead or t["impressions"] > lead[k]["impressions"]:
            lead[k] = t
    for t in work:
        t["role"] = "Write this heading" if lead[(t["group"], t["heading"])] is t else "Covered by that heading"
        t["priority"] = prio[block_of(t["group"])]
    for t in terms:
        t.setdefault("priority", "-")

    order = sorted(prio, key=lambda b: (PRIO[prio[b]], -bimp[b], b))
    hdr_font, hdr_fill = Font(bold=True), PatternFill("solid", fgColor="F3F3F3")
    mid = Alignment(wrap_text=True, vertical="center")
    wb = Workbook()

    # Read me
    m = wb.active
    m.title = "Read me"
    n_terms = len(terms)
    n_heads = len(lead)
    cnt = defaultdict(int)
    for t in terms:
        cnt[t["role"]] += 1
    lines = [
        f"Long-tail content plan: {plan.get('site', '')}", "",
        f"Google showed this site for {n_terms} long questions. You don't write {n_terms} answers.",
        f"Most are the same question worded differently. Grouped by answer, they come down to {n_heads} headings across {len(order)} pieces of content.", "",
        "1. Start on the Content plan tab. It's the to-do list.",
        "   One block = one piece of work: a new page, a rewrite, or new sections on a page that already ranks. Work top to bottom.",
        "   Each heading has its own row. Write it as the question people search, then a 2-sentence answer right under it, then the detail.",
        "   For 'Add section' blocks, the headings go on the page in 'Where it goes'. For 'New page' blocks, they become the H2s of the new page.", "",
        "2. The Search terms tab shows where every search term went.",
        f"   Write this heading ({cnt['Write this heading']}): the best-performing wording of that question. It's the heading you write.",
        f"   Covered by that heading ({cnt['Covered by that heading']}): same answer, different wording. Don't write it separately. Use its words in the answer if they fit.",
        f"   Already answered ({cnt['Already answered']}): the page already ranks and answers it. Leave it.",
        f"   Skip ({cnt['Skip']}): not real questions (pasted spreadsheet headers, bot queries, other brands, off-topic, or languages the site doesn't serve).", "",
        "3. Actions",
        "   Add section: Google already shows the page for this question, but the page doesn't answer it yet.",
        "   Rewrite: the right page exists, but it's too thin, or Google shows a different page instead.",
        "   New page: no existing page fits. Google ranks a different type of page, usually at position 20 or lower.", "",
        "4. Priority",
        "   1 Quick win: new sections on a page already around the top 10 (with real volume), or a very large block.",
        "   2 High: groups with a big share of the impressions.   3 Later: everything else.", "",
        f"Source: {plan.get('source', 'Google Search Console')}",
    ]
    for line in lines:
        m.append([line])
    m.column_dimensions["A"].width = 150
    m["A1"].font = Font(bold=True, size=14)
    for i, line in enumerate(lines, 1):
        if line[:2] in ("1.", "2.", "3.", "4."):
            m[f"A{i}"].font = hdr_font

    # Content plan: one row per heading, piece-level cells merged
    p = wb.create_sheet("Content plan")
    p.append(["Priority", "Action", "Where it goes", "#", "Heading to write (question + 2-sentence answer)",
              "Search terms covered", "Impressions", "Avg position", "Why this action"])
    line = Side(style="thin", color="BBBBBB")
    row = 2
    def where_of(v):
        w = f"NEW PAGE: {v['page_title']}" if v["action"] == "New page" else v["target"]
        return w + (f"\nLink to it from: {v['link_from']}" if v.get("link_from") else "")

    for b in order:
        gs = [g for g in groups if block_of(g) == b]
        v = dict(groups[gs[0]])
        v["link_from"] = ", ".join(dict.fromkeys(groups[g]["link_from"] for g in gs if groups[g].get("link_from"))) or None
        g = b
        heads = defaultdict(list)
        for t in work:
            if t["group"] in gs:
                heads[t["heading"]].append(t)
        heads = sorted(heads.items(), key=lambda kv: -sum(x["impressions"] for x in kv[1]))
        where = where_of(v)
        start = row
        for i, (h, ts) in enumerate(heads, 1):
            T = sum(x["impressions"] for x in ts)
            P = sum(x["impressions"] * float(x["position"] or 0) for x in ts) / T
            first = i == 1
            p.append([prio[g] if first else None, v["action"] if first else None, where if first else None,
                      i, h, len(ts), T, round(P, 1), WHY[v["action"]] if first else None])
            row += 1
        end = row - 1
        if end > start:
            for col in "ABCI":
                p.merge_cells(f"{col}{start}:{col}{end}")
        for col in "ABCDEFGHI":
            p[f"{col}{start}"].border = Border(top=line)
    plan_last = row - 1
    for c, w in zip("ABCDEFGHI", [13, 16, 40, 5, 62, 12, 12, 12, 46]):
        p.column_dimensions[c].width = w
    for c in p[1]:
        c.font, c.fill, c.alignment = hdr_font, hdr_fill, mid
    for r in p.iter_rows(min_row=2):
        for c in r:
            c.alignment = mid
        r[3].alignment = Alignment(horizontal="center", vertical="center")
        r[7].number_format = "0.0"
    p.freeze_panes = "D2"

    # Search terms
    s = wb.create_sheet("Search terms")
    s.append(["Search term", "What to do with it", "Heading it's answered under", "Where it goes", "Priority",
              "Impressions", "Position", "Page Google shows now", "Topic group"])
    def key(t):
        g = t.get("group") or ""
        return (ROLE[t["role"]] >= 2, PRIO[t["priority"]], -gimp.get(g, 0), g, t.get("heading") or "",
                ROLE[t["role"]], -t["impressions"])
    for t in sorted(terms, key=key):
        g = t.get("group")
        if t["role"] == "Skip":
            heading, where = f"- ({t['skip']})", "-"
        elif t["role"] == "Already answered":
            heading, where = "(already answered on the page)", t.get("page") or "-"
        else:
            heading = t["heading"]
            where = where_of(groups[g])
        s.append([t["query"], t["role"], heading, where, t["priority"], t["impressions"], t["position"],
                  t.get("page") or "(not in export)", g or "-"])
    for c, w in zip("ABCDEFGHI", [55, 24, 55, 44, 13, 12, 10, 44, 36]):
        s.column_dimensions[c].width = w
    for c in s[1]:
        c.font, c.fill = hdr_font, hdr_fill
    for r in s.iter_rows(min_row=2):
        r[0].alignment = r[2].alignment = Alignment(wrap_text=True, vertical="top")
        r[6].number_format = "0.0"
    s.freeze_panes = "B2"

    wb.save(out_path)
    print(json.dumps({"saved": out_path, "search_terms": n_terms, "headings": n_heads, "pieces": len(order),
                      "content_plan_rows": f"2:{plan_last}", "search_terms_rows": f"2:{n_terms + 1}"}))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python build_sheet.py plan.json OUT.xlsx")
    main(sys.argv[1], sys.argv[2])

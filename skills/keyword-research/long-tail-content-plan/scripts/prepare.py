"""Load Search Console long-tail queries, drop noise, and list them for grouping.

Accepts any of:
  - a Search Console export: the .zip, its Queries.csv, or the .xlsx
  - a Windsor.ai get_data result saved as JSON (fields: query, page, impressions, position)

Writes candidates.json next to --out and prints a compact listing to read.
With Windsor data every query keeps the page Google showed. A plain GSC export
has no page column, so `page` is null and pages are matched later by topic.

Usage:
  python prepare.py INPUT --out WORKDIR [--min-words 6] [--min-impressions 5]
"""
import argparse, csv, io, json, re, sys, zipfile
from collections import defaultdict
from pathlib import Path

COLUMN_WORDS = ["search volume", "keyword difficulty", "cpc", "serp features", "previous position",
                "competition", "traffic cost", "intent", "seed keyword", "data model", "number of results"]


def looks_like_header(q):
    parts = [p for p in q.split(",") if p.strip()]
    if len(parts) >= 5 and sum(len(p.split()) for p in parts) / len(parts) <= 3:
        return True
    return "?" not in q and sum(w in q for w in COLUMN_WORDS) >= 3


def templated(rows):
    """Queries that repeat one template with only a place swapped in: 'monitor data with keyword research in london'."""
    stem = defaultdict(set)
    for r in rows:
        m = re.match(r"(.+?) in ([a-z .]+)$", r["query"].lower())
        if m:
            stem[m.group(1)].add(m.group(2))
    return {k for k, v in stem.items() if len(v) >= 3}


NOISE = [
    (r"^\s*[#|]", "pasted table"),
    (r"context:\s*location|my location is", "AI assistant prompt"),
    (r"^\d{2,}:\s", "numbered bot query"),
    (r"(.{25,})\1", "repeated text"),
]


def load_rows(path: Path):
    """Return list of dicts: query, page (or None), impressions, position."""
    name = path.name.lower()
    if name.endswith(".json"):
        data = json.loads(path.read_text())
        rows = data.get("data", data) if isinstance(data, dict) else data
        agg = defaultdict(lambda: [0, 0.0])
        for r in rows:
            q, p = r.get("query"), r.get("page")
            if not q:
                continue
            i = float(r.get("impressions") or 0)
            agg[(q, p)][0] += i
            agg[(q, p)][1] += float(r.get("position") or 0) * i
        return [dict(query=q, page=p, impressions=int(v[0]),
                     position=round(v[1] / v[0], 1) if v[0] else None)
                for (q, p), v in agg.items()]
    if name.endswith(".zip"):
        with zipfile.ZipFile(path) as z:
            member = next(n for n in z.namelist() if n.lower().endswith("queries.csv"))
            text = z.read(member).decode("utf-8-sig")
        return rows_from_table(csv.reader(io.StringIO(text)))
    if name.endswith(".csv"):
        return rows_from_table(csv.reader(io.StringIO(path.read_text(encoding="utf-8-sig"))))
    if name.endswith(".xlsx"):
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True)
        ws = wb["Queries"] if "Queries" in wb.sheetnames else wb.worksheets[0]
        print("Note: the .xlsx export stops at 1,000 queries. The CSV in the .zip has all of them.",
              file=sys.stderr)
        return rows_from_table(([str(c) if c is not None else "" for c in r] for r in ws.iter_rows(values_only=True)))
    sys.exit(f"Don't know how to read {path.name}. Give the GSC .zip, Queries.csv, .xlsx, or a Windsor JSON.")


def rows_from_table(reader):
    reader = iter(reader)
    header = [h.strip().lower() for h in next(reader)]
    qi = next(i for i, h in enumerate(header) if "quer" in h)
    ii = header.index("impressions")
    pi = header.index("position")
    out = []
    for r in reader:
        if len(r) <= max(qi, ii, pi) or not r[qi]:
            continue
        out.append(dict(query=r[qi], page=None,
                        impressions=int(float(r[ii] or 0)),
                        position=round(float(r[pi] or 0), 1)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--out", required=True)
    ap.add_argument("--min-words", type=int, default=6)
    ap.add_argument("--min-impressions", type=int, default=5)
    a = ap.parse_args()
    rows = load_rows(Path(a.input))
    pages_summary = None
    if a.input.lower().endswith(".zip"):
        with zipfile.ZipFile(a.input) as z:
            pm = next((n for n in z.namelist() if n.lower().endswith("pages.csv")), None)
            if pm:
                pages_summary = list(csv.reader(io.StringIO(z.read(pm).decode("utf-8-sig"))))
    keep = []
    for r in rows:
        q = " ".join(r["query"].split())
        r["query"] = q
        if len(q.split()) < a.min_words or r["impressions"] < a.min_impressions:
            continue
        r["noise"] = ("pasted spreadsheet header" if looks_like_header(q)
                      else next((why for rx, why in NOISE if re.search(rx, q.lower())), None))
        keep.append(r)
    tmpl = templated(keep)
    for r in keep:
        m = re.match(r"(.+?) in ([a-z .]+)$", r["query"].lower())
        if not r["noise"] and m and m.group(1) in tmpl:
            r["noise"] = "templated bot query"
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "candidates.json").write_text(json.dumps(keep, indent=1))

    has_pages = any(r["page"] for r in keep)
    real = [r for r in keep if not r["noise"]]
    print(f"{len(keep)} queries with {a.min_words}+ words and {a.min_impressions}+ impressions "
          f"({len(keep) - len(real)} flagged as noise). Page Google showed: {'yes' if has_pages else 'NO (match pages by topic)'}")
    if pages_summary:
        print("\n### Pages.csv: pages that showed for these long queries (impressions, avg position).")
        print("Use it to judge fit: a page built for a topic with few impressions or position 30+ is not seen as the answer.")
        for r in pages_summary[1:]:
            if len(r) >= 5:
                print(f"{r[2]}|{r[4]}|{r[0]}")
    print("\nFormat: impressions | position | query")
    groups = defaultdict(list)
    for r in real:
        groups[r["page"] or "(no page in export)"].append(r)
    for page, rs in sorted(groups.items(), key=lambda kv: -sum(x["impressions"] for x in kv[1])):
        print(f"\n### {page}  ({len(rs)} queries, {sum(x['impressions'] for x in rs)} impressions)")
        for r in sorted(rs, key=lambda x: -x["impressions"]):
            print(f"{r['impressions']}|{r['position']}|{r['query'][:160]}")
    noise = [r for r in keep if r["noise"]]
    if noise:
        print(f"\n### Flagged as noise ({len(noise)}). Hints only: AI assistant prompts and repeated text hold a real question to keep.")
        for r in sorted(noise, key=lambda x: -x["impressions"]):
            print(f"{r['impressions']}|{r['position']}|{r['page'] or '-'}|{r['noise']}|{r['query'][:400]}")


if __name__ == "__main__":
    main()

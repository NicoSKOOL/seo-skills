"""Join the Search Console AI report with the normal Search results report, page by page.

Search Console counts AI clicks (AI Overviews + AI Mode) inside the normal totals.
So for every page:  regular = total - AI.  That way AI and regular are compared
like with like (the method Siege Media used in its 143-site study).

Inputs (both from the same date range, both the Pages table):
  --ai   Performance > Search generative AI > Export   (.zip, Pages.csv or .xlsx)
  --all  Performance > Search results > Export         (.zip, Pages.csv or .xlsx)

Writes WORKDIR/pages.json and prints a listing to read: site totals, then every
page with its guessed type, AI and regular numbers.

Usage:
  python prepare.py --ai AI_EXPORT --all SEARCH_EXPORT --out WORKDIR
"""
import argparse, csv, io, json, re, sys, zipfile
from pathlib import Path
from urllib.parse import urlparse

# Header words in English and Spanish (Search Console exports follow the UI language).
PAGE_COLS = ["top pages", "page", "pages", "url", "páginas principales", "página", "paginas principales", "pagina"]
CLICK_COLS = ["clicks", "clics", "clic"]
IMPR_COLS = ["impressions", "impresiones"]
POS_COLS = ["position", "posición", "posicion"]
PAGES_SHEET = ["pages", "páginas", "paginas"]


def num(v):
    s = str(v if v is not None else "").strip().replace(" ", "")
    if s in ("", "~", "-", "\u2014"):
        return 0.0
    s = s.rstrip("%")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", s):  # 1.234.567 (Spanish thousands)
        s = s.replace(".", "")
    s = s.replace(",", "") if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", s) else s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return 0.0


def col(header, names):
    for i, h in enumerate(header):
        if str(h or "").strip().lower() in names:
            return i
    return None


def table_from_rows(rows, source):
    rows = [r for r in rows if r and any(str(c or "").strip() for c in r)]
    if not rows:
        sys.exit(f"{source}: the Pages table is empty.")
    header = [str(h or "").strip() for h in rows[0]]
    p, c, i, pos = col(header, PAGE_COLS), col(header, CLICK_COLS), col(header, IMPR_COLS), col(header, POS_COLS)
    if p is None or c is None or i is None:
        sys.exit(f"{source}: this doesn't look like a Pages table. Columns found: {header}. "
                 "Export the Pages tab (not Queries, Countries or Dates).")
    out = {}
    for r in rows[1:]:
        url = str(r[p] or "").strip()
        if not url.startswith("http"):
            continue
        out[url] = {"clicks": num(r[c]), "impressions": num(r[i])}
    return out, pos is not None


def read_csv_text(text, source):
    return table_from_rows(list(csv.reader(io.StringIO(text.lstrip("﻿")))), source)


def read_xlsx(data, source):
    try:
        import openpyxl
    except ImportError:
        sys.exit("Reading .xlsx needs openpyxl: pip install openpyxl (or export as CSV instead).")
    wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    sheet = next((wb[n] for n in wb.sheetnames if n.strip().lower() in PAGES_SHEET), None)
    if sheet is None:
        sys.exit(f"{source}: no Pages sheet. Sheets found: {wb.sheetnames}")
    return table_from_rows([list(r) for r in sheet.iter_rows(values_only=True)], source)


def read_filters(text):
    rows = list(csv.reader(io.StringIO(text.lstrip("﻿"))))
    return {str(r[0]).strip(): str(r[1]).strip() for r in rows[1:] if len(r) >= 2}


def load(path: Path):
    """Return (pages dict, has_position, filters dict)."""
    name = path.name.lower()
    filters = {}
    if name.endswith(".zip"):
        z = zipfile.ZipFile(path)
        names = z.namelist()
        page_file = next((n for n in names if Path(n).stem.strip().lower() in PAGES_SHEET), None)
        if page_file is None:
            sys.exit(f"{path.name}: no Pages.csv inside. Files found: {names}")
        filt = next((n for n in names if Path(n).stem.strip().lower() in ("filters", "filtros")), None)
        if filt:
            filters = read_filters(z.read(filt).decode("utf-8", "replace"))
        pages, has_pos = read_csv_text(z.read(page_file).decode("utf-8", "replace"), path.name)
    elif name.endswith(".xlsx"):
        pages, has_pos = read_xlsx(path.read_bytes(), path.name)
    else:
        pages, has_pos = read_csv_text(path.read_text(encoding="utf-8", errors="replace"), path.name)
    return pages, has_pos, filters


# Page types, checked in order. The first match wins. English + Spanish slugs.
TYPES = [
    ("Support / account", r"/(login|log-in|signin|sign-in|account|my-account|support|help|soporte|ayuda|cuenta|activate|pay-bill|billing|refund|track-order)\b"),
    ("Tool / calculator", r"(calculator|calculadora|checker|generator|generador|estimator|estimador|/tools?/|/herramientas?/|simulador|cotizador|quote-tool)"),
    ("Template / download", r"(template|plantilla|download|descarga|checklist|/free-|-free-|gratis|pdf|worksheet|/resources?/)"),
    ("Giveaway", r"(giveaway|sweepstake|sorteo|concurso|contest)"),
    ("Comparison / best-of", r"(-vs-|/vs/|-versus-|/best-|-best-|/top-\d|-top-\d|alternatives?|compar|review|mejores|/los-\d+-|ranking)"),
    ("Definition", r"(what-is|what-are|que-es|qué-es|glossary|glosario|definition|definicion|meaning|significado)"),
    ("Location / service area", r"(/locations?/|/areas?/|/service-areas?/|/near-|-near-me|/ubicacion|/sucursal|/comunas?/|/ciudad)"),
    ("Product", r"(/products?/|/producto?s?/|/p/|/item/|/sku/)"),
    ("Category / listing", r"(/category/|/categories/|/categoria|/collections?/|/shop/|/tienda/|/catalog|/listings?/|/propiedades/|/tag/)"),
    ("Service", r"(/services?/|/servicios?/|/what-we-do|/solutions?/|/soluciones/)"),
    ("Blog / guide", r"(/blog/|/guides?/|/guia|/news/|/noticias/|/articles?/|/articulos?/|/post/|/how-to|/como-|/learn/|/insights/|/\d{4}/\d{2}/)"),
    ("Navigational", r"/(about|about-us|contact|contacto|nosotros|pricing|precios|team|equipo|careers)\b"),
]


def guess_type(url):
    path = urlparse(url).path.lower() or "/"
    if path in ("/", "") or re.fullmatch(r"/(en|es|[a-z]{2}(-[a-z]{2})?)/?", path):
        return "Homepage"
    for name, pat in TYPES:
        if re.search(pat, path):
            return name
    return "Other"


def pct(a, b):
    return round(100 * a / b, 2) if b else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ai", required=True, help="Search generative AI export, Pages table")
    ap.add_argument("--all", required=True, help="Search results export, Pages table, same dates")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    ai, ai_pos, ai_f = load(Path(a.ai))
    tot, tot_pos, tot_f = load(Path(a.all))

    warnings = []
    if ai_pos and not tot_pos:
        sys.exit("The --ai file has a Position column and the --all file doesn't. "
                 "The two files look swapped (the AI report has no position). Swap --ai and --all.")
    for k in set(ai_f) & set(tot_f):
        if "date" in k.lower() or "fecha" in k.lower():
            if ai_f[k] != tot_f[k]:
                warnings.append(f"Date ranges differ: AI '{ai_f[k]}' vs Search results '{tot_f[k]}'. "
                                "Re-export both with the same dates.")
    if len(tot) >= 1000 or len(ai) >= 1000:
        warnings.append("An export hit 1,000 pages, the Search Console export limit. "
                        "Pages past the top 1,000 are missing; the totals below cover the exported pages only.")

    pages = []
    missing = 0
    for url, x in ai.items():
        t = tot.get(url) or tot.get(url.rstrip("/")) or tot.get(url + "/")
        if t is None:
            missing += 1
            reg_c = reg_i = None
        else:
            reg_c = max(t["clicks"] - x["clicks"], 0)
            reg_i = max(t["impressions"] - x["impressions"], 0)
        pages.append({
            "url": url, "type": guess_type(url),
            "ai_clicks": x["clicks"], "ai_impressions": x["impressions"], "ai_ctr": pct(x["clicks"], x["impressions"]),
            "reg_clicks": reg_c, "reg_impressions": reg_i,
            "reg_ctr": pct(reg_c, reg_i) if reg_c is not None else None,
        })
    if missing:
        warnings.append(f"{missing} AI pages are not in the Search results export, so they have no regular numbers.")

    ai_c = sum(p["ai_clicks"] for p in pages)
    ai_i = sum(p["ai_impressions"] for p in pages)
    tot_c = sum(v["clicks"] for v in tot.values())
    tot_i = sum(v["impressions"] for v in tot.values())
    site = {
        "domain": urlparse(next(iter(ai), "https://site")).netloc.replace("www.", ""),
        "pages_ai": len(ai), "pages_all": len(tot),
        "ai_clicks": ai_c, "ai_impressions": ai_i, "ai_ctr": pct(ai_c, ai_i),
        "reg_clicks": max(tot_c - ai_c, 0), "reg_impressions": max(tot_i - ai_i, 0),
        "reg_ctr": pct(max(tot_c - ai_c, 0), max(tot_i - ai_i, 0)),
        "ai_share_clicks": pct(ai_c, tot_c), "ai_share_impressions": pct(ai_i, tot_i),
        "dates": ai_f.get("Date") or ai_f.get("Fecha") or tot_f.get("Date") or tot_f.get("Fecha") or "",
    }
    pages.sort(key=lambda p: -p["ai_impressions"])

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "pages.json").write_text(json.dumps({"site": site, "warnings": warnings, "pages": pages}, indent=1))

    print(f"Site: {site['domain']}   dates: {site['dates'] or 'not in export'}")
    print(f"AI:      {ai_c:,.0f} clicks / {ai_i:,.0f} impressions = {site['ai_ctr']}% CTR")
    print(f"Regular: {site['reg_clicks']:,.0f} clicks / {site['reg_impressions']:,.0f} impressions = {site['reg_ctr']}% CTR")
    print(f"AI share of Google clicks: {site['ai_share_clicks']}%   of impressions: {site['ai_share_impressions']}%")
    for w in warnings:
        print("WARNING:", w)
    print(f"\nWrote {out / 'pages.json'} ({len(pages)} pages with AI impressions)\n")
    print("ai_impr|ai_clicks|ai_ctr|reg_ctr|guessed type|url")
    for p in pages:
        print(f"{p['ai_impressions']:.0f}|{p['ai_clicks']:.0f}|{p['ai_ctr']}|{p['reg_ctr']}|{p['type']}|{p['url']}")


if __name__ == "__main__":
    main()

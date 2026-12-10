"""On-page crawl via direct HTTP fetch (free, full text for similarity analysis).

Reads a JSON list of URLs (or a sitemap URL) and emits a compact per-page
inventory plus the extracted main text (for duplicate detection downstream).

Usage:
  python crawl.py --urls urls.json --out pages.json
  python crawl.py --sitemap https://site.com/sitemap-0.xml --out pages.json
"""
import argparse
import json
import re
import sys

import requests
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
PHONE_RE = re.compile(r"(?:\+?61|0)[\s.\-]?[2-478](?:[\s.\-]?\d){8}")


def fetch(url):
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=20, allow_redirects=True)
        return r
    except Exception as e:
        return e


def text_of(soup):
    for t in soup(["script", "style", "noscript", "nav", "footer", "header"]):
        t.extract()
    main = soup.find("main") or soup.body or soup
    txt = re.sub(r"\s+", " ", main.get_text(" ", strip=True))
    return txt


def host_of(url):
    m = re.match(r"https?://([^/]+)", url)
    return (m.group(1) if m else "").replace("www.", "")


def analyze(url, host):
    r = fetch(url)
    if isinstance(r, Exception):
        return {"url": url, "error": str(r)[:160]}
    final = r.url
    rec = {
        "url": url,
        "final_url": final,
        "status": r.status_code,
        "redirected": (final.rstrip("/") != url.rstrip("/")),
    }
    if r.status_code != 200 or "html" not in r.headers.get("Content-Type", ""):
        return rec
    soup = BeautifulSoup(r.text, "html.parser")
    title = soup.title.string.strip() if soup.title and soup.title.string else None
    md = soup.find("meta", attrs={"name": "description"})
    canon = soup.find("link", attrs={"rel": "canonical"})
    robots = soup.find("meta", attrs={"name": "robots"})
    h1s = [h.get_text(strip=True) for h in soup.find_all("h1")]
    h2s = [h.get_text(strip=True) for h in soup.find_all("h2")]
    body_text = text_of(BeautifulSoup(r.text, "html.parser"))
    # schema
    schema_types = []
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            data = json.loads(s.string or "{}")
            for node in (data if isinstance(data, list) else [data]):
                t = node.get("@type") if isinstance(node, dict) else None
                if t:
                    schema_types.extend(t if isinstance(t, list) else [t])
        except Exception:
            pass
    # internal links
    internal = set()
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith("/") or host in href:
            path = re.sub(r"https?://[^/]+", "", href).split("#")[0].split("?")[0]
            if path.startswith("/"):
                internal.add(path.rstrip("/") or "/")
    # NAP signals
    tel_links = [a["href"].replace("tel:", "") for a in soup.find_all("a", href=True) if a["href"].startswith("tel:")]
    phones = list(set(PHONE_RE.findall(body_text)))
    rec.update({
        "title": title,
        "title_len": len(title) if title else 0,
        "meta_desc": md["content"].strip() if md and md.get("content") else None,
        "meta_desc_len": len(md["content"]) if md and md.get("content") else 0,
        "h1": h1s,
        "h1_count": len(h1s),
        "h2": h2s[:12],
        "canonical": canon["href"] if canon and canon.get("href") else None,
        "meta_robots": robots["content"] if robots and robots.get("content") else None,
        "word_count": len(body_text.split()),
        "schema_types": sorted(set(schema_types)),
        "internal_links_count": len(internal),
        "internal_links": sorted(internal),
        "tel_links": tel_links,
        "phones_in_text": phones,
        "text": body_text,
    })
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--urls")
    ap.add_argument("--sitemap")
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    if args.sitemap:
        xml = requests.get(args.sitemap, headers={"User-Agent": UA}, timeout=20).text
        urls = re.findall(r"<loc>(.*?)</loc>", xml)
    else:
        urls = json.load(open(args.urls))
    if args.limit:
        urls = urls[: args.limit]

    host = host_of(urls[0]) if urls else ""
    pages = []
    for i, u in enumerate(urls, 1):
        pages.append(analyze(u, host))
        print(f"  [{i}/{len(urls)}] {u}", file=sys.stderr)
    json.dump({"pages": pages}, open(args.out, "w"), ensure_ascii=False)
    ok = sum(1 for p in pages if p.get("status") == 200)
    print(f"crawled {len(pages)} pages, {ok} ok -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()

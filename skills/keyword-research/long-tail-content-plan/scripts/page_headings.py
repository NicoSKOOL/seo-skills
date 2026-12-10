"""Print the H1-H3 headings and word count of pages, to see what each page already answers.

Usage:
  python page_headings.py URL [URL ...]
  python page_headings.py --site example.com [--limit 80]      # finds the sitemap via robots.txt
  python page_headings.py --sitemap https://example.com/sitemap.xml
"""
import argparse, html, json, re, sys, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (compatible; long-tail-content-plan)"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def sitemap_urls(url, limit):
    urls, todo = [], [url]
    while todo and len(urls) < limit:
        xml = get(todo.pop(0))
        locs = re.findall(r"<loc>\s*(.*?)\s*</loc>", xml)
        if "<sitemapindex" in xml:
            todo += locs
        else:
            urls += locs
    return urls[:limit]


def find_sitemaps(domain):
    base = domain if domain.startswith("http") else f"https://{domain}"
    base = base.rstrip("/")
    found = []
    try:
        found = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", get(base + "/robots.txt"))
    except Exception:
        pass
    for path in ("/sitemap.xml", "/sitemap_index.xml", "/sitemap-index.xml", "/wp-sitemap.xml"):
        if found:
            break
        try:
            if "<loc>" in get(base + path):
                found = [base + path]
        except Exception:
            pass
    return found


def faq_questions(s):
    qs = []
    for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', s, re.S | re.I):
        try:
            data = json.loads(block)
        except Exception:
            continue
        stack = [data]
        while stack:
            d = stack.pop()
            if isinstance(d, list):
                stack += d
            elif isinstance(d, dict):
                if d.get("@type") == "Question" and d.get("name"):
                    qs.append(d["name"])
                stack += [v for v in d.values() if isinstance(v, (dict, list))]
    for tag in ("summary", "button", "dt"):
        for t in re.findall(rf"<{tag}[^>]*>(.*?)</{tag}>", s, re.S | re.I):
            t = html.unescape(re.sub(r"<[^>]+>", "", t)).strip()
            if t.endswith("?") and 3 < len(t) < 200:
                qs.append(t)
    return list(dict.fromkeys(q.strip() for q in qs))


def headings(url):
    s = get(url)
    body = re.sub(r"<(script|style|nav|footer)[^>]*>.*?</\1>", " ", s, flags=re.S | re.I)
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    hs = []
    for tag, text in re.findall(r"<(h[1-3])[^>]*>(.*?)</\1>", body, re.S | re.I):
        t = html.unescape(re.sub(r"<[^>]+>", "", text)).strip()
        if t:
            hs.append(f"  {tag.lower()} {t[:120]}")
    hs += [f"  faq {q[:120]}" for q in faq_questions(s)]
    return words, hs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--sitemap")
    ap.add_argument("--site", help="domain; finds the sitemap through robots.txt")
    ap.add_argument("--limit", type=int, default=80)
    a = ap.parse_args()
    maps = [a.sitemap] if a.sitemap else (find_sitemaps(a.site) if a.site else [])
    if a.site and not maps:
        sys.exit(f"No sitemap found for {a.site} (checked robots.txt and common paths). Pass page URLs instead.")
    urls = list(a.urls)
    for sm in maps:
        try:
            urls += sitemap_urls(sm, a.limit - len(urls))
        except Exception as e:
            print(f"Could not read sitemap {sm}: {e}", file=sys.stderr)
    if not urls:
        sys.exit("Give URLs, --site or --sitemap.")
    for u in urls:
        try:
            words, hs = headings(u)
            print(f"=== {u}  (~{words} words)")
            print("\n".join(hs) if hs else "  (no headings found)")
        except Exception as e:
            print(f"=== {u}  FAILED: {e}")


if __name__ == "__main__":
    main()

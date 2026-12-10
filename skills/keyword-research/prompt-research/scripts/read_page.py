#!/usr/bin/env python3
"""Read a service page: title, meta description, headings, prices, phone numbers,
FAQ questions and the main text, so Claude can check what the page already answers.

Usage: python read_page.py --url https://example.com/water-heater-repair/ --out prompt-research/example-com
"""
import argparse, json, re, sys, urllib.request
from html.parser import HTMLParser
from pathlib import Path

SKIP = {"script", "style", "noscript", "svg", "nav", "footer", "header", "form", "iframe"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.skip = 0; self.tag = []; self.title = ""; self.meta = ""
        self.heads = []; self.text = []; self.cur_h = None
    def handle_starttag(self, t, attrs):
        a = dict(attrs)
        if t == "meta" and (a.get("name") or "").lower() == "description":
            self.meta = a.get("content") or ""
        if t in SKIP: self.skip += 1
        self.tag.append(t)
        if t in ("h1", "h2", "h3", "h4") and not self.skip: self.cur_h = [t, ""]
    def handle_endtag(self, t):
        if t in SKIP and self.skip: self.skip -= 1
        if self.cur_h and t == self.cur_h[0]:
            if self.cur_h[1].strip(): self.heads.append((self.cur_h[0], " ".join(self.cur_h[1].split())))
            self.cur_h = None
        if self.tag: self.tag.pop()
    def handle_data(self, d):
        if self.tag and self.tag[-1] == "title": self.title += d
        if self.skip: return
        if self.cur_h is not None: self.cur_h[1] += d
        s = " ".join(d.split())
        if s: self.text.append(s)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--url", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    req = urllib.request.Request(a.url, headers={"User-Agent": "Mozilla/5.0 (prompt-research skill)"})
    try:
        html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
    except Exception as e:
        sys.exit(f"ERROR: could not fetch {a.url}: {e}. Paste the page text instead.")
    p = P(); p.feed(html)
    text = " ".join(p.text)
    prices = sorted(set(re.findall(r"\$\s?\d[\d,]*(?:\.\d{2})?(?:\s?(?:-|to)\s?\$?\d[\d,]*)?", text)))
    phones = sorted(set(re.findall(r"\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}", text)))
    faqs = [h for _, h in p.heads if h.endswith("?")]
    years = sorted(set(re.findall(r"\b20[2-3]\d\b", text)))
    words = len(text.split())
    data = {"url": a.url, "title": p.title.strip(), "meta_description": p.meta, "headings": p.heads,
            "prices_found": prices, "phones_found": phones, "faq_questions": faqs, "years_mentioned": years,
            "word_count": words, "text": " ".join(text.split()[:6000])}
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    (out / "page.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    print(f"TITLE: {data['title']}\nMETA: {p.meta}\nWORDS: {words}\nPRICES: {prices or 'none'}\nPHONES: {phones or 'none'}\nYEARS: {years or 'none'}")
    print("HEADINGS:"); [print(f"  {t}: {h}") for t, h in p.heads]
    print(f"\nSaved {out/'page.json'} (full text is in it, read it before judging what the page covers)")


if __name__ == "__main__":
    main()

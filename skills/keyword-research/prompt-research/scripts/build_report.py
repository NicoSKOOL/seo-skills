#!/usr/bin/env python3
"""Build report.html from questions.json, page.json and the plan.json Claude writes.

Usage: python build_report.py --dir prompt-research/example-com
"""
import argparse, html, json, sys
from pathlib import Path

E = lambda s: html.escape(str(s if s is not None else ""))
CSS = """body{margin:0;font:16px/1.55 -apple-system,'Helvetica Neue',Arial,sans-serif;color:#0B1A33;background:#fff}
.w{max-width:1100px;margin:0 auto;padding:32px 20px}h1{font-size:34px;line-height:1.1;margin:0 0 6px}h2{font-size:24px;margin:34px 0 10px}
p{color:#4F6386;max-width:72ch}.stats{display:flex;flex-wrap:wrap;gap:12px;margin:18px 0}.st{background:#E6F0FF;border-radius:14px;padding:12px 16px;min-width:150px}
.st b{display:block;font-size:26px;color:#2E5EAA}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:8px 10px;border-bottom:1px solid #D7E2F2;vertical-align:top}
th{background:#F5F8FD}td.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}.scroll{overflow-x:auto}
.tag{border-radius:99px;padding:2px 9px;font-size:12px;font-weight:700;white-space:nowrap}.covered{background:#DCF5E6;color:#0E6B3A}.partial{background:#FFF1D6;color:#8A5A00}.missing{background:#FDE2E2;color:#A0201F}
.card{border:1px solid #D7E2F2;border-radius:16px;padding:14px 18px;margin:10px 0}.card h3{margin:0 0 6px;font-size:18px}.fill{background:#FFF1D6;border-radius:4px;padding:0 4px}
small{color:#7D90B0}"""


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", required=True); a = ap.parse_args()
    d = Path(a.dir)
    try:
        q = json.loads((d / "questions.json").read_text()); pg = json.loads((d / "page.json").read_text())
        plan = json.loads((d / "plan.json").read_text())
    except FileNotFoundError as e:
        sys.exit(f"ERROR: missing {e.filename}. Run fetch_questions.py, read_page.py and write plan.json first.")
    qs = q["questions"]
    kept = {(x.get("q") or "").strip().lower() for x in plan.get("questions", [])}
    top = [x for x in qs if x["question"].strip().lower() in kept] or qs[:15]
    gap = [x for x in top if (x.get("google_volume") or 0) <= 20]
    st = plan.get("questions", [])
    miss = sum(1 for x in st if x.get("status") == "missing"); part = sum(1 for x in st if x.get("status") == "partial")
    def gv(x):
        if x.get("google_volume") is not None: return f'{x["google_volume"]:,}'
        return "too long" if "too many" in x.get("google_note", "") else "no data"
    rows = "".join(f'<tr><td>{E(x["question"])}</td><td class="n"><b>{(x["ai_volume"] or 0):,}</b></td><td class="n">{gv(x)}</td><td>{E(", ".join(dict.fromkeys(c["domain"] for c in x["cited"][:4])))}</td></tr>' for x in top)
    srows = "".join(f'<tr><td>{E(x.get("q"))}</td><td><span class="tag {E(x.get("status"))}">{E(x.get("status"))}</span></td><td>{E(x.get("where"))}</td><td>{E(x.get("action"))}</td></tr>' for x in st)
    facts = "".join(f'<tr><td><b>{E(f.get("fact"))}</b></td><td>{"Yes" if f.get("on_page") else "<span class=\'tag missing\'>Missing</span>"}</td><td>{E(f.get("why"))}</td><td>{('<span class="fill">'+E(f.get("fill_in"))+'</span>') if not f.get("on_page") else E(f.get("fill_in"))}</td></tr>' for f in plan.get("facts", []))
    secs = "".join(f'<div class="card"><h3>{E(s.get("h2"))}</h3><p>{E(s.get("notes"))}</p><small>Answers: {E("; ".join(s.get("covers", [])))}</small></div>' for s in plan.get("add_sections", []))
    fill = lambda t: E(t).replace("[FILL:", '<span class="fill">[FILL:').replace("]", "]</span>")
    faq = "".join(f'<div class="card"><h3>{E(f.get("q"))}</h3><p>{fill(f.get("a"))}</p></div>' for f in plan.get("faq", []))
    out = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prompt research: {E(plan.get('service', q['keyword']))}</title><style>{CSS}</style></head><body><div class="w">
<h1>What people ask ChatGPT about {E(plan.get('service', q['keyword']))}, and what this page is missing</h1>
<p>{E(plan.get('summary', ''))}</p><p><small>Page: {E(pg['url'])}. Questions from ChatGPT, {E(q['location'])}. AI volumes are DataForSEO estimates per month.</small></p>
<div class="stats"><div class="st"><b>{(q.get('total_questions') or 0):,}</b>questions found</div><div class="st"><b>{len(gap)} of {len(top)}</b>of these questions Google barely sees (20/mo or less, or no data)</div>
<div class="st"><b>{miss}</b>missing on the page</div><div class="st"><b>{part}</b>only partly answered</div></div>
<h2>The questions for this page: ChatGPT vs Google</h2><div class="scroll"><table><tr><th>Question</th><th>ChatGPT /mo</th><th>Google /mo</th><th>ChatGPT cites</th></tr>{rows}</table></div>
<h2>Facts ChatGPT looks for (from its background searches)</h2><p>Put these on the page with your real numbers. Nothing here is filled in for you.</p>
<div class="scroll"><table><tr><th>Fact</th><th>On the page?</th><th>Why</th><th>You fill in</th></tr>{facts}</table></div>
<h2>Is each question answered on the page?</h2><div class="scroll"><table><tr><th>Question</th><th>Status</th><th>Where</th><th>What to do</th></tr>{srows}</table></div>
<h2>Sections to add</h2>{secs}<h2>FAQ to add (draft answers)</h2><p>Replace every highlighted [FILL: ...] with your own numbers before publishing.</p>{faq}
</div></body></html>"""
    (d / "report.html").write_text(out)
    print(f"Saved {d/'report.html'}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Shared transport + helpers for the keyword-language skill."""
import os, json, base64, subprocess, re, sys

def _creds():
    """Credentials from the environment, falling back to credentials.json next to the skill.

    Two ways to supply them, pick whichever suits you:
      1. export DATAFORSEO_USERNAME / DATAFORSEO_PASSWORD / ZERNIO_API_KEY
      2. a credentials.json beside this skill folder:
         {"DATAFORSEO_USERNAME": "...", "DATAFORSEO_PASSWORD": "...", "ZERNIO_API_KEY": "..."}
    """
    c = {}
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(here, "credentials.json")
    if os.path.exists(path):
        try:
            c = json.load(open(path))
        except Exception as e:
            sys.exit(f"credentials.json exists but is not valid JSON: {e}")
    for k in ("DATAFORSEO_USERNAME", "DATAFORSEO_PASSWORD", "ZERNIO_API_KEY"):
        if os.environ.get(k):
            c[k] = os.environ[k]
    if not c.get("DATAFORSEO_USERNAME") or not c.get("DATAFORSEO_PASSWORD"):
        sys.exit(
            "No DataForSEO credentials found.\n\n"
            "Either export them:\n"
            '  export DATAFORSEO_USERNAME="you@example.com"\n'
            '  export DATAFORSEO_PASSWORD="your-password"\n\n'
            f"or create {path} with:\n"
            '  {"DATAFORSEO_USERNAME": "you@example.com", "DATAFORSEO_PASSWORD": "your-password"}\n\n'
            "Sign up at https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f (pay as you go, a full run is ~$0.59).\n"
            "Note: these scripts are the Claude Code path. If you are running this in the Claude\n"
            "desktop app with the DataForSEO connector, you do not need them: Claude follows the\n"
            "instructions in SKILL.md and calls the connector directly.")
    return c


_C = _creds()
ZK = _C.get("ZERNIO_API_KEY", "")
DFS = base64.b64encode(
    f"{_C['DATAFORSEO_USERNAME']}:{_C['DATAFORSEO_PASSWORD']}".encode()).decode()
COST = []


def curl(url, headers, payload=None, timeout=180):
    cmd = ["curl", "-sS", "--max-time", str(timeout), url]
    for k, v in headers.items():
        cmd += ["-H", f"{k}: {v}"]
    if payload is not None:
        cmd += ["-X", "POST", "--data-binary", json.dumps(payload)]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip()[:200])
    return json.loads(out.stdout)


def dfs(path, payload=None):
    r = curl("https://api.dataforseo.com" + path,
             {"Authorization": f"Basic {DFS}", "Content-Type": "application/json"}, payload)
    if r.get("cost"):
        COST.append(r["cost"])
    return r


def reddit_search(account_id, q, subreddit=None, limit=50):
    """sort=relevance ONLY. sort=comments sorts globally and returns off-topic megathreads."""
    import urllib.parse
    p = {"accountId": account_id, "q": q, "sort": "relevance", "limit": limit}
    if subreddit:
        p["subreddit"] = subreddit
        p["restrict_sr"] = "1"
    return curl("https://zernio.com/api/v1/reddit/search?" + urllib.parse.urlencode(p),
                {"Authorization": f"Bearer {ZK}"})


def reddit_account():
    d = curl("https://zernio.com/api/v1/accounts?page=1&limit=50",
             {"Authorization": f"Bearer {ZK}"})
    for a in d.get("accounts", []):
        if a.get("platform") == "reddit":
            return a.get("_id") or a.get("id")
    return None


def clean_kw(k):
    """Google Ads rejects punctuation and >10 words. One bad key fails the whole batch."""
    s = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ']", " ", k.lower())).strip()
    return s[:78]


def queryable(k):
    return len(clean_kw(k).split()) <= 10


def volumes(keywords, country="United States"):
    """Returns (google, ai). Skips over-length keys rather than nulling the batch."""
    gv, av = {}, {}
    ok = [k for k in keywords if queryable(k)]
    for i in range(0, len(ok), 20):
        ch = [clean_kw(k) for k in ok[i:i + 20]]
        g = dfs("/v3/keywords_data/google_ads/search_volume/live",
                [{"keywords": ch, "location_name": country, "language_code": "en"}])
        if g["tasks"][0]["status_code"] == 20000:
            for it in (g["tasks"][0].get("result") or []):
                gv[it["keyword"]] = it.get("search_volume") or 0
        else:
            print("   google batch failed:", g["tasks"][0]["status_message"][:70])
    for i in range(0, len(keywords), 40):
        ch = [clean_kw(k) for k in keywords[i:i + 40]]
        a = dfs("/v3/ai_optimization/ai_keyword_data/keywords_search_volume/live",
                [{"keywords": ch, "location_name": country, "language_code": "en"}])
        for it in ((a["tasks"][0].get("result") or [{}])[0].get("items") or []):
            av[it["keyword"]] = it.get("ai_search_volume") or 0
    return gv, av


def load(path):
    cfg = json.load(open(path))
    cfg["_dir"] = os.path.dirname(os.path.abspath(path))
    return cfg


def out(cfg, name):
    return os.path.join(cfg["_dir"], name)


def reddit_via_serp(query, location_name, depth=50):
    """Fallback when Zernio has no connected Reddit account.

    Works everywhere and needs no extra signup, but Google does not expose comment
    counts, so the demand signal degrades from 'comments on the thread' to 'number of
    distinct threads Google surfaces'. Weaker, and the report must say so.
    """
    r = dfs("/v3/serp/google/organic/live/advanced",
            [{"keyword": f"site:reddit.com {query}", "location_name": location_name,
              "language_code": "en", "depth": depth}])
    out_rows = []
    for i in ((r["tasks"][0].get("result") or [{}])[0].get("items") or []):
        if i["type"] != "organic":
            continue
        url = i.get("url") or ""
        m = re.search(r"reddit\.com/r/([^/]+)/comments/([a-z0-9]+)", url)
        if not m:
            continue
        title = re.sub(r"\s*\.\.\.$", "", (i.get("title") or "").split(" : ")[0]).strip()
        out_rows.append({"title": title, "subreddit": m.group(1), "id": m.group(2),
                         "permalink": url, "selftext": (i.get("description") or "")[:600],
                         "numComments": 0, "score": 0})
    return out_rows

#!/usr/bin/env python3
"""Title performance table for your own channel, from the YouTube Analytics + Data APIs (OAuth).

    python scripts/title_performance.py --token path/to/token.json --out data/ [--days 365]

The token is an authorized-user OAuth file with the scopes youtube.readonly and
yt-analytics.readonly (any Google OAuth desktop flow produces one).

Writes <out>/title_performance.json and <out>/title_performance.md (long-form only, >= 3 min),
each video with views, x-median, avg % viewed and duration. Refresh monthly; the video-flow
skill reads the .md instead of re-pulling the API. CTR is NOT available from this API.

Needs: pip install google-api-python-client google-auth
"""
import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path
from statistics import median

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build


def secs(iso):
    h, m, s = (int(x) if x else 0 for x in re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso).groups())
    return h * 3600 + m * 60 + s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--token", required=True, help="OAuth authorized-user token.json")
    ap.add_argument("--out", default="data", help="output folder")
    ap.add_argument("--days", type=int, default=365)
    a = ap.parse_args()
    token, out_dir = Path(a.token), Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    c = Credentials.from_authorized_user_file(str(token))
    if not c.valid:
        c.refresh(Request()); token.write_text(c.to_json())
    yta = build("youtubeAnalytics", "v2", credentials=c)
    yt = build("youtube", "v3", credentials=c)
    end = date.today(); start = end - timedelta(days=a.days)
    rep = yta.reports().query(ids="channel==MINE", startDate=str(start), endDate=str(end),
                              metrics="views,averageViewPercentage,averageViewDuration",
                              dimensions="video", sort="-views", maxResults=200).execute()
    rows = {r[0]: r[1:] for r in rep.get("rows", [])}
    vids, ids = [], list(rows)
    for i in range(0, len(ids), 50):
        res = yt.videos().list(part="snippet,contentDetails,statistics", id=",".join(ids[i:i + 50])).execute()
        for v in res["items"]:
            dur = secs(v["contentDetails"]["duration"])
            pub = v["snippet"]["publishedAt"][:10]
            if dur < 180 or pub < str(start):
                continue
            views, pct, avd = rows[v["id"]]
            vids.append(dict(id=v["id"], title=v["snippet"]["title"], published=pub, minutes=round(dur / 60, 1),
                             views=int(v["statistics"].get("viewCount", views)), avg_pct=round(pct, 1)))
    med = median(x["views"] for x in vids) if vids else 0
    for x in vids:
        x["x_median"] = round(x["views"] / med, 2) if med else 0
    vids.sort(key=lambda x: -x["views"])
    out = dict(generated=str(end), window_days=a.days, long_form_videos=len(vids), median_views=med, videos=vids)
    (out_dir / "title_performance.json").write_text(json.dumps(out, indent=2))
    lines = [f"# Title performance (long-form, published in the last {a.days} days)",
             f"Generated {end}. {len(vids)} videos. Median {med:,.0f} views. CTR is not available from the API.", "",
             "| Views | x median | Avg % viewed | Min | Published | Title |", "|---|---|---|---|---|---|"]
    lines += [f"| {x['views']:,} | {x['x_median']} | {x['avg_pct']} | {x['minutes']} | {x['published']} | {x['title']} |" for x in vids]
    (out_dir / "title_performance.md").write_text("\n".join(lines) + "\n")
    print(f"{len(vids)} videos, median {med:,.0f}. Top: {vids[0]['title']} ({vids[0]['views']:,})" if vids else "no videos")


if __name__ == "__main__":
    main()

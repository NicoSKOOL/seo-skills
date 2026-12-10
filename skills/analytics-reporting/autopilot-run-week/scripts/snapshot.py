#!/usr/bin/env python3
"""Save dated data snapshots and compare them.

The Analyst writes data/incoming/gsc_pages.json and data/incoming/gsc_queries.json.
This script files them as data/YYYY-MM-DD-<kind>.json and compares the latest two.

CLI: python3 snapshot.py ingest|droppers|summary <site_dir>
Prints JSON.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

DATED = re.compile(r"^(\d{4}-\d{2}-\d{2})-(.+)\.json$")


NUMBER_FIELDS = ("clicks", "impressions", "position")


def _num(value):
    """A number, or None when the value is missing or cannot be read as one."""
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        try:
            return float(value.replace(",", "").strip())
        except ValueError:
            return None
    return None


def _load(path):
    try:
        rows = json.loads(Path(path).read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError, OSError):
        return None
    return rows if isinstance(rows, list) else None


def _rows(rows):
    """Only the rows that are objects. Older files may hold anything."""
    return [row for row in rows or [] if isinstance(row, dict)]


def clean_rows(rows):
    """Check an incoming file. Returns (rows with real numbers, None) or (None, why not)."""
    if not isinstance(rows, list):
        return None, "it is not a list of rows"
    if not rows:
        return None, "it is empty. An empty pull is usually a connection problem, so it was not saved"
    cleaned = []
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            return None, f"row {index} is not an object with named fields"
        fixed = dict(row)
        for field in NUMBER_FIELDS:
            if row.get(field) is None:
                continue
            number = _num(row[field])
            if number is None:
                return None, f"row {index} has {field} = {row[field]!r}, which is not a number"
            fixed[field] = int(number) if field != "position" and float(number).is_integer() else number
        cleaned.append(fixed)
    return cleaned, None


def ingest_report(site_dir, today):
    """File every readable incoming file. Returns (saved paths, problems)."""
    data = Path(site_dir) / "data"
    saved, problems = [], []
    for src in sorted((data / "incoming").glob("*.json")):
        rows, why = clean_rows(_load(src)) if _load(src) is not None else (None, "it is not valid JSON")
        if rows is None:
            problems.append(f"{src.name} was left in data/incoming: {why}.")
            continue
        dest = data / f"{today.isoformat()}-{src.stem}.json"
        dest.write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
        src.unlink()
        saved.append(dest)
    return saved, problems


def ingest(site_dir, today):
    return ingest_report(site_dir, today)[0]


def dated_files(site_dir, kind):
    found = []
    for path in (Path(site_dir) / "data").glob(f"*-{kind}.json"):
        match = DATED.match(path.name)
        if match and match.group(2) == kind:
            found.append((match.group(1), path))
    return sorted(found)


def latest_two(site_dir, kind):
    files = dated_files(site_dir, kind)
    if not files:
        return (None, None)
    curr = _load(files[-1][1])
    prev = _load(files[-2][1]) if len(files) > 1 else None
    return (prev, curr)


def _key(value, key):
    if not isinstance(value, str) or not value.strip():
        return None
    value = value.strip()
    if key == "page" and "://" in value:
        return urlsplit(value).path or "/"
    return value


def _clicks_by_key(rows, key):
    totals = {}
    for row in _rows(rows):
        name = _key(row.get(key), key)
        if name is not None:
            totals[name] = totals.get(name, 0) + (_num(row.get("clicks")) or 0)
    return totals


def pull_looks_broken(prev, curr, key):
    """True when the new pull looks like a broken connection, not a real fall:
    the site had at least five pages with clicks, and now either more than half
    of them are gone from the data or total clicks are under half."""
    before = {k: v for k, v in _clicks_by_key(prev, key).items() if v > 0}
    if len(before) < 5:
        return False
    now = _clicks_by_key(curr, key)
    missing = sum(1 for name in before if name not in now)
    return missing > len(before) / 2 or sum(now.values()) < sum(before.values()) / 2


def droppers(prev, curr, key, min_abs=10, min_pct=0.30):
    if prev is None or curr is None or pull_looks_broken(prev, curr, key):
        return []
    now = _clicks_by_key(curr, key)
    out = []
    for name, before in _clicks_by_key(prev, key).items():
        after = now.get(name, 0)
        drop = before - after
        if before > 0 and drop >= min_abs and drop / before >= min_pct:
            out.append({"key": name, "prev": before, "curr": after,
                        "change_pct": round(-100 * drop / before)})
    return sorted(out, key=lambda d: d["curr"] - d["prev"])


def _totals(rows):
    rows = _rows(rows)
    return {
        "clicks": sum(_num(r.get("clicks")) or 0 for r in rows),
        "impressions": sum(_num(r.get("impressions")) or 0 for r in rows),
        "top10": sum(1 for r in rows if _num(r.get("position")) is not None and _num(r.get("position")) <= 10),
    }


def summary(site_dir):
    files = dated_files(site_dir, "gsc_queries")
    prev, curr = latest_two(site_dir, "gsc_queries")
    if curr is None:
        return {"clicks": 0, "impressions": 0, "top10": 0, "prev": None, "date": None}
    out = _totals(curr)
    out["prev"] = _totals(prev) if prev is not None else None
    out["date"] = files[-1][0]
    return out


def main(argv):
    if len(argv) != 2 or argv[0] not in ("ingest", "droppers", "summary"):
        print(__doc__)
        return 2
    command, site = argv
    if not (Path(site) / "state.json").is_file():
        print(f"Stopped: {site} is not a site folder (no state.json).", file=sys.stderr)
        return 1
    if command == "ingest":
        saved, problems = ingest_report(site, date.today())
        print(json.dumps({"saved": [str(p) for p in saved], "problems": problems}, indent=2))
    elif command == "droppers":
        prev, curr = latest_two(site, "gsc_pages")
        if prev is not None and curr is not None and pull_looks_broken(prev, curr, "page"):
            print("Warning: this pull is missing most of last time's pages or clicks. That usually means a "
                  "connection problem, so no page is reported as dropping. Check the data pull.", file=sys.stderr)
        print(json.dumps(droppers(prev, curr, "page"), indent=2))
    else:
        print(json.dumps(summary(site), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

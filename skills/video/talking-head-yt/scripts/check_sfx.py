#!/usr/bin/env python3
"""Report sound-effect policy and budget findings in a generated HyperFrames index."""

import argparse
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import math
from pathlib import Path, PurePosixPath
import re
from urllib.parse import unquote, urlsplit


POLICY_PATH = Path(__file__).resolve().parents[1] / "references" / "sfx-policy.md"
BASS_IMPACTS = {
    "634d5eda5eb7b501aca98393a64f3815eccf24157cd1d95df55aaec1b5000bd7",
    "fb832995477784f44ba8533359d20caf706195b52117ecc2a33b3e1307b",
}


class Composition(HTMLParser):
    def __init__(self):
        super().__init__()
        self.duration = None
        self.audio = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if self.duration is None and "data-composition-id" in attrs:
            self.duration = float(attrs["data-duration"])
            if not math.isfinite(self.duration) or self.duration <= 0:
                raise ValueError("Root composition duration must be positive and finite.")
        if tag == "audio" and "src" in attrs:
            self.audio.append(attrs)


def check(index):
    policy = dict(re.findall(r"^\| `([^`]+)` \| (ALLOWED|BANNED) \|", POLICY_PATH.read_text(), re.M))
    composition = Composition()
    composition.feed(index.read_text())
    if composition.duration is None:
        raise ValueError("No root composition duration found.")

    cues, violations = [], []
    checked_sources = {}
    for attrs in composition.audio:
        source = urlsplit(attrs["src"])
        path = PurePosixPath(unquote(source.path))
        name = path.name.lower()
        is_effect = "sfx" in path.parts or name in policy or attrs.get("id", "").startswith("sfx-")
        if not is_effect:
            continue
        start = float(attrs["data-start"])
        if not math.isfinite(start):
            raise ValueError(f"Invalid start time for {path}")
        cues.append((start, name))
        if path not in checked_sources:
            candidate = index.parent / path
            checked_sources[path] = (
                not (source.scheme or source.netloc or path.is_absolute())
                and candidate.is_file() and sha256(candidate.read_bytes()).hexdigest() in BASS_IMPACTS
            )
        if policy.get(name) == "BANNED" or "sfx_banned" in path.parts or checked_sources[path]:
            violations.append(f"{start:.2f}s BANNED {path}")
        elif policy.get(name) != "ALLOWED":
            violations.append(f"{start:.2f}s UNLISTED {path}")

    cues.sort()
    starts = [start for start, _ in cues]
    left = peak = 0
    for right, start in enumerate(starts):
        while start - starts[left] >= 60:
            left += 1
        peak = max(peak, right - left + 1)
    tightest = min((b - a for a, b in zip(starts, starts[1:])), default=None)
    print(f"{len(cues)} cues in {composition.duration:.2f}s "
          f"({60 * len(cues) / composition.duration:.2f}/min), "
          f"peak {peak} in 60s (suggested max 10)")
    for name, count in sorted(Counter(name for _, name in cues).items()):
        print(f"  {count:3} {name}")
    if peak > 10:
        print("WARNING: Rolling 60s effect budget exceeded.")
    if tightest is not None and tightest < 2:
        close_pairs = sum(b - a < 2 for a, b in zip(starts, starts[1:]))
        print(f"WARNING: {close_pairs} gaps under 2s (shortest {tightest:.2f}s).")
    for violation in violations:
        print(violation)
    return bool(violations)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path, help="HyperFrames index.html or its directory")
    index = parser.parse_args().index
    if index.is_dir():
        index /= "index.html"
    try:
        return check(index)
    except (KeyError, OSError, ValueError) as error:
        parser.exit(1, f"check_sfx: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())

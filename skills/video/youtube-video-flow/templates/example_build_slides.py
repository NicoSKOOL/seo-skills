#!/usr/bin/env python3
"""Example deck: copy to projects/<slug>/build_slides.py, fix the path, replace the content.

Every slide maps to a beat of the dry-run transcript; note= holds the line said over it.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "deck"))   # <path to this skill>/deck
from deck import *

d = Deck("Example Video: Slides")

d.add(title_slide("Three fixes that doubled my clicks", eyebrow="IN THIS VIDEO", sub="Free checklist included"),
      dark=True, note="Here are the three fixes, and you can grab the checklist free, link in the description.")

d.add(top("The problem") + head("Before", "Most pages lose the click in the <em>first screen</em>")
      + canvas(checks([(1, "No clear promise above the fold", "Visitors leave in 3 seconds"),
                       (2, "Generic title tag", "Looks like every other result"),
                       (3, "No proof", "Nothing says why trust you")], "bad")),
      note="Most pages lose the click before anyone scrolls.")

d.add(top("Result") + centered(bignum("2x", "clicks after the three fixes")),
      note="After these three changes, clicks doubled.")

d.add(top("The fixes") + head("How", "Three changes, ten minutes")
      + canvas(steps([("Promise", "Say the outcome in the first line"),
                      ("Title", "Lead with the number"),
                      ("Proof", "One real screenshot above the fold")])),
      note="Here's exactly what I changed.")

d.build(Path(__file__).parent / "slides.html")

#!/usr/bin/env python3
"""Redraw every picture in the README except the live skyline, which .github/scripts/profile_stats.py draws each day.

    pip install -r art/requirements.txt
    python3 art/build.py                  # writes assets/*.svg
    python3 art/build.py --check          # says which files are not what the code draws today
"""
import sys
from pathlib import Path

import atlas
import avatar
import driver
import end
import hero
import plates
import posters
import spec

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"


def scenes():
    yield ASSETS / "hero.svg", hero.build()
    yield ASSETS / "driver.svg", driver.build()
    yield ASSETS / "poster-caro.svg", posters.caro()
    yield ASSETS / "poster-sorinflow.svg", posters.sorin()
    yield ASSETS / "spec.svg", spec.build()
    yield ASSETS / "end.svg", end.build()
    yield ASSETS / "avatar.svg", avatar.build()
    for name, args in plates.PLATES.items():
        yield ASSETS / f"{name}.svg", plates.plate(*args)
    yield HERE / "glyphs.json", atlas.dump()


def main():
    check, stale = "--check" in sys.argv[1:], []
    for path, text in scenes():
        same = path.exists() and path.read_text(encoding="utf-8") == text
        if check:
            stale += [] if same else [path]
        elif not same:
            path.write_text(text, encoding="utf-8")
            print(f"drew {path.relative_to(HERE.parent)} ({len(text) / 1024:.0f} KB)")
    if stale:
        sys.exit("not what the code draws today: " + ", ".join(str(p.relative_to(HERE.parent)) for p in stale))


if __name__ == "__main__":
    main()

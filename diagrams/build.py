#!/usr/bin/env python3
"""Draw every diagram in this folder into images/.

    python3 diagrams/build.py            draw all diagrams
    python3 diagrams/build.py --check    fail if an image is missing or out of date
"""

import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGES = HERE.parent / "images"
NOT_DIAGRAMS = {"build", "page_images", "sketch"}


def main():
    check_only = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not check_only:
        sys.exit(__doc__)
    stale = []
    for source in sorted(HERE.glob("*.py")):
        if source.stem in NOT_DIAGRAMS:
            continue
        svg = importlib.import_module(source.stem).draw().svg()
        target = IMAGES / f"{source.stem}.svg"
        if check_only:
            if not target.exists() or target.read_text(encoding="utf-8") != svg:
                stale.append(target.name)
        else:
            IMAGES.mkdir(exist_ok=True)
            target.write_text(svg, encoding="utf-8")
            print(f"images/{target.name}")
    if stale:
        sys.exit("Out of date, run diagrams/build.py: " + ", ".join(stale))


if __name__ == "__main__":
    main()

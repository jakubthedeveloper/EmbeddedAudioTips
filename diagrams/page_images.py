#!/usr/bin/env python3
"""Export the main picture of every page to assets/pages/, 1200 x 630.

Google and social sites take one picture for a page, and social sites don't
take SVG. Each page names its picture in _config.yml, as
/assets/pages/name.png, and this script makes it from images/name.svg.
It needs Inkscape and ImageMagick. After a change of such a diagram:

    python3 diagrams/build.py
    python3 diagrams/page_images.py            all pages
    python3 diagrams/page_images.py pad_input  only this one
"""

import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from sketch import PAPER

ROOT = Path(__file__).resolve().parent.parent
WIDTH, HEIGHT = 1200, 630


def export(name):
    svg = ROOT / "images" / f"{name}.svg"
    size = re.search(r'width="(\d+)" height="(\d+)"', svg.read_text(encoding="utf-8"))
    width, height = map(int, size.groups())
    # As large as fits, with the color of the paper around it.
    fit = ["--export-width", str(WIDTH)]
    if height * WIDTH > width * HEIGHT:
        fit = ["--export-height", str(HEIGHT)]
    target = ROOT / "assets" / "pages" / f"{name}.png"
    target.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        drawn = Path(folder) / "drawn.png"
        subprocess.run(["inkscape", svg, *fit, "--export-filename", drawn], check=True)
        subprocess.run(["magick", drawn, "-background", PAPER, "-gravity", "center",
                        "-extent", f"{WIDTH}x{HEIGHT}", "-strip", target], check=True)
    print(target.relative_to(ROOT))


def main():
    config = (ROOT / "_config.yml").read_text(encoding="utf-8")
    names = re.findall(r"/assets/pages/(\w+)\.png", config)
    unknown = set(sys.argv[1:]) - set(names)
    if unknown:
        sys.exit("Not in _config.yml: " + ", ".join(sorted(unknown)))
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(export, sys.argv[1:] or names))


if __name__ == "__main__":
    main()

"""The icon of the website: the wave with a click from the shared picture.

The browser takes the SVG. Phones need a PNG, so after a change export it too:

    python3 diagrams/build.py
    inkscape images/favicon.svg -w 180 -h 180 --export-background='#3b8fc6' \
        --export-background-opacity=1 --export-filename=assets/apple-touch-icon.png
"""

from sketch import KINDS, PANEL, Drawing


def draw():
    d = Drawing(64, 64, "Embedded Audio Tips", "A white wave with a click on a blue square.")
    d.parts.clear()  # an icon has no heading
    d.parts.append(f'<rect width="64" height="64" rx="12" fill="{KINDS["analog"][0]}"/>')
    d.parts.append(
        '<path d="M6,32C10,17 17,17 21,32S27,44 29,36L32,9L36,55L39,32C43,19 53,19 58,32" '
        f'fill="none" stroke="{PANEL}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return d

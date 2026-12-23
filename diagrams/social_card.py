"""The picture that a shared link shows, 1200 x 630.

Social sites don't take SVG, so after a change export a PNG too:

    python3 diagrams/build.py
    inkscape images/social_card.svg --export-filename=assets/social-card.png
"""

import math

from sketch import PAPER, SOFT, Drawing


def wave(d, left, right, middle):
    """A tone that hums, clicks once and then plays clean. An illustration."""
    points = []
    for x in range(left, right + 1, 2):
        t = (x - left) / (right - left)
        y = 62 * math.sin((x - left) / 17)
        if t < 0.5:
            y += 20 * math.sin((x - left) / 3.1)  # the noise on top
        points.append((x, round(middle - y, 1)))
    spike = (left + right) // 2
    points = [p for p in points if abs(p[0] - spike) > 6]
    before = [p for p in points if p[0] < spike]
    after = [p for p in points if p[0] > spike]
    d.wire(*before, (spike - 3, middle - 118), (spike + 3, middle + 108), *after, kind="analog")
    d.parts[-1] = d.parts[-1].replace('stroke-width="2"', 'stroke-width="4"')


def draw():
    d = Drawing(
        1200, 630,
        "Embedded Audio Tips",
        "Embedded Audio Tips: hum, clicks and noise in DIY audio devices, and what fixed them. "
        "A drawing of a noisy wave with a click that turns into a clean one. Code, electronics, music.",
    )
    d.parts.clear()  # this picture has its own, bigger heading
    # Square corners: the background under them would show as see-through.
    d.parts.append(f'<rect width="1200" height="630" fill="{PAPER}"/>')
    d.text(80, 150, "Embedded Audio Tips", size=88, bold=True)
    d.text(80, 232, "Hum, clicks and noise in DIY audio devices,", size=40, color=SOFT)
    d.text(80, 284, "and what fixed them", size=40, color=SOFT)
    wave(d, 80, 1120, 430)
    for x, label, kind in ((230, "code", "digital"), (600, "electronics", "analog"), (970, "music", "plain")):
        d.parts.append(f'<g transform="translate({x} 580) scale(2)">')
        d.box(0, 0, 150, 34, label, kind=kind)
        d.parts.append("</g>")
    return d

"""The start of a glide with one stage and with two. Calculated, see zipper_stairs_or_slope.py."""

import math

from sketch import GLOW, SOFT, Drawing
from zipper_stairs_or_slope import FS, GLIDE_MS, glide

TONE_HZ, CLOSE_MS, BEFORE_MS = 440, 1.5, 0.4


def draw():
    one, two = (glide([1.0] * int(0.06 * FS), GLIDE_MS, stages) for stages in (1, 2))
    d = Drawing(
        900, 490,
        "One stage starts with a corner, two start flat",
        "Left, the volume over 60 ms after a jump from 0 to 1. With one stage, a single glide, it goes up steepest at the very start, so "
        "the line has a corner there. With two stages, where a second glide follows the first, it starts flat, gets steeper and then flattens again, like a "
        "stretched S. Both are within 1 percent of the end after 50 ms. Right, the first 1.5 ms of a tone that comes out "
        "of silence this way, magnified. A light blue band marks the start. With one stage the wave leaves the silence at "
        "an angle, a corner. With two stages there is no corner, the wave grows from nothing. Calculated, with a tone of 440 Hz.",
    )
    c = d.chart(60, 118, 430, 390, (0, 60), (0, 1.05))
    d.text(60, 74, "The volume", size=16, bold=True)
    c.y_axis({0: "0", 0.5: "½", 1: "1"}, "")
    c.x_axis({0: "0", 10: "10", 20: "20", 30: "30", 40: "40", 50: "50", 60: "60 ms"})
    d.text(500, 74, "The sound out of silence, magnified", size=16, bold=True)
    for values, kind, middle, label in ((one, "digital", 186, "a corner"), (two, "analog", 322, "no corner")):
        c.curve([(0, 0)] + [((n + 1) * 1000 / FS, v) for n, v in enumerate(values)][::8], kind=kind)
        w = d.chart(500, middle - 68, 870, middle + 68, (-BEFORE_MS, CLOSE_MS), (-0.12, 0.12))
        d.parts.append(f'<rect x="{w.x(0) - 9:g}" y="{w.top + 6}" width="18" height="{w.bottom - w.top - 12}" fill="{GLOW}"/>')
        d.text(w.x(0) + 18, middle - 42, label, size=15)
        d.parts.append(f'<path d="M{w.left},{middle}H{w.right}" stroke="{SOFT}" stroke-width="1" stroke-dasharray="2 4"/>')
        w.curve([(-BEFORE_MS, 0), (0, 0)] + [
            (n * 1000 / FS, v * math.cos(2 * math.pi * TONE_HZ * n / FS)) for n, v in enumerate(values[: int(CLOSE_MS * FS / 1000) + 1])
        ], kind=kind)
        if kind == "analog":
            w.x_axis({0: "0", 0.5: "0.5", 1: "1", 1.5: "1.5 ms"})
    d.wire((60, 442), (94, 442), kind="digital")
    d.text(102, 447, "one stage: a single glide")
    d.wire((330, 442), (364, 442), kind="analog")
    d.text(372, 447, "two stages: a second glide follows the first")
    d.text(24, 474, "Calculated: a glide of 50 ms from 0 to 1, a tone of 440 Hz.", color=SOFT)
    return d

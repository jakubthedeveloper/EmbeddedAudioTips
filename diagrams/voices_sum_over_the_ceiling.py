"""Two sounds that fit on their own, and their sum, which goes over the ceiling only in places. Calculated."""

import math

from sketch import GLOW, INK, SOFT, Drawing

PEAK = 0.75
END_MS = 50
STEPS = 1000


def first(ms):
    return PEAK * math.cos(2 * math.pi * 0.100 * (ms - 12.5))


def second(ms):
    return PEAK * math.cos(2 * math.pi * 0.140 * (ms - 12.5))


def both(ms):
    return first(ms) + second(ms)


def draw():
    d = Drawing(
        900, 580,
        "Two sounds fit, their sum doesn't",
        "Three waves on the same scale over 50 milliseconds, calculated. The first sound is a 100 Hz tone and the second a 140 Hz "
        "tone. Each reaches 75 percent of the ceiling. Where both go the same way their sum reaches 150 percent, over the ceiling. "
        "In between they work against each other and the sum is almost zero.",
    )
    d.text(24, 58, "Calculated: 50 ms of tones of 100 Hz and 140 Hz, on one scale. The dotted lines are the ceiling of the output.", color=SOFT)
    rows = (
        (86, 86, 1.12, "Sound 1", first, "digital", "tops at 75%\nof the ceiling"),
        (192, 86, 1.12, "Sound 2", second, "digital", "tops at 75%\nof the ceiling"),
        (308, 138, 1.8, "Both,\nadded", both, "analog", "tops at up\nto 150%"),
    )
    for top, height, reach, name, function, kind, note in rows:
        c = d.chart(110, top, 760, top + height, (0, END_MS), (-reach, reach))
        middle = (top + top + height) / 2
        d.text(24, middle - (4 if "\n" in name else -5), name, size=16, bold=True)
        values = [(END_MS * n / STEPS, function(END_MS * n / STEPS)) for n in range(STEPS + 1)]
        if function is both:
            # The part of the wave above the ceiling, on both sides.
            for sign in (1, -1):
                edge = c.y(sign)
                path = [f"M{c.left},{edge:g}"]
                path += [f"L{c.x(t):.1f},{c.y(sign * max(1, sign * v)):.1f}" for t, v in values]
                d.parts.append(f'<path d="{"".join(path)}L{c.right},{edge:g}Z" fill="{GLOW}"/>')
        for sign in (1, -1):
            d.wire((c.left, c.y(sign)), (c.right, c.y(sign)), kind="power")
        c.curve(values, kind=kind)
        d.text(774, middle + (5 if "\n" not in note else -4), note, size=15)
        if function is both:
            for ms, words in ((12.5, "both the same way:\ntoo much"), (25, "against each other:\nalmost nothing"), (37.5, "both the same way:\ntoo much again")):
                x = c.x(ms)
                d.parts.append(f'<path d="M{x:g},{c.bottom + 26}V{c.bottom + 8}" stroke="{INK}" stroke-width="1.5"/>')
                d.text(x, c.bottom + 43, words, anchor="middle")
    d.text(24, 556, "The shaded parts don't fit. The output would cut them off flat, and that sounds harsh.", size=15)
    return d

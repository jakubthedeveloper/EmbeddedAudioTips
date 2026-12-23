"""One example hit and the part of it that four versions of the RudeBox program looked at.

The hit has the shape of the examples in hit_with_a_flat_top.py and goes through the same clamps. 4.2 V at the pad
gives 0.16 V at the codec. The four ways to measure are src/hit_detector.cpp in the RudeBox commits 245713c, a67f102,
1aadb03 and 1cadf1e.
"""

import math

from clamps_or_divider_wave import clamped
from sensitivity_bends_the_curve import STEP
from sketch import FILLS, KINDS, SOFT, Drawing

RATE = 44100
LOAD = 1 / (1 / 10e3 + 1 / 20e3)
AT_PAD = 4.2
STARTS_AT = 180  # the number at which the program starts to look
BLOCK_ENDS = 0.3  # ms after the start of the hit, an example


def hit(ms):
    """Volts at the codec."""
    return clamped(AT_PAD * math.exp(-ms / 18) * math.sin(2 * math.pi * ms / 12), 100e3, LOAD) if ms > 0 else 0


def seen(start, end):
    return max(abs(hit(start + (end - start) * n / 500)) for n in range(501))


def windows():
    first = next(n for n in range(1000) if hit(n * 1000 / RATE) >= STARTS_AT * STEP) * 1000 / RATE
    return (
        (0, BLOCK_ENDS, "digital", "First version", "until the block ends"),
        (first, first + 7 * 1000 / RATE, "digital", "Second version", "8 samples"),
        (first, BLOCK_ENDS, "digital", "Third version", "8 samples and the\nrest of the block"),
        (first, first + 127 * 1000 / RATE, "analog", "Now", "128 samples"),
    )


def draw():
    height = seen(0, 6)
    d = Drawing(
        900, 668,
        "Look too early and a strong hit reads as a softer one",
        "On top, a chart of an example hit from a drum pad, 0.16 volts high at the codec input. It needs about 2.8 "
        "milliseconds to reach its top. Below, four bars on the same time axis show which part of the hit each version of "
        "the program looked at. In this example a block of sound ends 0.3 milliseconds after the hit begins. The first version "
        "looked until the end of the block and reads 0.04 volts. The second version looked at 8 samples, 0.18 milliseconds, "
        "and reads 0.03 volts. The third version looked at 8 samples and the rest of the block, and reads 0.04 volts. The "
        "current version looks at 128 samples, 2.9 milliseconds, and reads the full 0.16 volts. The hit is an example and the "
        "readings are calculated for the RudeBox pad input, with BAT85S diodes as the example.",
    )
    c = d.chart(210, 96, 860, 320, (-0.3, 4), (0, 0.18))
    c.y_axis({0: "0", 0.05: "0.05 V", 0.1: "0.1 V", 0.15: "0.15 V"}, "one hit at the codec input (example)")
    c.curve([(n / 50, hit(n / 50)) for n in range(-15, 201)])
    c.x_axis({n: f"{n} ms" if n else "0" for n in (0, 1, 2, 4)})
    rows = list(zip((388, 446, 504, 574), windows()))
    for y, (start, end, kind, name, note) in rows:
        if name != "First version":  # the third version ends at the same moment
            d.wire((c.x(end), y - 15), (c.x(end), c.y(hit(end))), kind="power")
        d.dot(c.x(end), c.y(hit(end)), kind=kind)
    for y, (start, end, kind, name, note) in rows:
        left, right = c.x(start), c.x(end)
        d.parts.append(f'<rect x="{left:g}" y="{y - 15:g}" width="{right - left:g}" height="30" rx="3" '
                       f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>')
        d.text(24, y - 3, name, size=15, bold=True)
        d.text(24, y + 15, note, color=SOFT)
        d.text(max(right, c.x(BLOCK_ENDS)) + 12, y + 5, f"reads {seen(start, end):.2f} V of {height:.2f} V", bold=True)
    d.text(24, 626, "The hit is an example. Here a block ends after 0.3 ms, but it can end at any moment. The readings are\n"
           "calculated for the RudeBox pad input, with BAT85S diodes as the example.", color=SOFT)
    return d

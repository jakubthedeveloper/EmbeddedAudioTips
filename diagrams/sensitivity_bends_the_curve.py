"""How the SENSITIVITY knob of RudeBox turns the height of a hit into its strength.

The formulas are mapVelocity() in the RudeBox src/hit_detector.cpp with the values of include/app_config.h.
"""

import math

from sketch import GLOW, KINDS, SOFT, Drawing

LOWEST, HIGHEST = 120, 10000
FULL_SCALE = 32768
# Volts at the codec input for one step of its numbers: 1 V RMS at full scale, less the 6 dB of input gain.
STEP = math.sqrt(2) / 10 ** (6 / 20) / FULL_SCALE


def between(start, end, amount):
    return start + (end - start) * amount


def top(knob):
    """The peak that counts as the hardest hit."""
    return HIGHEST * between(1.15, 0.82, knob)


def bend(knob):
    return between(2.2, 0.55, knob)


def strength(peak, knob):
    part = (peak - LOWEST) / (top(knob) - LOWEST)
    return min(1, max(0, part)) ** bend(knob)


def draw():
    d = Drawing(
        900, 510,
        "SENSITIVITY: the same hit can count as soft or as hard",
        "A calculated chart of the strength that the program gives to a hit, from 0 to 1, against the highest voltage of the "
        "hit at the codec input, from 0 to 0.26 volts. There are three curves. With SENSITIVITY at maximum the curve rises "
        "fast at first and reaches 1 at 0.18 volts. In the middle it is almost straight, a little lower at the start, and "
        "reaches 1 at 0.21 volts. At minimum it stays low for a long time and reaches 1 at 0.25 volts. An example hit of "
        "0.1 volts gets a strength of 0.73 at maximum, 0.35 in the middle and 0.13 at minimum. A band from about 0.2 volts "
        "marks where the diodes at the pad input flatten the wave, calculated with BAT85S diodes as the example. Calculated "
        "with the formula from the RudeBox program and 6 dB of gain in the codec.",
    )
    c = d.chart(80, 100, 860, 400, (0, 0.26), (0, 1.08))
    d.parts.append(f'<rect x="{c.x(0.2):g}" y="{c.top}" width="{c.right - c.x(0.2):g}" height="{c.bottom - c.top}" '
                   f'fill="{GLOW}" opacity="0.5"/>')
    d.text(c.x(0.23), c.y(0.36), "the diodes flatten\nthe wave here", anchor="middle")
    d.text(c.x(0.23), c.y(0.15), "(calculated, BAT85S\nas the example)", anchor="middle")
    c.y_axis({0: "0", 0.25: "0.25", 0.5: "0.5", 0.75: "0.75", 1: "1"}, "strength of the hit, 0 to 1")
    c.x_axis({0: "0", 0.05: "0.05 V", 0.1: "0.1 V", 0.15: "0.15 V", 0.2: "0.2 V", 0.25: "0.25 V"},
             "highest voltage of the hit, at the codec input")
    example = 0.1
    d.wire((c.x(example), c.bottom), (c.x(example), c.y(0.86)), kind="power")
    d.text(c.x(example), c.y(0.86) - 10, "the same hit, 0.1 V", anchor="middle", bold=True)
    for knob, kind in ((1, "digital"), (0.5, "analog"), (0, "plain")):
        points = [(n / 1000, strength(n / 1000 / STEP, knob)) for n in range(0, 261)]
        c.curve(points, kind=kind)
        value = strength(example / STEP, knob)
        d.dot(c.x(example), c.y(value), kind=kind)
        d.text(c.x(example) + 12, c.y(value) + 17, f"{value:.2f}", bold=True, color=KINDS[kind][0])
    for knob, dx, label in ((1, -8, "0.18 V"), (0.5, 0, "0.21 V"), (0, 0, "0.25 V")):
        d.text(c.x(top(knob) * STEP) + dx, c.y(1) - 10, label, anchor="middle")
    for x, kind, label in ((80, "digital", "SENSITIVITY at maximum"), (330, "analog", "in the middle"), (500, "plain", "at minimum")):
        d.wire((x, 462), (x + 34, 462), kind=kind)
        d.text(x + 42, 467, label)
    d.text(24, 494, "Calculated with the formula from the RudeBox program and 6 dB of gain in the codec.", color=SOFT)
    return d

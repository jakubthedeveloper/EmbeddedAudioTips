"""Two drum hits with and without the clamps of the RudeBox pad input. The hits are examples, the rest is calculated.

Pad input from the RudeBox README: 100k in series, 10k to ground, and the 20k of the codec. The program's
hardest hit is a peak of 9850 of 32768 with SENSITIVITY in the middle (include/app_config.h), which is 0.21 V
at the codec with its input gain of 6 dB.
"""

import math

from clamps_or_divider_wave import clamped
from sketch import SOFT, Drawing

LOAD = 1 / (1 / 10e3 + 1 / 20e3)
HARDEST = 9850 / 32768 * math.sqrt(2) / 10 ** (6 / 20)
HITS = ((10, 9.0), (110, 1.6))  # start in ms, volts at the pad


def pad(ms):
    volts = 0.0
    for start, height in HITS:
        after = ms - start
        if after > 0:
            volts += height * math.exp(-after / 18) * math.sin(2 * math.pi * after / 12)
    return volts


def draw():
    d = Drawing(
        900, 452,
        "A drum hit can lose its top and still be a hit",
        "One chart with two example hits from a drum pad, a hard one and a soft one. Without clamps the hard hit would "
        "reach about 0.5 volts at the codec input. With clamps its first waves are cut flat at about 0.21 volts. A line at 0.21 volts marks "
        "what the program takes as the hardest hit, so the cut hit still counts as almost the hardest. The soft hit, "
        "0.08 volts high, is below the clamps and keeps almost all of its shape. The hits are examples and the voltages are calculated for RudeBox: 100 kilohms in series, 10 kilohms to ground, "
        "the codec's 20 kilohms and 6 dB of gain, BAT85S diodes as the example and SENSITIVITY in the middle.",
    )
    c = d.chart(90, 100, 870, 330, (0, 200), (-0.45, 0.6))
    c.y_axis({-0.4: "−0.4 V", -0.2: "−0.2 V", 0: "0", 0.2: "0.2 V", 0.4: "0.4 V"}, "")
    times = [n / 5 for n in range(1001)]
    c.curve([(t, pad(t) * LOAD / (100e3 + LOAD)) for t in times], kind="digital")
    c.curve([(t, clamped(pad(t), 100e3, LOAD)) for t in times])
    d.wire((c.left, c.y(HARDEST)), (c.right, c.y(HARDEST)), kind="power")
    d.text(c.right, c.y(HARDEST) - 10, "0.21 V: the hardest hit for the program", anchor="end")
    d.text(c.x(17), 88, "hard hit: flat top, counts as almost the hardest", size=15, bold=True)
    d.text(c.x(112), 288, "soft hit: almost the same", size=15, bold=True)
    c.x_axis({0: "0", 50: "50", 100: "100", 150: "150", 200: "200 ms"})
    for x, kind, label in ((90, "digital", "without clamps"), (300, "analog", "with clamps, at the codec input")):
        d.wire((x, 384), (x + 34, 384), kind=kind)
        d.text(x + 42, 389, label)
    d.text(24, 414, "The two hits are examples. Calculated for RudeBox: 100 kΩ in series, 10 kΩ to ground, the codec's 20 kΩ and\n"
           "6 dB of gain, BAT85S diodes as the example, SENSITIVITY in the middle.", color=SOFT)
    return d

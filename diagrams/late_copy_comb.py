"""What a copy of the voice, 7.74 ms late, does to each frequency. Calculated.

Delay: docs/device/stage-2.md of DubVoxBox, Latency (measured, 7.74 ms).
Level of the digital path against the voice: docs/analog/README.md, codec path
check of 2026-12-21 (measured, -8.0 dB).
"""

import cmath
import math

from sketch import INK, SOFT, Drawing

DELAY_S = 7.74e-3
COPY_DB = -8.0
FLOOR = -30


def change_db(hz, copy_gain):
    total = abs(1 + copy_gain * cmath.exp(-2j * math.pi * hz * DELAY_S))
    return max(FLOOR, 20 * math.log10(max(total, 1e-6)))


def draw():
    d = Drawing(
        900, 480,
        "The comb: louder, quieter, louder, quieter",
        "Calculated change of loudness from 0 to 1000 Hz when a copy 7.74 milliseconds late is "
        "added to the voice, not inverted. With a copy as loud as the voice there are deep dips at 65, 194, 323, "
        "452, 581, 711, 840 and 969 Hz, 129 Hz apart, and between them the sound is 6 dB louder. "
        "The note G3 is next to a dip and middle C on a peak. With a copy 8 dB quieter the dips are 4.4 dB deep and the peaks are 2.9 dB.",
    )
    for x, kind, label in ((24, "plain", "copy as loud as the voice"), (300, "digital", "copy 8 dB quieter, as my echo path would send it: +2.9 to −4.4 dB")):
        d.wire((x, 64), (x + 34, 64), kind=kind)
        d.text(x + 42, 69, label, size=14)
    c = d.chart(70, 120, 870, 390, (0, 1000), (FLOOR, 13))
    c.y_axis({6: "+6", 0: "0", -10: "−10", -20: "−20", -30: "−30"}, "Change in dB. 0 is the voice alone.")
    c.x_axis({hz: str(hz) for hz in range(0, 1001, 200)}, "frequency in Hz")
    for gain, kind in ((1.0, "plain"), (10 ** (COPY_DB / 20), "digital")):
        c.curve([(hz, change_db(hz, gain)) for hz in range(0, 1001)], kind=kind)
    for note, hz in (("G3", 196.0), ("middle C", 261.6)):
        d.wire((c.x(hz), c.y(8.5)), (c.x(hz), c.y(FLOOR)), kind="power")
        d.text(c.x(hz) - (10 if note == "G3" else -10), c.y(9.5), note, size=14, anchor="end" if note == "G3" else "start")
    first, second = c.x(2.5 / DELAY_S), c.x(3.5 / DELAY_S)
    y = c.y(-24)
    d.wire(((first + second) / 2, y), (first + 3, y), arrow=True)
    d.wire(((first + second) / 2, y), (second - 3, y), arrow=True)
    d.text((first + second) / 2, y - 10, "129 Hz", size=14, anchor="middle", color=INK)
    d.text(24, 462, "Calculated for a copy 7.74 ms late and not inverted. The deepest points go below the chart.",
           size=14, color=SOFT)
    return d

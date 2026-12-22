"""The recorded test tone at both places, drawn on one scale.

Measured peaks of the 1 kHz tone: Samplotron docs/measurements, calib and
kalib2, before commit a724d06. The waves are drawn from those peaks.
"""

import math

from sketch import SOFT, Drawing

JACK, SOCKET = -36.583, -13.469  # dBFS, fitted peak of the tone
SPAN = 4  # milliseconds shown


def panel(d, left, title, note, level):
    peak = 10 ** (level / 20)
    chart = d.chart(left, 120, left + 370, 300, (0, SPAN), (-0.25, 0.25))
    d.text(left, 72, title, size=15, bold=True)
    d.text(left, 92, note, size=14, color=SOFT)
    chart.y_axis({0: "0"}, "")
    chart.x_axis({0: "0", 1: "1", 2: "2", 3: "3", 4: "4 ms"})
    steps = SPAN * 40
    chart.curve([(SPAN * n / steps, peak * math.sin(2 * math.pi * SPAN * n / steps)) for n in range(steps + 1)])


def draw():
    d = Drawing(
        900, 408,
        "The same tone at the output jack and at the headphone socket",
        "Two waves of a 1 kHz tone on the same scale. At the output jack the wave is almost a flat line, "
        "with a peak of -36.6 dBFS. At the headphone socket it is 14 times taller, with a peak of -13.5 "
        "dBFS. The difference is 23.1 dB. The mixer's gain was not written down for recording 2, so this is "
        "a strong hint, not an exact loss.",
    )
    panel(d, 50, "1. At the output jack", "peak −36.6 dBFS", JACK)
    panel(d, 495, "2. At the headphone socket", "peak −13.5 dBFS: 23.1 dB more, 14 times taller", SOCKET)
    d.text(24, 362, "Both on the same scale. The peaks are measured, the waves are drawn from them.",
           size=14, color=SOFT)
    d.text(24, 384, "The mixer's gain was not written down for recording 2: a strong hint, not an exact loss.", size=14)
    return d

"""The end of a sound, cut dead or faded.

The tone is an example. The fade is calculated with the ramp from Samplotron's
src/budgeted_audio_output.cpp: smoothstep over kEdgeFrames = 35 samples.
"""

import math

from sketch import SOFT, Drawing

EDGE = 35
PERIOD = 100  # samples in one wave of the example tone
START, STOP = -150, 60


def tone(n):
    return math.cos(2 * math.pi * n / PERIOD)


def ramp(n):
    """Gain n samples before the last one, as in the firmware."""
    x = min(-n, EDGE) / EDGE
    return x * x * (3 - 2 * x)


def panel(d, left, title, note, values):
    chart = d.chart(left, 125, left + 370, 290, (START, STOP), (-1.1, 1.1))
    d.text(left, 72, title, size=15, bold=True)
    d.text(left, 92, note, size=13, color=SOFT)
    chart.y_axis({0: "0"}, "")
    chart.x_axis({-100: "-100", -EDGE: f"-{EDGE}", 0: "end", 50: "+50"}, "samples")
    chart.curve(values, kind="plain")
    return chart


def draw():
    d = Drawing(
        900, 385,
        "The same ending, cut dead and faded",
        "Two charts of the same tone. On the left the wave stops at its highest point and drops "
        "to zero in one step. On the right it is turned down over its last 35 samples and "
        "reaches zero without a step.",
    )
    playing = range(START, 1)
    cut = [(n, tone(n)) for n in playing] + [(0, 0), (STOP, 0)]
    left = panel(d, 50, "Cut dead", "one step from full height to nothing: a click", cut)
    d.text(left.x(0) + 10, left.y(0.55), "the jump", size=13)

    faded = [(n, tone(n) * ramp(n)) for n in playing] + [(STOP, 0)]
    right = panel(d, 495, "Faded over 35 samples", "turned down in 0.8 ms, a little on every sample", faded)
    for n in (-EDGE, 0):
        d.wire((right.x(n), 125), (right.x(n), 290), kind="power")
    d.text(right.x(0) + 10, right.y(0.55), "no jump", size=13)
    d.text(24, 366, "The tone is an example. The fade is calculated with the formula from the code.",
           size=12, color=SOFT)
    return d

"""A loud sine through two Schottky clamps and through a voltage divider. Calculated.

The values are the codec send of DubVoxBox (docs/analog/README.md): 12k in series, 15k to ground and the
20k input of the ES8388. For the clamps the 15k is replaced by two opposite diodes. The diode type of RudeBox
is not written down, so the BAT85S stands in for it: at most 0.24 V at 0.1 mA and 0.32 V at 1 mA (Vishay
document 85513), joined by the usual straight line of voltage against the logarithm of current.
"""

import math

from sketch import SOFT, Drawing

CODEC = 20e3
SERIES = 12e3
TO_GROUND = 15e3
LIMIT = 1.95
PEAK = 2.0


def divided(volts, to_ground=TO_GROUND):
    lower = 1 / (1 / to_ground + 1 / CODEC)
    return volts * lower / (SERIES + lower)


def clamped(volts, series=SERIES, load=CODEC):
    """The voltage on the clamps: the diodes take the current that the load does not."""
    if volts < 0:
        return -clamped(-volts, series, load)
    low, high = 0.0, min(volts, 1.0)
    for _ in range(60):
        middle = (low + high) / 2
        diode = 1e-4 * 10 ** ((middle - 0.24) / 0.08)
        if (volts - middle) / series > middle / load + diode:
            low = middle
        else:
            high = middle
    return low


def panel(d, left, title, note, through):
    c = d.chart(left, 96, left + 350, 340, (0, 2), (-2.4, 2.4))
    d.text(left, 74, title, size=15, bold=True)
    c.y_axis({-2: "−2 V", -1: "−1 V", 0: "0", 1: "1 V", 2: "2 V"}, "")
    for limit in (LIMIT, -LIMIT):
        d.wire((left, c.y(limit)), (left + 350, c.y(limit)), kind="power")
    times = [n / 200 for n in range(401)]
    c.curve([(t, PEAK * math.sin(2 * math.pi * t)) for t in times], kind="digital")
    c.curve([(t, through(PEAK * math.sin(2 * math.pi * t))) for t in times])
    d.text(left, 368, note)


def draw():
    d = Drawing(
        900, 484,
        "Both keep the voice inside the limits, one keeps its shape",
        "Two charts of the same loud sine, 2 volts high, calculated. With two Schottky clamps to ground it becomes "
        "an almost square wave, 0.25 volts high. With the divider of 12 and 15 kilohms it stays a sine, 0.83 volts "
        "high. Both have 12 kilohms in series and the codec's 20 kilohms, and two BAT85S diodes as the example stand for the clamps. Dotted lines mark the limits of the codec input at plus and minus 1.95 volts, for a 3.3 volt codec "
        "with its input resting at half of that. Both results are inside.",
    )
    panel(d, 90, "Two clamps to ground", "0.25 V high, and flat on both sides", clamped)
    panel(d, 520, "Voltage divider", "0.83 V high, the same shape", divided)
    for x, kind, label in ((90, "digital", "before"), (230, "analog", "at the codec input"), (445, "power", "limits of the codec input, ±1.95 V")):
        d.wire((x, 408), (x + 34, 408), kind=kind)
        d.text(x + 42, 413, label)
    d.text(24, 448, "Calculated for a sine 2 V high, 12 kΩ in series and the codec's 20 kΩ. To ground: two BAT85S diodes as the example\n"
           "(left), 15 kΩ (right). The limits are for an ES8388 on 3.3 V with its input resting at 1.65 V.", color=SOFT)
    return d

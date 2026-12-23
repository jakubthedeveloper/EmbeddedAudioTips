"""What reaches the codec from a pad: straight, with the resistors only, with the diodes too. Calculated.

RudeBox pad input (README.md): 100k in series, 10k to ground, the 20k of the ES8388. The diode type of RudeBox
is not written down, so the BAT85S from tip 13 stands in for it.
"""

from clamps_or_divider_wave import LIMIT, clamped
from sketch import SOFT, Drawing

SERIES = 100e3
LOAD = 1 / (1 / 10e3 + 1 / 20e3)
SHARE = LOAD / (SERIES + LOAD)


def draw():
    at_limit = LIMIT / SHARE
    d = Drawing(
        900, 494,
        "How much of a hit reaches the codec",
        f"Calculated chart of the voltage at the codec input against the voltage from the pad, up to 50 volts. The limit "
        f"is {LIMIT} volts. Straight from the pad the limit is passed at {LIMIT} volts. With the two resistors only, "
        f"100 and 10 kilohms, it is passed at about {at_limit:.0f} volts. With the resistors and the diodes the voltage "
        f"stays at about {clamped(50, SERIES, LOAD):.1f} volts even at 50 volts from the pad. Calculated with the codec's 20 kilohms, "
        f"BAT85S diodes as the example, and an ES8388 that is switched on, with a 3.3 volt supply and its input resting at 1.65 volts.",
    )
    c = d.chart(80, 100, 870, 350, (0, 50), (0, 3.5))
    c.y_axis({0: "0", 1: "1 V", 2: "2 V", 3: "3 V"}, "Highest voltage at the codec input, counted from rest")
    d.wire((c.left, c.y(LIMIT)), (c.right, c.y(LIMIT)), kind="power")
    d.text(c.x(9), c.y(LIMIT) - 10, "the codec's limit, 1.95 V", size=15)
    c.curve([(0, 0), (3.5, 3.5)], kind="plain")
    d.text(c.x(4.3), c.y(3.15), "straight from the pad: never do this", size=15, bold=True)
    c.curve([(0, 0), (50, 50 * SHARE)], kind="digital")
    d.dot(c.x(at_limit), c.y(LIMIT), kind="digital")
    d.text(c.x(at_limit) - 4, c.y(LIMIT) + 34, f"resistors only:\npast the limit at about {at_limit:.0f} V", size=15)
    volts = [n / 4 for n in range(201)]
    c.curve([(v, clamped(v, SERIES, LOAD)) for v in volts])
    d.text(c.x(17), c.y(0.42), "resistors and diodes: about 0.3 V even at 50 V", size=15, bold=True)
    c.x_axis({v: f"{v} V" if v else "0" for v in range(0, 51, 10)}, "Highest voltage from the pad")
    d.text(24, 424, "Calculated: 100 kΩ in series, 10 kΩ to ground, the codec's 20 kΩ, BAT85S diodes as the example.\n"
           "The limit is for an ES8388 that is switched on, on 3.3 V, with its input resting at 1.65 V.\n"
           "With the power off almost nothing is allowed, so switch the box on before you play.", color=SOFT)
    return d

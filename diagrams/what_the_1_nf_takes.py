"""How high a short spike still is after the 1 nF of the RudeBox pad input. Calculated.

The 1 nF charges through 100k, 10k and the codec's 20k in parallel (README.md, Pad input wiring).
"""

import math

from sketch import SOFT, Drawing

OHMS = 1 / (1 / 100e3 + 1 / 10e3 + 1 / 20e3)
CHARGE = OHMS * 1e-9
LENGTHS = ((1e-6, "1 µs", "digital"), (5e-6, "5 µs", "digital"), (20e-6, "20 µs", "digital"), (1e-3, "1 ms", "analog"))


def left_over(seconds):
    return 100 * (1 - math.exp(-seconds / CHARGE))


def draw():
    listed = ", ".join(f"{name}: {left_over(seconds):.0f} %" for seconds, name, _ in LENGTHS)
    d = Drawing(
        900, 436,
        "The 1 nF takes only the shortest spikes",
        f"Calculated bars of how much of the height is left after the 1 nanofarad capacitor, by the length of the pulse. "
        f"{listed}. The first three are spikes, and the last, 1 millisecond, passes whole. A drum hit lasts even longer. "
        f"Longer spikes are left to the program. Calculated for square pulses too small to open the diodes, with 100 "
        f"kilohms, 10 kilohms and the codec's 20 kilohms.",
    )
    c = d.chart(80, 100, 870, 310, (0, 4), (0, 110))
    c.y_axis({0: "0", 50: "50 %", 100: "100 %"}, "Height that is left after the 1 nF")
    for n, (seconds, _, kind) in enumerate(LENGTHS):
        c.bar(n + 0.5, left_over(seconds), f"{left_over(seconds):.0f} %", kind=kind, width=90)
    c.x_axis({n + 0.5: name for n, (_, name, _) in enumerate(LENGTHS)})
    d.text((c.x(0.5) + c.x(2.5)) / 2, 354, "spikes, by their length", size=15, anchor="middle")
    d.text(c.x(3.5), 354, "a drum hit lasts even longer", size=15, anchor="middle", bold=True)
    d.text(24, 392, "Calculated for square pulses too small to open the diodes: 100 kΩ, 10 kΩ and the codec's 20 kΩ.\n"
           "1 ms = 1000 µs. The program has to sort out the longer spikes.", color=SOFT)
    return d

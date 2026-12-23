"""How much the left-over microphone parts take from sources of different strength.

Calculated. The model is 90 nF in series with 1.7k to ground, fitted to the levels measured
before and after the last capacitor was removed (tip 14, DubVoxBox docs/analog/README.md).
"""

from math import log10, pi

from sketch import SOFT, Drawing

CAPACITOR, RESISTOR = 90e-9, 1700.0
SOURCES = (
    (100, "100 \u03a9", "for example\na phone"),
    (1000, "1 k\u03a9", ""),
    (6667, "6.7 k\u03a9", "my box: 12k and 15k\n(measured: 13.9)"),
    (10000, "10 k\u03a9", ""),
)


def loss(source, frequency):
    branch = complex(RESISTOR, -1 / (2 * pi * frequency * CAPACITOR))
    return -20 * log10(abs(branch / (branch + source)))


def rounded(value):
    return f"{value:.1f}" if value < 1 else f"{value:.0f}"


def draw():
    values = [loss(ohms, 4000) for ohms, _, _ in SOURCES]
    listed = ", ".join(f"{name} {rounded(value)} dB" for (_, name, _), value in zip(SOURCES, values))
    d = Drawing(
        900, 440,
        "What the microphone's parts take from the signal",
        f"Bars of the level lost at 4 kHz to the parts of the microphone MIC2, by the resistance in front of LINE IN: about "
        f"{listed}. Calculated: 90 nF and 1.7k in series to ground, a model fitted to my measurements. At 6.7k, which "
        f"is my box with its 12k and 15k, 13.9 dB was measured. The higher the resistance, the more is lost.",
    )
    d.text(24, 58, "Calculated: 90 nF and 1.7k in series to ground, a model fitted to my measurements.", color=SOFT)
    chart = d.chart(80, 112, 870, 330, (0, 4), (0, 20))
    chart.y_axis({v: str(v) for v in range(0, 21, 4)}, "Level lost at 4 kHz, dB")
    ticks = {}
    for n, ((_, name, note), value) in enumerate(zip(SOURCES, values)):
        chart.bar(n + 0.5, value, rounded(value), width=80, kind="power" if n == 2 else "analog")
        ticks[n + 0.5] = name
        d.text(chart.x(n + 0.5), 372, note, anchor="middle", color=SOFT)
    chart.x_axis(ticks)
    d.text(475, 425, "Resistance of the source, with every resistor on the way to LINE IN", anchor="middle", color=SOFT)
    return d

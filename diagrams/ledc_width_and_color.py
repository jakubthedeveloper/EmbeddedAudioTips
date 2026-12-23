"""One note with two pulse widths and the overtones of both. Calculated from the Fourier series of a pulse wave."""

import math

from sketch import SOFT, Drawing

TONES = range(1, 11)


def loudness(width, n):
    """The size of tone n next to the lowest tone of an even square wave."""
    return abs(math.sin(math.pi * n * width)) / n


def row(d, top, width, name, kind):
    wave = d.chart(70, top + 30, 330, top + 120, (0, 3), (0, 3.3))
    wave.y_axis({0: "0 V", 3.3: "3.3 V"}, "")
    wave.curve([p for n in range(3) for p in ((n, 0), (n, 3.3), (n + width, 3.3), (n + width, 0), (n + 1, 0))], kind="analog")
    d.text(70, top + 8, name, size=16, bold=True)
    bars = d.chart(420, top + 30, 870, top + 120, (0.4, 10.6), (0, 1))
    bars.x_axis({n: str(n) for n in TONES})
    for n in TONES:
        size = loudness(width, n)
        if size > 0.001:
            bars.bar(n, size, kind=kind, width=24)


def draw():
    d = Drawing(
        900, 460,
        "The same note with a wide and a narrow wave",
        "Left the voltage at the pin, right the tones that the wave is made of, numbered from the lowest, which is the "
        "note itself. Above, the pin is on for half of the time. Only tones 1, 3, 5, 7 and 9 are there, at 1, a third, "
        "a fifth, a seventh and a ninth. Below, it is on for a quarter of the time. The note is the same, but tone 2 is about 70% "
        "as strong as tone 1, 0.5 against 0.71, tone 3 is at 0.24, and only tones 4 and 8 are missing. Calculated for a perfect square wave, "
        "before any filter.",
    )
    d.text(70, 72, "The pin", color=SOFT)
    d.text(420, 72, "The tones inside and their strength, 1 is the note itself", color=SOFT)
    row(d, 92, 0.5, "On for half of the time", "analog")
    row(d, 262, 0.25, "On for a quarter of the time", "digital")
    d.text(70, 440, "Calculated for a perfect square wave, before any filter. Tone 2 has twice the frequency of the note, tone 3 three times.", color=SOFT)
    return d

"""The level of the echo against the direct sound, measured after each repair.

Numbers from "Codec path check" in DubVoxBox docs/analog/README.md: 2026-12-18 at 22:03,
and the first and the last check of 2026-12-21.
"""

from math import log10

from sketch import INK, KINDS, SOFT, Drawing

START = ((31, -26.9), (125, -26.9), (500, -31.8), (1000, -35.1), (2000, -37.3), (4000, -38.4), (8000, -38.0), (16000, -38.5))
MIDDLE = ((31, -9.8), (125, -10.3), (500, -15.1), (1000, -18.7), (2000, -20.8), (4000, -22.0), (8000, -21.9), (16000, -21.0))
EXPECTED = -6.7  # calculated: the send divider and 20k at the mixing point
END = ((31, -8.5), (63, -7.7), (125, -8.0), (250, -8.0), (500, -8.0), (1000, -7.9), (2000, -8.0), (4000, -8.1), (8000, -8.1), (16000, -7.7))


def draw():
    d = Drawing(
        900, 520,
        "The echo after each repair",
        "Three measured curves of echo level against the direct sound, from 31 Hz to 16 kHz. At the start: "
        "-26.9 dB at 31 Hz, -35.1 at 1 kHz, -38.4 at 4 kHz. With a new 20k resistor at the mixing point and the "
        "first capacitor removed: -9.8, -18.7 and -22.0, so louder but with the same slope. Removing the second "
        "capacitor changed nothing. With the third capacitor removed: -8.5, -7.9 and -8.1, a flat line. A dashed "
        "line shows the expected level, about -7 dB, calculated. The capacitors belong to the microphone MIC2 "
        "of the audio board, which is missing in this box.",
    )
    d.text(24, 58, "Measured at the output of the box. A flat line means that all tones come back equally loud.\n"
        "The capacitors belong to the board's microphone MIC2, which is missing in this box.", color=SOFT)
    chart = d.chart(70, 132, 610, 440, (log10(25), log10(20000)), (-45, 0))
    chart.y_axis({v: f"{v}".replace("-", "\u2212") for v in range(-40, 1, 10)}, "Echo against the direct sound, dB")
    chart.x_axis(
        {log10(f): name for f, name in ((31, "31 Hz"), (125, "125 Hz"), (500, "500 Hz"), (1000, "1 kHz"), (4000, "4 kHz"), (16000, "16 kHz"))},
        "low tones on the left, high tones on the right",
    )
    y = round(chart.y(EXPECTED), 1)
    d.parts.append(f'<path d="M70,{y}H610" stroke="{INK}" stroke-width="1.2" stroke-dasharray="6 5"/>')
    d.text(chart.right - 6, y - 10, "expected: about \u22127 dB, calculated", anchor="end")
    for points, kind, title, note in (
        (END, "analog", "3. Third capacitor removed", "flat: the high tones are back"),
        (MIDDLE, "digital", "2. Louder, same slope", "new 20k resistor at the mixing\npoint, first capacitor removed.\nRemoving the second\nchanged nothing."),
        (START, "power", "1. At the start", "too quiet, and high tones\nlose more than low ones"),
    ):
        chart.curve([(log10(f), level) for f, level in points], kind=kind)
        for f, level in points:
            d.dot(round(chart.x(log10(f)), 1), round(chart.y(level), 1), kind=kind)
        y = chart.y(points[-1][1])
        d.text(628, y, title, size=15, bold=True, color=KINDS[kind][0])
        d.text(628, y + 20, note, color=SOFT)
    return d

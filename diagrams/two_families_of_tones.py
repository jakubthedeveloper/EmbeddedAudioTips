"""A measured spectrum of the DubVoxBox hum: two families of tones.

From the recording 1-off-no-fix.wav of tasks/D09-steady-cpu-load.md (the box without the
fix): 65536-point spectra with a Hann window, averaged. Each number is the strongest
level in one of 180 equal steps on a log scale from 60 to 1600 Hz, on the scale of the
listening file, which was made louder. So the drawing shows levels relative to 689 Hz.
"""

import math

from sketch import KINDS, SOFT, Drawing

LOW, HIGH = 60, 1600
STRONGEST = -14
LEVELS = (
    -60, -62, -61, -57, -62, -61, -60, -66, -59, -58, -59, -54, -58, -57, -56, -59, -60, -57, -53, -57,
    -56, -55, -53, -56, -56, -55, -48, -20, -20, -58, -57, -59, -57, -56, -57, -58, -57, -53, -51, -57,
    -57, -56, -57, -58, -55, -56, -57, -56, -59, -58, -58, -57, -57, -57, -58, -56, -55, -57, -57, -53,
    -54, -55, -53, -55, -51, -17, -22, -54, -52, -55, -55, -51, -55, -49, -57, -57, -57, -56, -58, -56,
    -55, -52, -57, -59, -56, -56, -56, -52, -36, -56, -53, -54, -57, -57, -57, -57, -57, -60, -56, -57,
    -56, -62, -61, -45, -48, -58, -62, -59, -61, -58, -61, -59, -63, -57, -48, -44, -33, -58, -61, -60,
    -59, -61, -60, -64, -58, -38, -34, -56, -61, -63, -61, -65, -53, -14, -40, -60, -62, -61, -64, -65,
    -60, -38, -39, -63, -65, -64, -62, -42, -34, -62, -62, -60, -65, -53, -42, -60, -61, -64, -50, -46,
    -63, -64, -62, -46, -43, -64, -61, -42, -38, -57, -59, -20, -44, -59, -63, -41, -52, -60, -54, -45,
)
KNOBS = ((100, -20), (200, -17), (300, -36), (500, -33), (600, -34), (900, -34))
BLOCK = ((689, -14), (1378, -20))


def draw():
    d = Drawing(
        900, 430,
        "One hum, two families of tones",
        "A measured spectrum from 60 to 1600 Hz. One family has peaks at 100, 200, 300, 500, 600 and "
        "900 Hz, all multiples of 100. The other has peaks at 689 and 1378 Hz, one twice the other. "
        "Smaller peaks are more multiples of 100, and mixes such as 689 + 100.",
    )
    chart = d.chart(80, 140, 870, 340, (math.log(LOW), math.log(HIGH)), (-54, 2))
    chart.y_axis({0: "0", -20: "\u221220", -40: "\u221240"}, "")
    d.text(24, 62, "Level in dB, measured. 0 is the strongest tone.", size=14, color=SOFT)
    step = (math.log(HIGH) - math.log(LOW)) / len(LEVELS)
    chart.curve([(math.log(LOW) + (n + 0.5) * step, max(level - STRONGEST, -54)) for n, level in enumerate(LEVELS)],
                kind="plain")
    for tones, kind, lift in ((KNOBS, "analog", 0), (BLOCK, "digital", 0)):
        for tone, level in tones:
            x, y = chart.x(math.log(tone)), chart.y(level - STRONGEST)
            d.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="5" fill="{KINDS[kind][0]}"/>')
            if kind == "digital":
                d.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="10" fill="none" stroke="{KINDS[kind][0]}" stroke-width="2"/>')
            d.text(x, y - (18 if kind == "digital" else 12), str(tone), size=15, anchor="middle", bold=True)
    chart.x_axis({}, "frequency in Hz, low to high")
    d.parts.append(f'<circle cx="33" cy="405" r="5" fill="{KINDS["analog"][0]}"/>')
    d.text(50, 410, "multiples of 100 Hz", size=14)
    d.parts.append(f'<circle cx="243" cy="405" r="5" fill="{KINDS["digital"][0]}"/>')
    d.parts.append(f'<circle cx="243" cy="405" r="10" fill="none" stroke="{KINDS["digital"][0]}" stroke-width="2"/>')
    d.text(264, 410, "multiples of 689 Hz", size=14)
    d.text(870, 410, "Unmarked: more multiples of 100, and mixes such as 689 + 100", size=14, anchor="end", color=SOFT)
    return d

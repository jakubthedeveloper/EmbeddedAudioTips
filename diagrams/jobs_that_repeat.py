"""Three things that repeat in DubVoxBox, drawn over 40 ms. Calculated: 64 / 44100 s, 10 ms, and 50 Hz mains."""

import math

from sketch import SOFT, Drawing

SPAN = 40
BLOCK_MS = 64 / 44.1


def draw():
    d = Drawing(
        900, 400,
        "Everything that repeats has a pitch",
        "Three lanes over 40 milliseconds. An audio block every 1.45 ms gives 689 Hz. A knob reading "
        "every 10 ms gives 100 Hz. The 50 Hz mains wave has two peaks in every 20 ms, up and down, "
        "so it gives 50 and 100 Hz. The pitch alone can't tell the knobs from the mains.",
    )
    lanes = (
        (80, "Audio block", "every 1.45 ms", "689 Hz", "digital"),
        (170, "Knob reading", "every 10 ms", "100 Hz", "analog"),
        (260, "Mains", "50 waves a second,\ntwo peaks in each", "50 and 100 Hz", "power"),
    )
    for y, name, note, pitch, _ in lanes:
        d.text(24, y + 22, name, size=15, bold=True)
        d.text(24, y + 42, note, size=14, color=SOFT)
        d.text(876, y + 32, pitch, size=16, bold=True, anchor="end")
    charts = [d.chart(180, y, 740, y + 60, (0, SPAN), (0, 1)) for y, *_ in lanes]
    for chart, step, kind in ((charts[0], BLOCK_MS, "plain"), (charts[1], 10, "plain")):
        chart.x_axis({})
        for n in range(int(SPAN / step + 1e-6) + 1):
            chart.curve([(n * step, 0), (n * step, 0.9)], kind=kind)
    mains = charts[2]
    mains.curve([(t / 4, 0.5 + 0.45 * math.sin(2 * math.pi * t / 4 / 20)) for t in range(SPAN * 4 + 1)], kind="plain")
    mains.x_axis({t: str(t) for t in range(0, SPAN + 1, 10)}, "time in milliseconds")
    for t in (5, 15, 25, 35):
        d.dot(mains.x(t), mains.y(0.95 if t in (5, 25) else 0.05), kind="analog")
    d.text(24, 384, "Two of them give 100 Hz. The pitch alone can't tell the knobs from the mains.", size=14)
    return d

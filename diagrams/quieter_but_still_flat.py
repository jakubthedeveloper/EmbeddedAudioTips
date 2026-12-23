"""A mix that is too loud for the codec, turned down after the codec and before it. Calculated."""

import math

from sketch import SOFT, Drawing

TOO_LOUD = 6
TURN = -10
END_MS = 12


def gain(db):
    return 10 ** (db / 20)


def draw():
    d = Drawing(
        940, 400,
        "A knob after the ceiling can't repair the tops",
        "Three charts of the same tone, calculated. In the program the mix needs 6 dB more than the codec can play. In the codec its "
        "tops are cut off flat at the ceiling. Turned down by 10 dB with a knob after the codec, the wave is smaller but its tops are "
        "still flat. Turned down by 10 dB in the code, before the codec, it stays below the ceiling and the tops are round. This works "
        "if the program itself has room above the ceiling.",
    )
    charts = (
        ("Too loud for the codec", 0, 0, "the tops are cut off flat"),
        ("Knob: 10 dB down, after it", 0, TURN, "smaller, still flat"),
        ("Code: 10 dB down, before it", TURN, 0, "smaller and whole"),
    )
    for number, (title, before, after, note) in enumerate(charts):
        left = 120 + number * 274
        c = d.chart(left, 105, left + 246, 305, (0, END_MS), (-1.15, 1.15))
        d.text(left, 78, title, size=15, bold=True)
        for sign in (1, -1):
            d.wire((left, c.y(sign)), (left + 246, c.y(sign)), kind="power")
        points = []
        for n in range(END_MS * 25 + 1):
            wave = gain(TOO_LOUD + before) * math.sin(2 * math.pi * 250 * n / 25000)
            points.append((n / 25, gain(after) * max(-1, min(1, wave))))
        c.curve(points)
        d.text(left, 336, note, size=15)
        if number == 0:
            d.text(110, c.y(1) + 5, "the codec's\nceiling", anchor="end", color=SOFT)
    d.text(24, 380, "Calculated: a 250 Hz tone, 6 dB too loud. The program needs room above the ceiling, for example float numbers.", color=SOFT)
    return d

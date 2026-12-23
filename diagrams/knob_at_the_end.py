"""A turn that reaches the end of the knob: does the value get there too?

Calculated for a turn over the whole range in 5 seconds that then stays at the end, without
noise. How far RudeBox stops from the end depends on the turn. The formulas are in knob_at_rest.py.
"""

import math

from knob_at_rest import DUBVOXBOX_READING_MS, RUDEBOX_READING_MS, DubVoxBox, RudeBox
from knob_turned_slowly import held
from sketch import SOFT, Drawing

TURN_MS = 5000
START_MS, LONG_MS = 4890, 500


def last_part(box, reading_ms, full):
    """(time, reading, value in use) for the part that is drawn, the values as a part of 255."""
    points = []
    for number in range(int((START_MS + LONG_MS) / reading_ms) + 2):
        time = number * reading_ms
        reading = math.floor(255 * min(1, time / TURN_MS) + 0.5)
        used = 255 * box.next(reading) / full
        if START_MS <= time <= START_MS + LONG_MS:
            points.append((time - START_MS, reading, used))
    return points


def draw():
    rude = last_part(RudeBox(), RUDEBOX_READING_MS, 255)
    dub = last_part(DubVoxBox(), DUBVOXBOX_READING_MS, 1)
    short_by = 255 - rude[-1][2]
    if not 0 < short_by < 2 or dub[-1][2] != 255:
        raise ValueError("the drawing says who reaches the end")
    d = Drawing(
        900, 476,
        "The end of the knob: does the value get there?",
        "Two charts of the end of a turn that takes five seconds. In both the readings climb to 255 and stay there. Left, RudeBox: "
        f"the value in use stops {short_by:.1f} steps short of the end in this example, because the rest is less than "
        "the two steps it waits for. It can be anything below two steps. Right, DubVoxBox: the value reaches "
        "the end exactly, because the place where its dead zone stops, one step before the end, counts as the end. Calculated, without noise.",
    )
    panels = (
        (70, 430, f"RudeBox: stops {short_by:.1f} steps short here", rude),
        (500, 860, "DubVoxBox: arrives exactly", dub),
    )
    for left, right, label, points in panels:
        c = d.chart(left, 100, right, 350, (0, LONG_MS), (245, 256))
        d.text(left, 76, label, size=15, bold=True)
        c.y_axis({247: "247", 249: "249", 251: "251", 253: "253", 255: "255"}, "")
        c.x_axis({0: "0", 100: "100", 200: "200", 300: "300", 400: "400", 500: "500 ms"})
        c.curve(held(points, 1), kind="digital")
        c.curve(held(points, 2), kind="analog")
    d.wire((70, 402), (104, 402), kind="digital")
    d.text(112, 407, "the readings, 255 is the end")
    d.wire((370, 402), (404, 402), kind="analog")
    d.text(412, 407, "the value that the sound uses")
    d.text(24, 440, "Calculated for a turn from end to end in 5 seconds, without noise. "
                    "How far RudeBox stops from the end\ndepends on the turn, but it is always less than two steps.", color=SOFT)
    return d

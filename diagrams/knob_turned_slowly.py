"""A slow turn: RudeBox waits and jumps, DubVoxBox glides.

Calculated for a turn over the whole range in 10 seconds, the slow turn of DubVoxBox
test/test_controls/test_knob_conditioner.cpp, without noise. The formulas are in knob_at_rest.py.
"""

import math

from knob_at_rest import DUBVOXBOX_READING_MS, RUDEBOX_READING_MS, DubVoxBox, RudeBox
from sketch import SOFT, Drawing

TURN_MS = 10000
START_MS, LONG_MS = 4000, 500


def turn(box, reading_ms):
    """(time, reading, value in use) for the part that is drawn, the time from its start."""
    points = []
    for number in range(int((START_MS + LONG_MS) / reading_ms) + 1):
        time = number * reading_ms
        reading = math.floor(255 * time / TURN_MS + 0.5)
        used = box.next(reading)
        if isinstance(box, DubVoxBox):
            used = 255 * used
        if time >= START_MS:
            points.append((time - START_MS, reading, used))
    return points


def held(points, column):
    """Each value holds until the next reading."""
    line = []
    for now, after in zip(points, points[1:]):
        line += [(now[0], now[column]), (after[0], now[column])]
    return line


def draw():
    d = Drawing(
        900, 460,
        "A slow turn, seen up close",
        "Two charts of the same half second of a slow turn, ten seconds from end to end. In both the "
        "readings climb in stairs of one step, about 25 a second. Left, RudeBox: the value in use stands, "
        "then jumps by two steps, about every 80 ms. Each jump would change the pitch by about 45 cents, almost half "
        "a semitone. Right, DubVoxBox: the value in use climbs in an almost straight line, by less than half "
        "a step at a time, and stays about two steps behind the readings. Calculated, without noise.",
    )
    panels = (
        (70, 430, "RudeBox: waits, then jumps two steps", RudeBox(), RUDEBOX_READING_MS),
        (500, 860, "DubVoxBox: follows in small steps", DubVoxBox(), DUBVOXBOX_READING_MS),
    )
    for left, right, label, box, reading_ms in panels:
        points = turn(box, reading_ms)
        c = d.chart(left, 100, right, 350, (0, LONG_MS), (98, 116))
        d.text(left, 76, label, size=15, bold=True)
        c.y_axis({100: "100", 105: "105", 110: "110", 115: "115"}, "")
        c.x_axis({0: "0", 100: "100", 200: "200", 300: "300", 400: "400", 500: "500 ms"})
        c.curve(held(points, 1), kind="digital")
        c.curve(held(points, 2), kind="analog")
    d.wire((70, 402), (104, 402), kind="digital")
    d.text(112, 407, "the readings, 0 to 255")
    d.wire((330, 402), (364, 402), kind="analog")
    d.text(372, 407, "the value that the sound uses")
    d.text(24, 440, "Calculated for a turn from end to end in 10 seconds, without noise.", color=SOFT)
    return d

"""How to measure the delay of a box with two channels of any recorder. General method, an illustration.

The example, 7.74 ms, is DubVoxBox (docs/device/stage-2.md), where it was measured in another way:
the analog voice and its late copy in one recording (docs/hardware-testing.md).
"""

import math

from sketch import KINDS, PANEL, RULE, SOFT, Drawing


def click(d, x, y, height=26):
    """A click that starts exactly at x."""
    points = [(x - 34, y), (x, y)]
    for step in range(1, 61):
        points.append((x + step * 0.8, y - height * math.sin(step * 0.55) * math.exp(-step / 14)))
    d.wire(*points, (x + 54, y), kind="analog")


def track(d, left, right, y, label, start):
    d.parts.append(f'<rect x="{left}" y="{y - 34}" width="{right - left}" height="68" rx="4" fill="{PANEL}" stroke="{RULE}"/>')
    d.wire((left + 6, y), (start - 34, y), kind="analog")
    click(d, start, y)
    d.wire((start + 54, y), (right - 6, y), kind="analog")
    d.text(left + 8, y - 16, label, color=SOFT)


def half(d, left, title, with_box, result):
    d.text(left, 72, title, size=15, bold=True)
    d.box(left + 50, 160, 100, 118, "player", "headphone\nsocket, same\nclick on both")
    d.box(left + 340, 160, 104, 118, "recorder", "two inputs,\ntwo tracks")
    d.wire((left + 100, 122), (left + 288, 122), kind="analog", arrow=True)
    d.text(left + 106, 114, "left")
    d.text(left + 282, 114, "input 1", anchor="end")
    if with_box:
        d.wire((left + 100, 196), (left + 146, 196), kind="analog", arrow=True)
        d.box(left + 190, 196, 86, 46, "your box", kind="digital")
        d.text(left + 237, 186, "line out")
        d.wire((left + 233, 196), (left + 288, 196), kind="analog", arrow=True)
    else:
        d.wire((left + 100, 196), (left + 288, 196), kind="analog", arrow=True)
    d.text(left + 106, 188, "right")
    d.text(left + 282, 188 if not with_box else 216, "input 2", anchor="end")
    right = left + 392
    first = left + 150
    second = first + (110 if with_box else 0)
    track(d, left, right, 278, "track 1", first)
    track(d, left, right, 354, "track 2", second)
    for x in {first, second}:
        d.wire((x, 240), (x, 404), kind="power")
    if with_box:
        d.wire(((first + second) / 2, 400), (first + 2, 400), arrow=True)
        d.wire(((first + second) / 2, 400), (second - 2, 400), arrow=True)
    d.text((first + second) / 2, 426, result, anchor="middle", bold=True)


def draw():
    d = Drawing(
        900, 518,
        "Two tracks, one click",
        "Two tests side by side. First without the box: the headphone socket of a player sends the same click left and right, over a cable with one stereo plug and two mono plugs, straight to "
        "inputs 1 and 2 of a recorder. In the recording both clicks start at the same moment, so the difference is 0. "
        "Then with the box: left still goes straight to input 1, right goes through the box, from its line output, to input 2. The click on "
        "track 2 starts later, and the distance from start to start is the delay of the box. The delay of the player and "
        "of the recorder is the same on both tracks and drops out. Turn everything down before you connect or change a cable, then bring it up slowly. An illustration, not a real recording.",
    )
    half(d, 24, "1. Without the box", False, "0: the test works")
    half(d, 484, "2. With the box", True, "the delay of your box")
    d.wire((450, 58), (450, 436), kind="digital")
    d.text(24, 462, "Measure from the start of one click to the start of the other, not from peak to peak.")
    d.text(24, 482, "The cable has one stereo plug for the player and two mono plugs. An illustration, not a real recording.", color=SOFT)
    d.text(24, 502, "Turn everything down before you connect or change a cable, then bring it up slowly.", bold=True)
    return d

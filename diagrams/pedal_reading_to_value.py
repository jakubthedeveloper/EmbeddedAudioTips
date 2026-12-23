"""The pedal's readings and the value the program makes of them.

DubVoxBox docs/analog/README.md (Pedal input), lib/fx_core/src/fx_config.h and controls/knob_conditioner.cpp.
"""

from sketch import GLOW, INK, SILVER, SOFT, Drawing

HEEL, TOE, EMPTY = 75, 196, 255  # measured
LOW, HIGH = 78 + 1, 192 - 1  # the ends in the program, with its dead zone of one step


def draw():
    d = Drawing(
        900, 470,
        "An empty jack lands on the same flat line as the toe",
        "Chart of the value for the echo against the reading of the converter, 0 to 255. The heel all the way down "
        "reads 75 and gives 0. The toe all the way down reads 196 and gives 1. In between the value rises in a straight "
        "line, which starts and ends a few steps inside the pedal's travel. Above it the value stays at 1. An empty "
        "jack reads 255, so it gives 1 as well. No pedal position reads between 196 and 255. The three readings are "
        "measured in DubVoxBox with an M-Audio EX-P, sensitivity knob at minimum. The line is what the program "
        "calculates.",
    )
    c = d.chart(150, 130, 830, 330, (0, 255), (0, 1))
    for low, high, color in ((HEEL, TOE, GLOW), (TOE, EMPTY, SILVER)):
        d.parts.append(
            f'<rect x="{c.x(low):g}" y="{c.top}" width="{c.x(high) - c.x(low):g}" '
            f'height="{c.bottom - c.top}" fill="{color}" opacity="0.6"/>'
        )
    c.y_axis({0: "0, no new echo", 1: "1, full"}, "")
    c.x_axis({}, "")
    c.curve([(0, 0), (LOW, 0), (HIGH, 1), (EMPTY, 1)])
    for reading, value, name, anchor in (
        (HEEL, 0, "Heel down", "end"), (TOE, 1, "Toe down", "middle"), (EMPTY, 1, "Empty jack", "middle"),
    ):
        x, y = c.x(reading), c.y(value)
        d.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="7" fill="{INK}"/>')
        d.text(x, c.bottom + 24, str(reading), size=16, anchor="middle", bold=True)
        d.text(x if anchor == "middle" else x - 4, y - 18, name, size=16, anchor=anchor, bold=True)
    d.text(c.left, c.bottom + 24, "0", anchor="middle", color=SOFT)
    d.text((c.x(HEEL) + c.x(TOE)) / 2, c.bottom + 24, "the pedal's travel", anchor="middle", color=SOFT)
    d.text(24, 76, "Value for the echo", color=SOFT)
    d.text(c.right, c.bottom + 52, "reading of the converter", anchor="end", color=SOFT)
    d.text(24, 420, "75, 196 and 255: measured in my box with an M-Audio EX-P, sensitivity knob at minimum.\n"
           "The line: what the program calculates. It starts and ends a few steps inside the pedal's travel.", color=SOFT)
    return d

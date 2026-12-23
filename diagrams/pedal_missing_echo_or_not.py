"""Two readings of an empty pedal jack and what they do to the echo.

DubVoxBox SPEC.md sections 2 and 4, docs/analog/README.md (Pedal input). The second row was not built.
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 420,
        "No pedal plugged in: what should the box do?",
        "Two rows. In both, the voice goes through the SEND knob and is then multiplied by the pedal value before the "
        "echo. First row, my box: the pull-up lifts the empty jack to 255, the pedal value is 1, and the echo gets as "
        "much as SEND allows, never more. Second row, not built, worked out from the circuit: the jack's extra contact "
        "joins the empty tip to ground, the reading is 0, the pedal value is 0, and the echo gets nothing, wherever "
        "SEND stands. In both rows the direct voice and the reverb don't depend on the pedal.",
    )
    rows = (
        (134, "My box: the pull-up lifts the empty tip", "Reads 255", "pedal value 1", "SEND × 1",
         "never more than\nthe knob allows", "Echo works", "SEND sets how much", "analog"),
        (278, "Not like this: the jack's extra contact joins the empty tip to ground", "Reads 0", "pedal value 0",
         "SEND × 0", "nothing gets\nthrough", "No echo", "SEND does nothing", "digital"),
    )
    for y, name, reading, value, product, note, result, effect, kind in rows:
        d.text(24, y - 58, name, size=16, bold=True)
        d.box(104, y, 160, 70, "Empty jack", "no pedal", kind="plain")
        d.wire((184, y), (228, y), kind=kind, arrow=True)
        d.box(310, y, 160, 70, reading, value, kind=kind)
        d.wire((390, y), (434, y), kind=kind, arrow=True)
        d.box(524, y, 176, 78, product, note, kind=kind)
        d.wire((612, y), (656, y), kind=kind, arrow=True)
        d.box(762, y, 208, 70, result, effect, kind=kind)
    d.text(24, 366, "SEND: the knob that sets how much of the voice goes into the echo.\n"
           "The direct voice and the reverb don't depend on the pedal. The second row was not built.", color=SOFT)
    return d

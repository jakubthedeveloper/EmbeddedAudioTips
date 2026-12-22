"""DubVoxBox's start-up self check, before and after commit f854f50. An illustration: the slide is not to scale."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 400,
        "Test one copy, play with a fresh one",
        "Effect level over time. Before: the self-check runs at maximum, and when the box starts to "
        "play the effects slide down from maximum to zero, so early sound gets echo and reverb. Now: the "
        "effects are built again after the self-check and start at zero.",
    )
    start = 0.5
    for y, title, points, note in (
        (95, "Before", [(0, 1), (start, 1), (start + 0.36, 0), (1, 0)], "echo and reverb\nnobody asked for"),
        (240, "Now", [(0, 1), (start, 1), (start, 0), (1, 0)], "at zero until the\nknobs are read"),
    ):
        d.text(24, y + 40, title, size=15, bold=True)
        chart = d.chart(150, y, 860, y + 80, (0, 1), (0, 1.1))
        chart.y_axis({0: "zero", 1: "max"}, "")
        chart.curve(points, kind="analog")
        d.wire((chart.x(start), y - 12), (chart.x(start), y + 92), kind="power")
        d.text(chart.x(start / 2), y + 40, "self-check, fed with silence", size=14, anchor="middle")
        d.text(chart.x(0.86), y + 24, note, size=14, anchor="middle")
    d.text(505, 74, "the box starts to play", size=14, anchor="middle")
    d.text(505, 350, "built again here", size=14, anchor="middle")
    d.text(24, 384, "Level of the effects. Illustration, not to scale.", size=14, color=SOFT)
    return d

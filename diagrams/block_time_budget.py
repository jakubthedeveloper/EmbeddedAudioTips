"""How much of its time a block uses, measured on DubVoxBox. From tasks/D09-steady-cpu-load.md.

The firmware reports only the slowest block of each half second. "Usual" is the median of
those reports and "worst" is the highest one.
"""

from sketch import INK, ON_FILL, SOFT, Drawing

BARS = (
    (1, 80, "usual", "power"),
    (2, 94, "worst", "power"),
    (4, 92, "usual", "analog"),
    (5, 105, "worst", "analog"),
    (6, 129, "worst, while\nturning TIME", "analog"),
)


def draw():
    d = Drawing(
        900, 460,
        "What the fix costs: the time each block takes",
        "Bars of the time that the slowest block of a half second takes, as a percentage of the 1.45 "
        "milliseconds it has. Without the fix: usually 80, at worst 94. With the fix: usually 92, at worst "
        "105, and 129 while the TIME knob is turned. The limit is 100.",
    )
    d.text(24, 58, "Measured on the box: the slowest block of each half second", size=14, color=SOFT)
    chart = d.chart(70, 110, 860, 320, (0.2, 6.8), (0, 140))
    chart.y_axis({v: f"{v} %" for v in (0, 50, 100)}, "Part of the 1.45 ms that a block has")
    for x, value, _, kind in BARS:
        chart.bar(x, value, kind=kind, width=62)
        d.text(chart.x(x), chart.y(40), f"{value} %", size=15, anchor="middle", bold=True, color=ON_FILL[kind])
    chart.x_axis({x: label for x, _, label, _ in BARS})
    d.wire((chart.left, chart.y(100)), (chart.right, chart.y(100)), kind="power")
    d.text(chart.x(3), chart.y(100) - 24, "the next block\narrives here", size=14, anchor="middle", color=INK)
    d.text(chart.x(1.5), 392, "without the fix", bold=True, anchor="middle")
    d.text(chart.x(5), 392, "with the fix", bold=True, anchor="middle")
    d.text(24, 422, "No gaps were heard or counted: finished blocks waiting in line covered the late ones.", size=14)
    d.text(24, 444, "TIME was not turned in the test without the fix.", size=14, color=SOFT)
    return d

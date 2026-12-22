"""The hum with three firmwares, measured in one series on 2026-12-20.

Numbers from the round 1 table in DubVoxBox tasks/D09-steady-cpu-load.md. Its last row
is the loop that shipped; the build of round 3 gave the same two lines again.
"""

from sketch import SOFT, Drawing

FIRMWARES = (("no fix", "power"), ("trial:\nbusy tasks", "digital"), ("final:\nidle callback", "analog"))
GROUPS = (
    ("689 Hz: the audio blocks", (-42.3, -57.5, -82.1)),
    ("100 Hz: probably the knob scan", (-46.5, -87.8, -57.3)),
    ("all noise together", (-37.9, -50.2, -48.8)),
)


def draw():
    d = Drawing(
        900, 480,
        "The same hum with three firmwares",
        "Bars of measured level in dBFS. 689 Hz: no fix -42.3, busy tasks -57.5, final -82.1. "
        "100 Hz: -46.5, -87.8, -57.3. All noise together: -37.9, -50.2, -48.8.",
    )
    d.text(24, 58, "Measured at the box output through a mixer, VOLUME full, one series of recordings", size=13, color=SOFT)
    chart = d.chart(70, 115, 870, 365, (0, 12), (-100, -30))
    chart.y_axis({level: f"{level}".replace("-", "\u2212") for level in range(-90, -20, 20)}, "Level in dBFS (a lower bar is quieter)")
    ticks = {}
    for group, (name, levels) in enumerate(GROUPS):
        for column, ((firmware, kind), level) in enumerate(zip(FIRMWARES, levels)):
            x = group * 4 + 1 + column
            chart.bar(x, level, f"{level}".replace("-", "\u2212"), kind=kind, width=44)
            ticks[x] = firmware
        d.text(chart.x(group * 4 + 2), 435, name, size=14, anchor="middle", bold=True)
    chart.x_axis(ticks)
    return d

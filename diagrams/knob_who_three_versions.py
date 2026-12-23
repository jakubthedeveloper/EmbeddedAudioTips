"""Three versions of the hum fix, with no clear winner in the numbers.

Round 1 table in DubVoxBox tasks/D09-steady-cpu-load.md, one series of recordings, VOLUME full.
"""

from sketch import SOFT, Drawing

GROUPS = (
    ("the 689 Hz tone", (-59.6, -57.5, -82.1)),
    ("the 100 Hz tone", (-61.6, -87.8, -57.3)),
    ("all noise together", (-50.5, -50.2, -48.8)),
)


def draw():
    d = Drawing(
        900, 545,
        "Three versions, and no clear winner",
        "Bars of measured level in dBFS for three versions of a program that make a hum quieter. The 689 Hz tone: A -59.6, "
        "B -57.5, C -82.1, so C is the quietest. The 100 Hz tone: A -61.6, B -87.8, C -57.3, so B is the quietest. "
        "All noise together: A -50.5, B -50.2, C -48.8, almost the same. A repeat agreed within 0.5 dB, so A "
        "and B are equal there. By ear I chose C, because the 689 Hz tone annoyed me most. While the processor waits, A calls an "
        "empty function, B does useless work and C counts to 1,000. B also needs the watchdog timers off. Without a fix: 689 Hz "
        "-42.3, 100 Hz -46.5, all noise -37.9. Measured in one series, with VOLUME full.",
    )
    d.text(24, 60, "Blue: clearly the quietest in its group. A repeat agreed within 0.5 dB, so A and B are equal in all noise.\n"
           "By ear I chose C: the 689 Hz tone annoyed me most.", color=SOFT)
    chart = d.chart(70, 140, 870, 390, (0, 12), (-100, -30))
    chart.y_axis({level: f"\u2212{-level}" for level in range(-90, -20, 20)}, "Level in dBFS (a lower bar is quieter)")
    ticks = {}
    for group, (name, levels) in enumerate(GROUPS):
        for column, level in enumerate(levels):
            x = group * 4 + 1 + column
            chart.bar(x, level, f"\u2212{-level}", kind="analog" if group < 2 and level == min(levels) else "digital", width=44)
            ticks[x] = "ABC"[column]
        d.text(chart.x(group * 4 + 2), 440, name, anchor="middle", bold=True)
    chart.x_axis(ticks)
    d.text(24, 478, "While the processor waits: A calls an empty function, B does useless work, C counts to 1,000.\n"
           "B also needs the watchdog timers off.\n"
           "Without a fix: 689 Hz \u221242.3, 100 Hz \u221246.5, all noise \u221237.9. Measured in one series, with VOLUME full.", color=SOFT)
    return d

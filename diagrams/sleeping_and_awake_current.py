"""Why sleep makes a tone: an illustration, not a measurement.

One block is 64 frames at 44.1 kHz (1.45 ms) and the slowest block of a half second usually
took about 80 % of that before the fix, both from DubVoxBox tasks/D09-steady-cpu-load.md. The current was
never measured, so its axis has no numbers.
"""

from sketch import SOFT, Drawing

BLOCK_MS = 64 / 44.1
BLOCKS = 5
WORK = 0.8


def steps(low, high):
    points = []
    for block in range(BLOCKS):
        start = block * BLOCK_MS
        points += [(start, low), (start, high), (start + WORK * BLOCK_MS, high), (start + WORK * BLOCK_MS, low)]
    return points + [(BLOCKS * BLOCK_MS, low)]


def draw():
    d = Drawing(
        900, 470,
        "A processor that naps draws its current in pulses",
        "An illustration of supply current over five audio blocks. Above, the core works, then "
        "sleeps until the next block, so the current drops once in every block. Below, the core "
        "stays awake while it waits, so the current is almost steady.",
    )
    d.text(24, 58, "Illustration of the idea, not a measurement", size=14, color=SOFT)
    ticks = {block * BLOCK_MS: f"{block * BLOCK_MS:.2f}" if block else "0" for block in range(BLOCKS + 1)}
    for top, label, low, waiting in (
        (120, "Supply current, core sleeps while it waits", 0.15, "sleeps"),
        (300, "Supply current, core stays awake while it waits", 0.74, "waits awake"),
    ):
        chart = d.chart(60, top, 860, top + 105, (0, BLOCKS * BLOCK_MS), (0, 1))
        chart.y_axis({}, label)
        chart.curve(steps(low, 0.8), kind="analog")
        chart.x_axis(ticks, "time in milliseconds: one audio block every 1.45 ms" if top == 300 else "")
        d.text(chart.x(WORK / 2 * BLOCK_MS), chart.y(0.88), "works", size=14, anchor="middle")
        d.text(chart.x((1 + WORK) / 2 * BLOCK_MS), chart.y(0.88), waiting, size=14, anchor="middle")
    return d

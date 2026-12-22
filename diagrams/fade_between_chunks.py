"""Why Samplotron's short fade could be missed, and what the new one does.

Calculated from the code: the output takes 128 samples at a time (2.9 ms), the old fade
followed the clock for 1.2 ms, the new one counts 265 samples (6 ms).
"""

from sketch import SOFT, Drawing

CHUNK = 128 / 44.1
HIT = 3.3
SPAN = 13.2


def draw():
    d = Drawing(
        900, 440,
        "A fade that nobody hears",
        "Loudness of the old sound over 13 milliseconds, with a line every 2.9 ms where the output "
        "takes a chunk. The first fade, 1.2 ms long, starts and ends between two lines, so the sound that goes "
        "out is cut at the next line. Now the fade counts samples, so it goes out over 6 ms.",
    )
    pick = 2 * CHUNK
    lanes = (
        (100, "First fade: in the program", "the fade runs by the clock, 1.2 ms",
         [(0, 1), (HIT, 1), (HIT + 1.2, 0), (SPAN, 0)], "plain"),
        (200, "First fade: what goes out", "the fade is missed, so it is a cut",
         [(0, 1), (pick, 1), (pick, 0), (SPAN, 0)], "power"),
        (300, "Now: what goes out", "the fade counts samples, 6 ms",
         [(0, 1), (pick, 1), (pick + 6, 0), (SPAN, 0)], "analog"),
    )
    for y, title, note, points, kind in lanes:
        d.text(24, y + 22, title, size=14, bold=True)
        d.text(24, y + 42, note, size=14, color=SOFT)
        chart = d.chart(270, y, 870, y + 55, (0, SPAN), (0, 1.05))
        chart.x_axis({})
        chart.curve(points, kind="analog" if kind != "plain" else "plain")
    for n in range(5):
        x = chart.x(n * CHUNK)
        d.wire((x, 88), (x, 362), kind="power")
        d.text(x, 380, f"{n * CHUNK:.1f}" if n else "0", size=14, anchor="middle", color=SOFT)
    d.text(870, 400, "time in milliseconds", size=14, anchor="end", color=SOFT)
    d.text(chart.x(HIT), 78, "second hit", size=14, anchor="middle")
    d.wire((chart.x(HIT), 84), (chart.x(HIT), 98), arrow=True)
    d.text(24, 424, "Dotted lines: the output takes the next chunk of sound. Calculated from the code.",
           size=14, color=SOFT)
    return d

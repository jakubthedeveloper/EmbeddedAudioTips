"""Time for each second of a fading reverb, without and with rounding to zero, measured on a computer.

DubVoxBox, tools/bench.sh, case "tail" (tasks/T06-host-performance-check.md), run again on the version before commit
2c310f4 and on that commit, with a line added that prints every second. Nanoseconds per sample, the fastest of five
runs for each second. The project's own runs gave the same picture: slowest second 1,122 before and 80 after.
"""

from sketch import KINDS, SOFT, Drawing

VOICE = 65.4  # ns per sample of the case "typical" before the change
WITHOUT = (
    125.8, 168.6, 172.2, 168.5, 169.4, 171.5, 169.3, 168.9, 167.6, 169.5, 169.9, 172.8, 171.2, 169.4, 169.4,
    168.4, 170.1, 170.4, 169.1, 168.3, 171.0, 170.7, 181.8, 512.7, 1091.6, 1110.5, 1086.4, 1068.6, 1024.7, 997.5,
)
WITH = (
    79.8, 75.9, 75.9, 75.7, 77.1, 76.5, 76.2, 77.3, 75.4, 75.6, 76.1, 75.6, 76.9, 75.2, 75.8,
    75.5, 75.6, 75.4, 74.8, 76.5, 75.8, 76.4, 74.8, 74.9, 76.1, 75.3, 76.0, 74.5, 75.5, 76.4,
)


def steps(values):
    """Each second as a flat piece, so that the line shows what was measured."""
    return [point for n, v in enumerate(values) for point in ((n, v / VOICE), (n + 1, v / VOICE))]


def draw():
    d = Drawing(
        900, 500,
        "A reverb too quiet to hear takes the most work",
        "Time that a computer needs for each second of a fading reverb, compared with a steady voice, over 30 "
        "seconds after the voice stops. Without rounding it takes about 2.6 times as long from the second second "
        "on, because the filters are stuck at tiny numbers, and about 17 times as long from second 24 on, when the "
        "reverb is stuck too. With tiny numbers rounded to zero it stays at about 1.2 times all the "
        "way, like a voice with the rounding. From about second 4 the sound is too quiet for a 16-bit output, so none of this can be heard. Measured on a "
        "computer with an early version of the effect, not on the ESP32.",
    )
    d.text(24, 60, "Measured on a computer, not on the ESP32. An early version of my echo and reverb.", color=SOFT)
    chart = d.chart(76, 122, 870, 420, (0, 30), (0, 18))
    chart.y_axis({0: "0", 1: "1", 5: "5", 10: "10", 15: "15"}, "Time needed (1 = a steady voice, without rounding)")
    chart.x_axis({n: str(n) for n in range(0, 31, 5)}, "seconds after the voice stops")
    chart.curve(steps(WITHOUT), kind="analog")
    chart.curve(steps(WITH), kind="digital")
    d.text(chart.x(23.4), chart.y(16.7), "the reverb is stuck too:\n17 times", anchor="end",
           bold=True, color=KINDS["analog"][0])
    d.text(chart.x(11), chart.y(3.4), "the filters are stuck: 2.6 times", bold=True, color=KINDS["analog"][0])
    d.wire((chart.x(4), chart.y(12.4)), (chart.x(4), chart.y(3.1)), kind="plain", arrow=True)
    d.text(chart.x(4) - 8, chart.y(13.9), "from here on too quiet\nfor a 16-bit output (calculated)")
    d.wire((24, 474), (64, 474), kind="analog")
    d.text(74, 479, "without rounding")
    d.wire((250, 474), (290, 474), kind="digital")
    d.text(300, 479, "with tiny numbers rounded to zero: 1.2 times, like a voice with rounding")
    return d

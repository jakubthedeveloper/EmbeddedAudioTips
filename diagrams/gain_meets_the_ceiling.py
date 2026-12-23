"""What +23 dB in the code would do to a drum sample. Calculated, the hits are examples.

A peak above 0 dBFS is held at 0 dBFS by the limiter, as in Samplotron's
src/sampler_mixer.cpp.
"""

from sketch import ON_FILL, SOFT, Drawing

GAIN = 23
HITS = (("hard hit", -1), ("softer hit", -12), ("ghost note", -24))


def minus(value):
    return f"−{-value}" if value < 0 else str(value)


def draw():
    d = Drawing(
        900, 420,
        "Turned up in the code: the quiet hits grow, the loud ones can't",
        "Bars of three drum hits, in the file and with 23 dB added in the code. The hard hit goes from -1 to "
        "0 dBFS, the softer hit from -12 to 0 and the ghost note from -24 to -1. Nothing can go above 0 dBFS, "
        "so all three end up almost equally loud.",
    )
    for left, title, gain in ((85, "In the file", 0), (515, f"With {GAIN} dB added in the code", GAIN)):
        chart = d.chart(left, 125, left + 350, 330, (-0.5, 2.5), (-40, 0))
        d.text(left, 72, title, size=15, bold=True)
        chart.y_axis({0: "0", -10: "−10", -20: "−20", -30: "−30"}, "")
        chart.x_axis({n: name for n, (name, _) in enumerate(HITS)})
        for n, (_, level) in enumerate(HITS):
            result = min(level + gain, 0)
            chart.bar(n, result, kind="analog" if gain else "digital", width=56)
            d.text(chart.x(n), chart.y(result) + 24, minus(result), size=15, anchor="middle", bold=True, color=ON_FILL["analog" if gain else "digital"])
        d.wire((left, chart.top), (left + 350, chart.top), kind="power")
        d.text(left + 350, 92, "0 dBFS: the ceiling", size=14, anchor="end", color=SOFT)
    d.text(24, 392, "Peaks in dBFS, calculated. The three hits are examples. A limiter stops them at the ceiling.",
           size=14, color=SOFT)
    return d

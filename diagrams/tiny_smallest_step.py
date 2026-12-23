"""Why a fading number gets stuck above zero: 9 smallest steps, multiplied by 0.7 again and again.

Calculated in C with 32-bit float (the same rounding rule as IEEE 754): 9 6 4 3 2 1 1 1 1 1.
"""

from sketch import KINDS, SOFT, Drawing

STEPS = (9, 6, 4, 3, 2, 1, 1, 1, 1, 1)
EXACT = ("", "6.3", "4.2", "2.8", "2.1", "1.4", "0.7", "0.7", "0.7", "0.7")


def draw():
    d = Drawing(
        900, 460,
        "The last step before zero is never taken",
        "An echo at the very end of its life. Each repeat should be 0.7 of the one before, but down here a number "
        "can only be a whole number of the smallest steps, about 1.4e-45 each. Nine steps become 6, 4, 3, 2 and 1. "
        "Then 0.7 of one step is rounded back to one step, and the echo repeats it forever. Calculated.",
    )
    d.text(24, 60, "The end of an echo. Each repeat should be 0.7 of the one before. Calculated.", color=SOFT)
    chart = d.chart(76, 116, 870, 360, (-0.6, 9.6), (0, 10))
    chart.y_axis({0: "0", 2: "2", 4: "4", 6: "6", 8: "8"}, "Size, in the smallest steps that a float has")
    chart.x_axis({})
    for n, value in enumerate(STEPS):
        chart.bar(n, value, kind="analog" if n >= 5 else "digital", width=44)
        d.text(chart.x(n), chart.y(value) - 9, str(value), size=16, anchor="middle", bold=True)
        if EXACT[n]:
            d.text(chart.x(n), chart.bottom + 20, EXACT[n], anchor="middle", color=SOFT)
    d.text(chart.x(0), chart.bottom + 20, "0.7 of the last:", anchor="middle", color=SOFT)
    d.text(chart.x(7), chart.y(5.4), "stuck: 0.7 of one step\nis rounded back to one step", anchor="middle",
           bold=True, color=KINDS["analog"][0])
    d.text(24, 418, "Under each bar stands 0.7 of the bar before it. The bar is the nearest whole step, and that is what "
           "gets stored.", color=SOFT)
    d.text(24, 440, "One step is about 1.4e-45: a decimal point, 44 zeros and then 14.", color=SOFT)
    return d

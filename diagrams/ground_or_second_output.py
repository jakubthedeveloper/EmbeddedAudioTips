"""Voltage on the two contacts of each output. An illustration, except the 5 V supply, which is in the board's schematic."""

import math

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 400,
        "One contact stands still, or both move",
        "Two charts of voltage against the board's ground, marked as an illustration. At the headphone socket the "
        "tip moves up and down around zero and the sleeve stays at zero, because it is ground. At the speaker "
        "terminals both contacts move in opposite directions around a point halfway to the 5 volt supply, and "
        "neither of them is at ground.",
    )
    span = [i / 100 for i in range(201)]
    wave = lambda t: math.sin(2 * math.pi * t)
    for left, title in ((70, "Headphone socket"), (520, "Speaker terminals")):
        chart = d.chart(left, 105, left + 350, 325, (0, 2), (-1.6, 5.4))
        d.text(left, 72, title, size=16, bold=True)
        chart.y_axis({0: "0 V", 5: "5 V"}, "")
        if left == 70:
            chart.curve([(t, 1.2 * wave(t)) for t in span])
            chart.curve([(0, 0), (2, 0)], kind="digital")
            d.text(chart.x(0.25), chart.y(1.2) - 12, "tip: the sound", anchor="middle")
            d.text(chart.x(0.75), chart.y(0) - 14, "sleeve: ground", anchor="middle")
        else:
            chart.curve([(t, 2.5 + 2.2 * wave(t)) for t in span])
            chart.curve([(t, 2.5 - 2.2 * wave(t)) for t in span], kind="digital")
            d.text(chart.x(0.25), chart.y(5) - 9, "terminal 1", anchor="middle")
            d.text(chart.x(0.75), chart.y(5) - 9, "terminal 2", anchor="middle")
            d.text(chart.x(2), chart.y(0) + 24, "ground is not on the connector", anchor="end")
    d.text(24, 380, "An illustration. Voltage against the board's ground. The fast switching of the amplifiers is left out.", color=SOFT)
    return d

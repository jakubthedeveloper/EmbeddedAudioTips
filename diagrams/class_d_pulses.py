"""How a Class-D output carries a wave as pulses. Calculated for the picture; a real amplifier makes far more pulses."""

import math

from sketch import SOFT, Drawing

PULSES = 26


def wave(t):
    return math.sin(2 * math.pi * t)


def draw():
    d = Drawing(
        900, 380,
        "What comes out of a Class-D amplifier",
        "Two charts, marked as an illustration. Above, one slow wave of sound. Below, the same wave as one speaker "
        "terminal carries it: pulses that are always fully on or fully off, wide where the wave is high and "
        "narrow where it is low.",
    )
    sound = d.chart(150, 65, 870, 165, (0, 1), (-1.1, 1.1))
    sound.y_axis({0: ""}, "")
    sound.curve([(i / 200, wave(i / 200)) for i in range(201)])
    d.text(24, 110, "The sound", size=15, bold=True)

    pulses = d.chart(150, 205, 870, 305, (0, 1), (-0.05, 1.05))
    pulses.y_axis({0: "off", 1: "on"}, "")
    points = [(0, 0)]
    for n in range(PULSES):
        middle = (n + 0.5) / PULSES
        half = (0.5 + 0.38 * wave(middle)) / PULSES / 2
        points += [(middle - half, 0), (middle - half, 1), (middle + half, 1), (middle + half, 0)]
    pulses.curve(points + [(1, 0)], kind="plain")
    d.text(24, 245, "One speaker\nterminal", size=15, bold=True)
    d.text(pulses.x(0.25), 332, "wide pulses: high", anchor="middle")
    d.text(pulses.x(0.75), 332, "narrow pulses: low", anchor="middle")
    d.text(24, 364, "An illustration. A real amplifier makes far more pulses in one wave.", color=SOFT)
    return d

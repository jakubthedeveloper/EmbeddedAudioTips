"""What a drum loop does when a second sound joins: divided by the number of sounds, or added in full. Calculated example."""

import math

from sketch import FILLS, KINDS, RULE, SILVER, SOFT, Drawing

LOOP = 0.6  # height of the strongest hits of the loop, 1 is the ceiling
PAD = 0.35
START, END = 1.0, 3.0  # the file of the second sound
LENGTH = 4.0


def loop(t):
    step = int(t / 0.25)
    strength = (1, 0.35, 0.75, 0.35)[step % 4]
    return LOOP * strength * math.exp(-(t - step * 0.25) / 0.06)


def pad(t):
    return PAD * math.exp(-(t - START) / 0.16) if START <= t < END else 0


def divided(t):
    return loop(t) / (2 if START <= t < END else 1)


def draw():
    d = Drawing(
        900, 520,
        "A silent sound still turns the loop down",
        "Three rows over 4 seconds, an example, calculated. A pad hit starts at 1 second and has died away by 2 seconds, but its file goes on, "
        "silent, until 3 seconds. Divided by the number of sounds, the drum loop drops to half from 1 to 3 seconds, also while the pad "
        "is silent. Added at full level, the loop stays the same all the time. The sum of both fits below the ceiling here.",
    )
    d.text(24, 58, "An example, calculated.", color=SOFT)
    rows = (
        (84, "Pad hit", pad, "digital"),
        (206, "Loop,\ndivided by the\nnumber of\nsounds", divided, "digital"),
        (328, "Loop, added\nat full level", loop, "analog"),
    )
    chart = None
    for top, name, function, kind in rows:
        c = d.chart(150, top, 870, top + 100, (0, LENGTH), (-0.66, 0.66))
        chart = c
        if function is not loop:
            x = c.x(START)
            d.parts.append(f'<rect x="{x:g}" y="{top}" width="{c.x(END) - x:g}" height="100" fill="{SILVER}"/>')
        lines = name.count("\n")
        d.text(24, top + 55 - lines * 9, name, size=15, bold=True)
        steps = 1600
        times = [LENGTH * n / steps for n in range(steps)]
        path = [f"{c.x(t):.1f},{c.y(function(t)):.1f}" for t in times]
        path += [f"{c.x(t):.1f},{c.y(-function(t)):.1f}" for t in reversed(times)]
        d.parts.append(f'<path d="M{c.left},{c.y(0):g}H{c.right}" stroke="{RULE}" stroke-width="1.5"/>')
        d.parts.append(f'<polygon points="{" ".join(path)}" fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.2"/>')
    d.text(chart.x(1.62), 126, "silent, but the file still plays", size=15)
    d.text(chart.x(START) + 6, 222, "half as high", size=15)
    d.text(chart.x(END) + 14, 222, "back up", size=15)
    chart.x_axis({n: f"{n} s" for n in range(5)})
    d.text(24, 486, "Both sounds together fit below the ceiling, so nothing had to be turned down.", size=15)
    return d

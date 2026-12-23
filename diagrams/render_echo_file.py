"""What echo.wav from the example on the page looks like. Calculated here in the same way as in echo.h and listen.cpp."""

import math

from sketch import GLOW, SOFT, Drawing

RATE, LENGTH = 44100, 13230
FEEDBACK, BRIGHT = 0.5, 0.5


def note(i):
    t = i / RATE
    if t >= 0.25:
        return 0.0
    fade = min(1, t / 0.002, (0.25 - t) / 0.02)
    return 0.12 * fade * sum(math.sin(2 * math.pi * 220 * n * t) / n * math.exp(-6 * n * t) for n in range(1, 13))


def sound(seconds):
    memory, dull, result = [0.0] * LENGTH, 0.0, []
    for i in range(int(seconds * RATE)):
        place = i % LENGTH
        out, dry = memory[place], note(i)
        dull += BRIGHT * (out - dull)
        memory[place] = dry + FEEDBACK * dull
        result.append(dry + out)
    return result


def draw():
    d = Drawing(
        900, 400,
        "What echo.wav should look like",
        "The wave in the file that the example makes, over the first 1.6 seconds. The note starts at 0. The first echo "
        "starts at 0.3 seconds and is as loud as the note, and each later one, at 0.6, 0.9, 1.2 and 1.5 seconds, is "
        "about half as high as the one before. The loudest point is at minus 14.7 dBFS, 0.18 of full scale. The test checks one thing, the "
        "start of the first echo: sample 13230. Calculated in the same way as in the program.",
    )
    chart = d.chart(80, 120, 870, 310, (0, 1.6), (-0.2, 0.2))
    x = chart.x(0.3)
    d.parts.append(f'<rect x="{x - 5:.1f}" y="104" width="10" height="206" fill="{GLOW}"/>')
    chart.y_axis({-0.2: "−0.2", 0: "0", 0.2: "0.2"}, "")
    d.text(24, 72, "Height of the wave, 1 is full scale", color=SOFT)
    samples = sound(1.6)
    columns = 790
    points = []
    for c in range(columns):
        part = samples[c * len(samples) // columns:(c + 1) * len(samples) // columns]
        points += [(1.6 * c / columns, max(part)), (1.6 * c / columns, min(part))]
    chart.curve(points)
    chart.x_axis({n * 0.3: f"{n * 0.3:.1f}" if n else "0" for n in range(6)}, "seconds")
    d.text(chart.x(0) + 6, 112, "the note")
    d.text(x + 12, 112, "first echo: the test wants sample 13,230 here")
    for n in range(2, 6):
        d.text(chart.x(n * 0.3) + 4, 168, f"echo {n}")
    d.text(24, 380, "Loudest point: −14.7 dBFS. Calculated in the same way as in the program.", color=SOFT)
    return d

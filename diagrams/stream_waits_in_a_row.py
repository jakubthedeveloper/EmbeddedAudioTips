"""Why three long sounds from the card made the sampler stutter when one did not. Calculated.

Samplotron before commit 71ef4d1: a refill of 4 KB took about 11 ms at a card clock of 4 MHz (from the commit),
and the output holds 8 blocks of 128 samples. The refills of sounds that started together fall together.
"""

from sketch import FILLS, GLOW, KINDS, ON_FILL, SOFT, Drawing

QUEUE_MS = 8 * 128 / 44.1
READ_MS = 11
START_MS = 6
END_MS = 50
FILL_UP = 4  # how many times faster than playing the queue fills up again, an assumption


def level(t, sounds):
    waits_until = START_MS + sounds * READ_MS
    if t < START_MS:
        return QUEUE_MS
    if t < waits_until:
        return max(0, QUEUE_MS - (t - START_MS))
    lowest = max(0, QUEUE_MS - sounds * READ_MS)
    return min(QUEUE_MS, lowest + (t - waits_until) * FILL_UP)


def panel(d, left, right, sounds, name, result):
    d.text(left, 98, name, size=16, bold=True)
    c = d.chart(left, 206, right, 356, (0, END_MS), (0, 26))
    for n in range(sounds):
        x1, x2 = c.x(START_MS + n * READ_MS), c.x(START_MS + (n + 1) * READ_MS)
        d.parts.append(
            f'<rect x="{x1 + 1:.1f}" y="114" width="{x2 - x1 - 2:.1f}" height="44" rx="4" '
            f'fill="{FILLS["digital"]}" stroke="{KINDS["digital"][0]}" stroke-width="1.5"/>'
        )
        d.text((x1 + x2) / 2, 133, f"sound {n + 1}", anchor="middle", color=ON_FILL["digital"])
        d.text((x1 + x2) / 2, 151, "11 ms", anchor="middle", color=ON_FILL["digital"])
    empty = START_MS + QUEUE_MS
    if sounds * READ_MS > QUEUE_MS:
        x1, x2 = c.x(empty), c.x(START_MS + sounds * READ_MS)
        d.parts.append(f'<rect x="{x1:.1f}" y="{c.top}" width="{x2 - x1:.1f}" height="{c.bottom - c.top}" fill="{GLOW}"/>')
        d.text((x1 + x2) / 2, 238, "empty,\nabout\n10 ms", size=15, anchor="middle", bold=True)
    c.y_axis({0: "0", 23.2: "23 ms"}, "Sound waiting at the output")
    c.x_axis({0: "0", 20: "20", 40: "40", 50: "50 ms"})
    times = [n / 5 for n in range(END_MS * 5 + 1)]
    c.curve([(t, level(t, sounds)) for t in times])
    d.text(left, 410, result, size=15)


def draw():
    d = Drawing(
        900, 474,
        "One wait fits, three in a row don't",
        "Two charts over 50 milliseconds. Above each, the time when the program waits for the card, and below, how much sound "
        "still waits at the output. With one long sound the program waits 11 milliseconds, and the 23 milliseconds of sound at the "
        "output go down to 12 and fill up again. With three long sounds started together it waits three times 11, 33 milliseconds, "
        "so the output is empty for about 10 milliseconds. Calculated for the slowest card clock of the sampler, 4 megahertz, "
        "where a refill of 4 kilobytes takes about 11 milliseconds. The output is full at first, and how fast it fills up again is assumed.",
    )
    d.text(24, 60, "The boxes: the program waits for the card and prepares no new sound.", color=SOFT)
    panel(d, 74, 418, 1, "One long sound", "The output has enough to play.")
    panel(d, 516, 860, 3, "Three, started together", "All sounds stutter, also those in memory.")
    d.text(24, 440, "Calculated for the slowest card clock of my sampler, 4 MHz. One wait brings 4 KB, 46 ms of one sound.", color=SOFT)
    d.text(24, 460, "The output is full at first. How fast it fills up again is assumed.", color=SOFT)
    return d

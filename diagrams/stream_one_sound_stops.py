"""What a late card does to three sounds, before and after the reader. An illustration.

Before commit 71ef4d1 the whole program waited and the output repeated old sound. Now Audio::update() gives silence
to the one sound that has run dry, and that sound goes on later from the place where it stopped.
"""

import math

from sketch import FILLS, GLOW, KINDS, RULE, SOFT, Drawing

BEATS = 6
GAP_AT, GAP = 2.15, 0.45  # in beats, longer than in real life
PIECE = 0.15  # the old sound that repeats in the gap, also in beats


def drum(t):
    n = int(t)
    return (1 if n % 2 == 0 else 0.6) * math.exp(-(t - n) / 0.11)


def hat(t):
    n = int(t * 2)
    return 0.5 * math.exp(-(t - n / 2) / 0.05)


def loop(t):
    n = int(t)
    return 0.4 + 0.5 * math.exp(-(t - n) / 0.25)


def panel(d, left, right, name, all_stop):
    d.text(left, 92, name, size=16, bold=True)
    for row, (function, kind) in enumerate(((drum, "digital"), (hat, "digital"), (loop, "analog"))):
        top = 112 + row * 92
        c = d.chart(left, top, right, top + 72, (0, BEATS), (-1.05, 1.05))
        stops = all_stop or function is loop
        if stops:
            x1, x2 = c.x(GAP_AT), c.x(GAP_AT + GAP)
            d.parts.append(f'<rect x="{x1:.1f}" y="{top}" width="{x2 - x1:.1f}" height="72" fill="{GLOW}"/>')
        for beat in range(BEATS + 1):
            d.parts.append(f'<path d="M{c.x(beat):.1f},{top}V{top + 72}" stroke="{RULE}" stroke-width="1.5"/>')

        def heard(t):
            if not stops or t < GAP_AT:
                return function(t)
            if t < GAP_AT + GAP:  # only drawn on the left, where the output plays old sound again
                return function(GAP_AT - PIECE + (t - GAP_AT) % PIECE)
            return function(t - GAP)

        for first, last in ((0, GAP_AT), (GAP_AT + GAP, BEATS)) if stops and not all_stop else ((0, BEATS),):
            steps = int((last - first) * 90)
            times = [first + (last - first) * n / steps for n in range(steps)]
            shape = [f"{c.x(t):.1f},{c.y(heard(t)):.1f}" for t in times]
            shape += [f"{c.x(t):.1f},{c.y(-heard(t)):.1f}" for t in reversed(times)]
            d.parts.append(
                f'<polygon points="{" ".join(shape)}" fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.2"/>'
            )


def draw():
    d = Drawing(
        900, 448,
        "When the card is late, only its own sound stops",
        "Two panels with the same three sounds over six beats: a drum loop and a hi-hat loop from memory, and a long loop from the card. The card is late "
        "in the third beat. Before, the program waited for the card, so all three sounds broke off, a short piece of old sound was repeated in the gap, and "
        "everything after it came late. Now only the long loop has a hole, which is silent. The drum and the hi-hat stay on the beat, and the "
        "long loop goes on from where it stopped, so it is behind them. An illustration, with a gap much longer than in real life.",
    )
    d.text(24, 60, "The thin lines are the beat. An illustration, with a gap much longer than in real life.", color=SOFT)
    for y, words in ((153, "drum loop,\nmemory"), (245, "hi-hat loop,\nmemory"), (337, "long loop,\ncard")):
        d.text(24, y - 6, words)
    panel(d, 112, 482, "Before: everybody waits", True)
    panel(d, 510, 880, "Now: the reader waits", False)
    d.text(112, 408, "Old sound repeats in the gap,\nand then everything is behind the beat.", size=15)
    d.text(510, 408, "The gap is silent. The drum and the hi-hat\nstay on the beat, only the long loop is behind.", size=15)
    return d

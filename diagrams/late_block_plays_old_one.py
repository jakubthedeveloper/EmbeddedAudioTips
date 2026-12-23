"""What you hear when a block of sound comes too late. An illustration, with a made-up wave.

In Samplotron eight blocks of 128 samples go round in a ring. The I2S driver plays the ring on when
nothing new has come, so the block from eight places earlier sounds again.
"""

import math

from sketch import GLOW, INK, RULE, SOFT, Drawing

BLOCKS = 9
LATE = 4  # this block is not ready in time
RING = 8


def wave(t):
    """t counts blocks."""
    return 0.62 * math.sin(2 * math.pi * t / 2.3 + 0.6) + 0.25 * math.sin(2 * math.pi * t / 0.93 + 1)


def heard(t):
    if t < LATE:
        return wave(t)
    return wave(t - RING) if t < LATE + 1 else wave(t - 1)


def draw():
    d = Drawing(
        900, 482,
        "When a block is late, you hear an old one again",
        "The same wave twice, cut into blocks of 2.9 milliseconds. In time: blocks 1 to 9 follow each other and the "
        "wave is smooth. Late: block 5 is not ready, so an old block plays in its place. The wave jumps at both of "
        "its edges, and block 5 and everything after it comes 2.9 milliseconds later. "
        "An illustration. The old block is the one from 8 blocks back, and the driver's auto_clear is off, as by default.",
    )
    d.text(24, 58, "An illustration. One block is 128 samples, 2.9 ms. The driver's auto_clear is off, as by default.", color=SOFT)
    rows = (
        (92, "Every block in time", heard_in_time, [str(n + 1) for n in range(BLOCKS)]),
        (258, "Block 5 is late", heard, ["1", "2", "3", "4", "old", "5", "6", "7", "8"]),
    )
    for top, name, function, labels in rows:
        d.text(24, top + 6, name, size=16, bold=True)
        c = d.chart(24, top + 20, 876, top + 110, (0, BLOCKS), (-1, 1))
        for n, label in enumerate(labels):
            left, right = c.x(n), c.x(n + 1)
            if label == "old":
                d.parts.append(f'<rect x="{left:g}" y="{c.top}" width="{right - left:g}" height="{c.bottom - c.top}" fill="{GLOW}"/>')
            d.text((left + right) / 2, c.bottom + 20, label, size=15, anchor="middle", bold=label in ("old", "5"))
            if label == "old":
                d.text((left + right) / 2, c.bottom + 38, "8 blocks back", anchor="middle")
        for n in range(BLOCKS + 1):
            d.parts.append(f'<path d="M{c.x(n):g},{c.top}V{c.bottom + 24}" stroke="{RULE}" stroke-width="1.5"/>')
        steps = 60
        c.curve([(i / steps, function(i / steps)) for i in range(BLOCKS * steps + 1)], kind="plain")
        if function is heard:
            for edge in (LATE, LATE + 1):
                before, after = heard(edge - 1e-6), heard(edge)
                d.parts.append(
                    f'<ellipse cx="{c.x(edge):g}" cy="{c.y((before + after) / 2):g}" rx="9" '
                    f'ry="{abs(c.y(before) - c.y(after)) / 2 + 9:g}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
                )
    d.text(24, 440, "The wave jumps at both edges of the old block, and everything after it comes 2.9 ms later.", size=15)
    d.text(24, 462, "Every late block adds another 2.9 ms, so the music falls behind.", size=15)
    return d


def heard_in_time(t):
    return wave(t)

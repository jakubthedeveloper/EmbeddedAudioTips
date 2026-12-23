"""A long sound after a hit on the pad, with and without its start in memory.

Samplotron: the start is 16 KB (kStreamHeadBytes), and without it the sound came up to 30 ms late (commit 1af1273, docs/documentation.md).
The reader's times are for a card clock of 4 MHz, 4 KB in about 11 ms (commit 71ef4d1).
"""

import math

from sketch import FILLS, GLOW, KINDS, ON_FILL, PAPER, RULE, SOFT, Drawing

LEFT, RIGHT = 40, 870
END_MS = 300
HEAD_MS = 16384 / 88.2
FOUND_MS = 30
FULL_MS = FOUND_MS + (16384 - 2048) / 4096 * 11


def x(ms):
    return LEFT + ms / END_MS * (RIGHT - LEFT)


def wave(ms):
    return (0.35 + 0.65 * math.exp(-ms / 45)) * (0.75 * math.sin(ms * 0.42) + 0.25 * math.sin(ms * 1.13))


def sound(d, start, first, last, middle, kind):
    points = [start + first + n * 0.5 for n in range(int((last - first) * 2) + 1)]
    color = KINDS[kind][0]
    path = " ".join(f"{x(t):.1f},{middle - 30 * wave(t - start):.1f}" for t in points if t <= END_MS)
    d.parts.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="2.2"/>')


def bar(d, first, last, top, label, kind):
    d.parts.append(
        f'<rect x="{x(first) + 1:.1f}" y="{top}" width="{x(last) - x(first) - 2:.1f}" height="36" rx="4" '
        f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
    )
    if label:
        d.text((x(first) + x(last)) / 2, top + 23, label, anchor="middle", color=ON_FILL[kind])


def clear_text(d, left, y, words, width):
    """Text with the faint time lines taken away behind it."""
    d.parts.append(f'<rect x="{left - 4:.1f}" y="{y - 14}" width="{width}" height="19" fill="{PAPER}"/>')
    d.text(left, y, words)


def draw():
    d = Drawing(
        900, 512,
        "The start comes from memory, the rest from the card",
        "Three rows over 300 milliseconds after a hit on the pad. Without a start in memory there is silence for up to 30 milliseconds, "
        "then the sound begins. With it the sound begins at once: the first 186 milliseconds are played from memory, and then it goes on "
        "with what the reader has brought from the card. The third row is the reader. It finds the file and brings the first piece within "
        "30 milliseconds, has the next 186 milliseconds ready after about 70, and then only tops them up. "
        "The 70 milliseconds are calculated for one long sound alone, at the slowest card clock of the sampler, 4 megahertz. "
        "The wave is an illustration.",
    )
    for ms in (0, 100, 200, 300):
        d.parts.append(f'<path d="M{x(ms):.1f},84V420" stroke="{RULE}" stroke-width="1.5"/>')
        d.text(x(ms), 440, "pad hit" if ms == 0 else f"{ms} ms", anchor="start" if ms == 0 else "middle", color=SOFT)

    d.text(LEFT, 74, "Everything from the card: the sound is up to 30 ms late", size=15, bold=True)
    d.parts.append(f'<rect x="{x(0):.1f}" y="88" width="{x(FOUND_MS) - x(0):.1f}" height="74" fill="{GLOW}"/>')
    sound(d, FOUND_MS, 0, END_MS - FOUND_MS, 125, "digital")
    d.text(x(FOUND_MS / 2), 130, "silence", anchor="middle")

    d.parts.append(f'<rect x="{LEFT + 4}" y="184" width="370" height="22" fill="{PAPER}"/>')
    d.text(LEFT, 200, "The start from memory: the sound is there at once", size=15, bold=True)
    sound(d, 0, 0, HEAD_MS, 251, "analog")
    sound(d, 0, HEAD_MS, END_MS - HEAD_MS + HEAD_MS, 251, "digital")
    d.parts.append(f'<path d="M{x(HEAD_MS):.1f},212V290" stroke="{KINDS["power"][0]}" stroke-width="1.5"/>')
    d.text(x(HEAD_MS) - 10, 298, "from memory, 186 ms", anchor="end")
    clear_text(d, x(HEAD_MS) + 10, 298, "what the reader has brought", 188)

    d.text(LEFT, 340, "Meanwhile the reader", size=15, bold=True)
    bar(d, 0, FOUND_MS, 354, "", "digital")
    bar(d, FOUND_MS, FULL_MS, 354, "", "digital")
    d.text(x(FOUND_MS / 2), 377, "finds it", anchor="middle", color=ON_FILL["digital"])
    d.text((x(FOUND_MS) + x(FULL_MS)) / 2, 377, "reads ahead", anchor="middle", color=ON_FILL["digital"])
    clear_text(d, x(FULL_MS) + 12, 377, "has the next 186 ms ready, then only tops them up", 326)
    d.text(24, 474, "The end of \"reads ahead\" is calculated for one long sound alone, at the slowest card clock of my sampler, 4 MHz.\n"
           "The wave is an illustration.", color=SOFT)
    return d

"""Which sounds lie whole in the memory of Samplotron and which stay on the card. An example, calculated.

4 MB of PSRAM, minus 16 buffers of 16 KB (StreamManager) and a reserve of 512 KB (SampleRamManager). The rest takes
the starts of all sounds first, and then whole sounds, the shortest first (SampleClassifier).
"""

from sketch import FILLS, INK, KINDS, ON_FILL, PANEL, SOFT, Drawing

LEFT, RIGHT = 40, 860
PER_SECOND = 88_200
ALL = 4 * 1024 * 1024 / PER_SECOND
BUFFERS = 16 * 16_384 / PER_SECOND
RESERVE = 512 * 1024 / PER_SECOND
HEAD = 16_384 / PER_SECOND
SOUNDS = (("kick", 0.5), ("snare", 1), ("voice", 6), ("drum loop", 11), ("bass", 16))
LONG = 30


def x(seconds):
    return LEFT + seconds / ALL * (RIGHT - LEFT)


def block(d, first, last, y, height, kind=None):
    fill, line = (FILLS[kind], KINDS[kind][0]) if kind else (PANEL, KINDS["digital"][0])
    d.parts.append(
        f'<rect x="{x(first):.1f}" y="{y}" width="{x(last) - x(first):.1f}" height="{height}" fill="{fill}" '
        f'stroke="{line}" stroke-width="1.5"/>'
    )


def draw():
    d = Drawing(
        900, 440,
        "Short sounds go in whole, long ones only with their start",
        "An example with six sounds, calculated, in seconds of sound. The 4 megabytes of memory hold 47.6 seconds. The reader's buffers take 3, "
        "5.9 are kept free for the rest of the program, and 38.6 are left for the sounds. A kick of 0.5 seconds, a snare of 1, a voice of 6, a "
        "drum loop of 11 and a bass of 16 are in memory whole. An organ chord of 30 seconds doesn't fit in the 4 that are free, so only its first 0.19 seconds "
        "are there. The rest stays on the card.",
    )
    d.text(24, 58, "An example, calculated. The numbers are seconds of sound, one channel, 88,200 bytes each.", color=SOFT)
    d.text(LEFT, 98, "The memory outside the ESP32, 4 MB = 47.6 s", size=15, bold=True)
    top = 112
    block(d, 0, ALL, top, 64)
    block(d, 0, BUFFERS, top, 64, "digital")
    block(d, BUFFERS, BUFFERS + RESERVE, top, 64, "digital")
    d.text(x(BUFFERS / 2), top + 38, "3.0", anchor="middle")
    d.text(x(BUFFERS + RESERVE / 2), top + 38, "5.9", anchor="middle")
    at = BUFFERS + RESERVE
    for name, length in SOUNDS:
        block(d, at, at + length, top, 64, "analog")
        if length > 5:
            d.text(x(at + length / 2), top + 28, name, size=15, anchor="middle", bold=True, color=ON_FILL["analog"])
            d.text(x(at + length / 2), top + 48, f"{length}", anchor="middle", color=ON_FILL["analog"])
        at += length
    start = at
    block(d, start, start + HEAD, top, 64, "power")
    d.text((x(start + HEAD) + RIGHT) / 2, top + 28, "free", size=15, anchor="middle", bold=True)
    d.text((x(start + HEAD) + RIGHT) / 2, top + 48, "4", anchor="middle")

    first = BUFFERS + RESERVE
    for middle, y, words in (
        (BUFFERS / 2, 244, "buffers for the reader"),
        (BUFFERS + RESERVE / 2, 222, "for the rest of the program"),
        (first + 0.5, 200, "kick 0.5 and snare 1"),
    ):
        d.wire((x(middle), top + 64), (x(middle), y - 5), (x(middle) + 14, y - 5))
        d.text(x(middle) + 20, y, words)

    y = 330
    d.text(LEFT + 16, y - 16, "The card", size=15, bold=True)
    d.parts.append(
        f'<rect x="{LEFT}" y="{y}" width="{x(LONG) - LEFT:.1f}" height="52" fill="{PANEL}" '
        f'stroke="{KINDS["digital"][0]}" stroke-width="1.5" stroke-dasharray="7 5"/>'
    )
    block(d, 0, HEAD, y, 52, "power")
    d.text((LEFT + x(LONG)) / 2, y + 24, "organ chord", size=15, anchor="middle", bold=True)
    d.text((LEFT + x(LONG)) / 2, y + 43, "30, doesn't fit in the 4 that are free", anchor="middle")
    d.wire((x(HEAD / 2), y), (x(HEAD / 2), 284), (x(start + HEAD / 2), 284), (x(start + HEAD / 2), top + 66), arrow=True)
    d.text(x(start) - 12, 276, "its first 0.19 s", anchor="end", color=INK)
    d.text(24, 418, "The shortest sounds go in first, so as few as possible depend on the card.", size=15)
    return d

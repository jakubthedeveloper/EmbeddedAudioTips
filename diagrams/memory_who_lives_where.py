"""The two memories of DubVoxBox and what lies in them, measured by the boot report.

From docs/device/stage-2.md, section D1.
"""

from sketch import FILLS, INK, KINDS, ON_FILL, PANEL, RULE, SOFT, Drawing

LEFT, RIGHT = 40, 860
OUTSIDE = 4_194_304
ECHO = 267_284  # twice: the sound and the tape positions
INSIDE = 267_608
REVERB = (68_584, 64_980)
INSIDE_AFTER = 132_432


def block(d, x1, x2, y, height, kind=None):
    fill, line = (FILLS[kind], KINDS[kind][0]) if kind else (PANEL, KINDS["digital"][0])
    d.parts.append(
        f'<rect x="{x1:.1f}" y="{y}" width="{x2 - x1:.1f}" height="{height}" fill="{fill}" '
        f'stroke="{line}" stroke-width="1.5"/>'
    )


def draw():
    d = Drawing(
        900, 500,
        "The echo outside, the reverb inside",
        "Measured at the start of my program. Outside the ESP32 the program can use 4,194,304 bytes. The echo takes "
        "267,284 bytes for the sound and the same again for the tape positions, and the rest is free. Inside, 267,608 "
        "bytes were free, one sixteenth of that. The reverb takes 68,584 and 64,980 bytes in two pieces, and 132,432 "
        "bytes stay free for everything else.",
    )
    d.text(24, 58, "In bytes, measured when my program starts", color=SOFT)

    def px(value):
        return LEFT + value / OUTSIDE * (RIGHT - LEFT)

    d.text(LEFT, 96, "Outside: large and slow, a separate chip (PSRAM)", size=15, bold=True)
    block(d, LEFT, RIGHT, 110, 56)
    block(d, LEFT, px(ECHO), 110, 56, "analog")
    block(d, px(ECHO), px(2 * ECHO), 110, 56, "digital")
    d.text(px(2 * ECHO) + 24, 143, "free")
    d.text(RIGHT - 12, 143, "4,194,304 in all", anchor="end", color=SOFT)
    for x, y, words in (
        (px(ECHO / 2), 214, "the echo's sound: 267,284"),
        (px(1.5 * ECHO), 192, "the echo's tape positions: 267,284"),
    ):
        d.wire((x, 160), (x, y - 5), (x + 14, y - 5))
        d.text(x + 20, y, words)

    d.text(LEFT, 262, "Inside: small and fast, a part of the ESP32", size=15, bold=True)
    small = px(INSIDE)
    block(d, LEFT, small, 276, 34)
    d.text(small + 14, 298, "267,608 free at the start, to the same scale as above")
    for x1, x2 in ((LEFT, LEFT), (small, RIGHT)):
        d.parts.append(f'<path d="M{x1:.1f},310L{x2},352" stroke="{RULE}" stroke-width="2"/>')
    d.text(small + 160, 340, "the same piece, 16 times larger", color=SOFT)

    def zoom(value):
        return LEFT + value / INSIDE * (RIGHT - LEFT)

    one, both = REVERB[0], sum(REVERB)
    block(d, LEFT, zoom(one), 352, 72, "analog")
    block(d, zoom(one), zoom(both), 352, 72, "analog")
    block(d, zoom(both), RIGHT, 352, 72)
    for start, end, name, value in (
        (0, one, "reverb, one half", "68,584"),
        (one, both, "reverb, other half", "64,980"),
        (both, INSIDE, "free for everything else", "132,432"),
    ):
        middle = (zoom(start) + zoom(end)) / 2
        d.text(middle, 383, name, size=15, bold=True, anchor="middle", color=ON_FILL["analog"])
        d.text(middle, 405, value, anchor="middle", color=INK)
    d.text(24, 456, "The busy part of the sound code has a room of its own inside. It is not in this picture.")
    d.text(24, 480, "The chip outside has 8 MB, and the ESP32 sees 4 MB of it at a time (data sheets).", color=SOFT)
    return d

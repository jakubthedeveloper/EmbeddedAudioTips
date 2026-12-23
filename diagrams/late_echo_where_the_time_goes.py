"""Where the delay through DubVoxBox comes from, in two builds with the same start code.

Totals measured: docs/platform/FACTS.md (the I2S rows of 2026-12-18) and docs/device/stage-2.md, Latency.
The parts are calculated from the buffers, 4 of 64 frames at 44,100 Hz, and the codec is what is left.
"""

from sketch import FILLS, KINDS, ON_FILL, SOFT, Drawing

LEFT, PX_PER_MS, HEIGHT = 40, 103, 52
BLOCK_MS = 64 / 44.1
CODEC_MS = 0.48


def part(d, start_ms, length_ms, top, label, kind):
    x, width = LEFT + start_ms * PX_PER_MS, length_ms * PX_PER_MS
    d.parts.append(
        f'<rect x="{x + 1:.1f}" y="{top}" width="{width - 2:.1f}" height="{HEIGHT}" rx="4" '
        f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
    )
    if label:
        d.text(x + width / 2, top + (22 if "\n" in label else 31), label, anchor="middle", color=ON_FILL[kind])
    return start_ms + length_ms


def row(d, top, title, extra):
    d.text(LEFT, top, title, size=15, bold=True)
    top += 14
    at = part(d, 0, BLOCK_MS, top, "a block\nfills up", "digital")
    if extra:
        at = part(d, at, BLOCK_MS, top, "waits one\nblock more", "analog")
    for label in ("in line", "in line", "in line"):
        at = part(d, at, BLOCK_MS, top, label, "digital")
    part(d, at, CODEC_MS, top, "", "power")
    d.text(LEFT + (at + CODEC_MS / 2) * PX_PER_MS, top + HEIGHT + 18, "codec", anchor="middle")


def draw():
    d = Drawing(
        900, 390,
        "Where do the milliseconds go?",
        "The way of the sound through the box as two bars, drawn to scale. In one build it takes 6.29 "
        "milliseconds: a block of 64 samples fills up, 1.45, then it stands in line behind three blocks, 3 times 1.45, and the "
        "codec takes about 0.5. In the next build, with the same start code, it takes 7.74 milliseconds, because "
        "each block waits 1.45 milliseconds more. "
        "The totals are measured, the blocks are calculated from the buffers, and the codec is the rest.",
    )
    d.text(24, 62, "Each wide block is 64 samples, 1.45 ms. The codec takes about 0.5 ms, in and out together.",
           color=SOFT)
    row(d, 104, "One build: 6.29 ms", extra=False)
    row(d, 214, "The next build, same start code: 7.74 ms", extra=True)
    d.wire((LEFT, 318), (LEFT + 7.74 * PX_PER_MS, 318), arrow=True)
    d.text(LEFT, 340, "sound goes in", color=SOFT)
    d.text(LEFT + 7.74 * PX_PER_MS, 340, "sound comes out", anchor="end", color=SOFT)
    d.text(24, 372, "Totals measured on the box, without the echo time itself. Blocks calculated from the buffers, the codec is the rest.", color=SOFT)
    return d

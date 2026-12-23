"""Where the value is smoothed on its way from the knob to the sound in DubVoxBox. Calculated."""

from sketch import INK, SOFT, Drawing
from zipper_stairs_or_slope import FS, GLIDE_MS, READING_MS, every_sample, glide, held, knob_filter

LONG_MS, JUMP_MS = 120, 20


def draw():
    knob = [0.0 if n * READING_MS < JUMP_MS else 1.0 for n in range(LONG_MS // READING_MS)]
    filtered = knob_filter(knob)
    smooth = glide(every_sample(filtered), GLIDE_MS, 2)
    d = Drawing(
        900, 400,
        "Only the glide in the sound takes the stairs away",
        "From left to right. The knob is read 100 times a second, and at a sudden turn the reading jumps from 0 to 1 at "
        "once. Then the knob filter, also 100 times a second: the value goes up in stairs, the first one a quarter of "
        "the way. Both of these are the work of the processor that reads the knobs. Then the glide in the sound, 44,100 "
        "times a second: the value goes up in a smooth line without stairs. This is the work of the processor that "
        "makes the sound. Each picture shows 120 ms around a sudden turn, calculated with the times of DubVoxBox, 160 ms for "
        "the knob filter and 50 ms for the glide.",
    )
    panels = (
        (150, "the reading", "100 times a second", "digital", knob),
        (450, "the knob filter", "100 times a second", "digital", filtered),
        (750, "the glide", "44,100 times a second", "analog", None),
    )
    d.text(300, 76, "the processor that reads the knobs", size=15, anchor="middle", color=SOFT)
    d.text(750, 76, "the processor that makes the sound", size=15, anchor="middle", color=SOFT)
    d.parts.append(f'<path d="M600,60V330" stroke="{SOFT}" stroke-width="1" stroke-dasharray="4 5"/>')
    for x, name, rate, kind, values in panels:
        d.box(x, 122, 210, 58, name, rate, kind=kind)
        c = d.chart(x - 95, 190, x + 95, 310, (0, LONG_MS), (0, 1.05))
        c.y_axis({0: "0", 1: "1"}, "")
        if values:
            points = held(values)
        else:
            points = [(n * 1000 / FS, v) for n, v in enumerate(smooth)][::20]
        c.curve(points, kind="analog")
    d.wire((255, 122), (345, 122), arrow=True)
    d.wire((555, 122), (645, 122), arrow=True)
    d.wire((855, 122), (890, 122), arrow=True)
    for x, label in ((150, "the knob jumps"), (450, "slower, but still stairs"), (750, "no stairs left")):
        d.text(x, 338, label, size=15, anchor="middle", color=INK)
    d.text(24, 380, "Calculated for DubVoxBox: 120 ms around a sudden turn. The knob filter takes 160 ms, the glide 50 ms.", color=SOFT)
    return d

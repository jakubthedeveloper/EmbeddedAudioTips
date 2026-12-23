"""One reading of the knobs next to one block of sound, in both boxes. DubVoxBox docs/device/stage-2.md, RudeBox include/audio_io.h."""

from sketch import FILLS, KINDS, SOFT, Drawing

READING = 3.0  # ms, measured in DubVoxBox; RudeBox has the same converter at the same bus speed
BOXES = (
    ("RudeBox, a drum synth", 256 / 44.1, "It fits. About 2.8 ms are left to make the sound."),
    ("DubVoxBox, an echo and reverb", 64 / 44.1, "It doesn't fit: one reading takes as long as two blocks."),
)
LEFT, SCALE = 150, 115


def bar(d, y, ms, label, kind):
    d.parts.append(
        f'<rect x="{LEFT}" y="{y}" width="{ms * SCALE:.1f}" height="34" rx="4" fill="{FILLS[kind]}" '
        f'stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
    )
    d.text(LEFT + 12, y + 22, label, size=15, bold=True)


def draw():
    d = Drawing(
        900, 390, "Is there time to read the knobs while one block plays?",
        "Bars of time. In RudeBox one block of sound lasts 5.8 milliseconds and reading the knobs takes about 3, so it fits and "
        "about 2.8 are left for making the sound. In DubVoxBox a block lasts 1.45 milliseconds, so one reading takes as long as "
        "two blocks and doesn't fit. The 3 milliseconds were measured in DubVoxBox. RudeBox has the same converter chip at the "
        "same speed, but there the time was not measured.",
    )
    for number, (name, block, verdict) in enumerate(BOXES):
        y = 66 + number * 146
        d.text(24, y + 6, name, size=16, bold=True)
        d.text(24, y + 42, "one block", color=SOFT)
        bar(d, y + 20, block, f"{block:.1f} ms" if block > 2 else f"{block:.2f} ms", "analog")
        d.text(24, y + 82, "the knobs", color=SOFT)
        bar(d, y + 60, READING, "about 3 ms", "digital")
        d.text(LEFT + READING * SCALE + 16, y + 82, verdict)
    d.text(24, 354, "The 3 ms were measured in DubVoxBox. RudeBox has the same converter chip at the same speed,", color=SOFT)
    d.text(24, 374, "but there I calculate with this number.", color=SOFT)
    return d

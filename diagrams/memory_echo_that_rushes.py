"""What the reverb and the rest take of a block's time, with TIME still and with TIME jumping.

Measured on DubVoxBox with and without the reverb (DEVICE_PLAN.md, D3b). The reverb's part is
the difference of the two.
"""

from sketch import FILLS, KINDS, ON_FILL, SOFT, Drawing

LEFT, FULL = 40, 800  # the start of a block and the moment when the next one arrives
ROWS = (
    ("TIME stands still", 29.0, 64.7),
    ("TIME jumps between 50 ms and 1.5 s", 56.5, 93.4),
)


def draw():
    d = Drawing(
        900, 420,
        "The reverb takes the same time, the echo doesn't",
        "Two bars, the slowest block of 64 samples in each test, as a part of the 1.45 milliseconds it has. With TIME "
        "standing still the echo and the filters take 29.0 percent and the reverb 35.7, together 64.7. With TIME "
        "jumping between its ends the echo and the filters take 56.5 percent and the reverb 36.9, together 93.4. "
        "Measured on the ESP32 of my box with only the effects running, with the reverb and without it. The part of "
        "the reverb is the difference. The slow blocks come for about 45 milliseconds after a jump, and the average "
        "block takes about 63 percent in both tests.",
    )
    d.text(24, 58, "The slowest block in each test, as a part of the 1.45 ms it has", color=SOFT)

    def px(percent):
        return LEFT + percent / 100 * (FULL - LEFT)

    top = 118
    for name, rest, whole in ROWS:
        d.text(LEFT, top - 12, name, size=15, bold=True)
        for start, end, label, kind in (
            (0, rest, "echo and filters", "analog"),
            (rest, whole, "reverb", "digital"),
        ):
            d.parts.append(
                f'<rect x="{px(start):.1f}" y="{top}" width="{px(end) - px(start):.1f}" height="62" '
                f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
            )
            middle = (px(start) + px(end)) / 2
            d.text(middle, top + 27, label, anchor="middle", color=ON_FILL[kind])
            d.text(middle, top + 47, f"{end - start:.1f} %", size=15, anchor="middle", bold=True, color=ON_FILL[kind])
        d.text(px(whole), top - 12, f"together {whole} %", size=15, anchor="end", bold=True)
        top += 122
    d.wire((FULL, 100), (FULL, 316), kind="power")
    d.text(FULL, 92, "the next block", anchor="middle")
    d.text(24, 350, "The slow blocks come for about 45 ms after a jump. The average block takes about 63 % in both tests.")
    d.text(24, 376, "Measured on the ESP32 of my box, with only the effects running, and again without the reverb.", color=SOFT)
    d.text(24, 398, "The part of the reverb is the difference between the two.", color=SOFT)
    return d

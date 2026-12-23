"""Level of the 689 Hz tone before the fix, after a reviewed change, and with that change taken back.

Measured, tasks/D09-steady-cpu-load.md: -42.3 (no fix), -54.5 (callback in flash), -81.5 dBFS (the same code in IRAM).
"""

from sketch import FILLS, KINDS, RULE, SOFT, Drawing


def draw():
    d = Drawing(
        900, 440,
        "The same code in two memories (689 Hz, measured)",
        "Bars of the level of the 689 hertz tone at the output of the box, in dBFS, where a longer bar is louder. Without the fix "
        "-42.3. With the fix in flash memory, as the reviewer asked, -54.5. With the same code in the fast memory inside the "
        "chip, -81.5. The reviewer was right that safety does not need the fast memory. The effect on the sound "
        "had to be measured.",
    )
    left, zero, scale = 270, -100, 9.2
    rows = (
        ("no fix", "", -42.3, "digital"),
        ("fix in flash", "as the review asked", -54.5, "digital"),
        ("fix in fast memory", "the same code", -81.5, "analog"),
    )
    for value in (-100, -80, -60):
        x = left + (value - zero) * scale
        d.parts.append(f'<path d="M{x:g},70V330" stroke="{RULE}" stroke-width="1"/>')
        d.text(x, 352, f"−{-value}", anchor="middle", color=SOFT)
    for number, (label, note, level, kind) in enumerate(rows):
        y = 105 + number * 85
        width = (level - zero) * scale
        d.parts.append(
            f'<rect x="{left}" y="{y - 22}" width="{width:g}" height="44" rx="4" '
            f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
        )
        d.text(left - 14, y + (5 if not note else -3), label, size=15, anchor="end", bold=True)
        if note:
            d.text(left - 14, y + 16, note, anchor="end", color=SOFT)
        d.text(left + width + 10, y + 5, f"−{-level}", size=15, bold=True)
    d.text(822, 376, "dBFS, longer is louder", anchor="end", color=SOFT)
    d.text(24, 414, "The reviewer was right that safety does not need the fast memory. The effect on the sound had to be measured.", color=SOFT)
    return d

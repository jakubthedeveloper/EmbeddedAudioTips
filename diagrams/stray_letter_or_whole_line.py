"""What the old console (one letter) and the new one (whole lines) do with the same characters.

DubVoxBox lib/fx_device/src/device/console_command.cpp, before and after commit 01bcfc5. Every row was run through both
versions on a computer; the first two and `wet off` were also sent to the box with the new version.
"""

from sketch import FILLS, INK, PANEL, RULE, SOFT, Drawing

ROWS = (
    (("x",), "a stray letter", True, False),
    (("x", "Enter"), "a stray letter and an end of line", True, False),
    (("7", "?", "x", "k"), "a few stray characters", True, False),
    (("7", "wet off", "Enter"), "noise just before a command", False, False),
    (("wet off", "Enter"), "typed by a person", False, True),
)


def draw():
    d = Drawing(
        900, 440,
        "One letter, or a whole line?",
        "What arrives on the serial port and what happens to the echo, with the old program that took single letters and the new "
        "one that takes whole lines. The letter x alone: old muted, new plays on. The letter x and Enter: old muted, new plays on. "
        "The characters 7, question mark, x and k: old muted, new plays on. 7, then wet off and Enter: both play on, "
        "so you have to type the command again. "
        "The line wet off and Enter: the old one doesn't know it and plays on, the new one is muted, as asked. "
        "Both versions were run on a computer.",
    )
    d.text(24, 76, "What arrives", bold=True, size=15)
    d.text(600, 76, "Old: letters", bold=True, size=15, anchor="middle")
    d.text(786, 76, "New: whole lines", bold=True, size=15, anchor="middle")
    for i, (keys, note, old, new) in enumerate(ROWS):
        y = 122 + i * 58
        d.parts.append(f'<path d="M24,{y - 29}H876" stroke="{RULE}" stroke-width="1"/>')
        x = 24
        for key in keys:
            width = 32 if len(key) == 1 else 70
            d.parts.append(f'<rect x="{x}" y="{y - 16}" width="{width}" height="32" rx="6" fill="{PANEL}" '
                           f'stroke="{INK}" stroke-width="1.5"/>')
            d.text(x + width / 2, y + 5, key, anchor="middle", bold=True)
            x += width + 6
        d.text(236, y + 5, note, color=SOFT)
        for cx, muted in ((600, old), (786, new)):
            fill = FILLS["analog"] if muted else PANEL
            d.parts.append(f'<rect x="{cx - 70}" y="{y - 18}" width="140" height="36" rx="18" fill="{fill}" '
                           f'stroke="{INK if muted else RULE}" stroke-width="1.5"/>')
            d.text(cx, y + 5, "echo muted" if muted else "echo plays", anchor="middle", bold=muted)
    d.text(24, 412, "Both versions were run on a computer. The echo was on before each row.", color=SOFT)
    return d

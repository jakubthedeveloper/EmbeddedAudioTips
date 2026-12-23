"""What a multimeter shows on the TL074 of DubVoxBox: DC voltages and pinout from its docs/analog/README.md."""

from sketch import INK, KINDS, PANEL, PAPER, SOFT, Drawing


def draw():
    d = Drawing(
        940, 500,
        "The multimeter check: almost every pin at the reference",
        "A TL074 in a 14-pin case seen from above, notch at the top, the box on, no sound "
        "playing, a meter on DC volts and its black probe on ground. Left side from the top: pins 1 and 2 (GAIN) about 4.9 V, pin 3 (its input) reads lower because the "
        "meter loads it, pin 4 is the supply, 8.85 V, pin 5 about 4.9 V, pin 6 (SUM) 4.86 V, pin 7 about 4.9 V. Right "
        "side from the top: pins 14, 13 and 12 (REFERENCE) 4.90 V at pin 14, pin 11 ground, 0 V, pins 10, 9 and 8 "
        "(OUTPUT) about 4.9 V. Measured in my box: the supply, the reference and pin 6. The others are what the "
        "circuit should give.",
    )
    left, right, top, step = 380, 560, 82, 48
    d.parts.append(
        f'<rect x="{left}" y="{top}" width="{right - left}" height="{7 * step}" rx="8" fill="{PANEL}" '
        f'stroke="{INK}" stroke-width="2"/>'
        f'<path d="M455,{top}a15,15 0 0 0 30,0" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
    )
    d.text(470, top + 170, "TL074", size=18, anchor="middle", bold=True)
    d.text(470, top + 192, "from above", anchor="middle", color=SOFT)
    rows = {
        1: ("GAIN", "about 4.9 V", "analog"), 2: ("GAIN", "about 4.9 V", "analog"),
        3: ("GAIN input", "reads a bit lower", "plain"), 4: ("supply", "8.85 V *", "power"),
        5: ("reference for SUM", "about 4.9 V", "analog"), 6: ("SUM", "4.86 V *", "analog"),
        7: ("SUM", "about 4.9 V", "analog"), 8: ("OUTPUT", "about 4.9 V", "analog"),
        9: ("OUTPUT", "about 4.9 V", "analog"), 10: ("reference for OUTPUT", "about 4.9 V", "analog"),
        11: ("ground", "0 V", "plain"), 12: ("REFERENCE input", "about 4.9 V", "analog"),
        13: ("REFERENCE", "about 4.9 V", "analog"), 14: ("REFERENCE", "4.90 V *", "analog"),
    }
    for pin, (job, volts, kind) in rows.items():
        on_left = pin <= 7
        y = top + step / 2 + (pin - 1 if on_left else 14 - pin) * step
        edge, out = (left, -1) if on_left else (right, 1)
        d.wire((edge, y), (edge + out * 26, y), kind="plain")
        d.text(edge - out * 10, y + 5, str(pin), anchor="start" if on_left else "end", bold=True)
        anchor = "end" if on_left else "start"
        special = pin in (4, 11)
        d.text(edge + out * 36, y + 5, volts, size=16, anchor=anchor, bold=True,
               color=KINDS["power"][0] if special else INK)
        d.text(edge + out * 180, y + 5, job, anchor=anchor, color=SOFT)
    d.text(24, 446, "Box on, DC volts, black probe on ground, no sound.   * measured in my box; the rest is what the circuit should give.")
    d.text(24, 470, "Touch one pin at a time. A slip between pins 3 and 4 or 4 and 5 joins them to the supply.", bold=True)
    return d

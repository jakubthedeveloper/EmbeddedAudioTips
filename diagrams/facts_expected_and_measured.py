"""What three numbers were before the measurement and after it.

Load: FX_CORE_PLAN.md, "the whole chain about 80 to 100 %" (an estimate from the machine code, "unverified on the device");
docs/device/stage-2.md D2, build -Os, averages 437,288 to 478,650 cycles of 348,299 = 126 to 137 %.
Pedal and echo at 1 kHz: docs/analog/README.md (52 and 75; -7.5 with 22 kOhm at SUM and -6.7 with 20 kOhm, -35.2 and, after the repair, -7.9 dB).
"""

from sketch import FILLS, INK, KINDS, SOFT, Drawing

LEFT, RIGHT = 330, 860


def draw():
    d = Drawing(
        900, 520,
        "Three numbers before and after the measurement",
        "Three scales, each with the expected number in gray above the line and the measured one in blue below it. How much of "
        "its time the processor needs for the sound: estimated 80 to 100 percent, measured 126 to 137. Above 100 the sound has "
        "holes. The pedal with the heel down and its knob at minimum, on a scale from 0 to 255: calculated 52, measured 75. The echo against the direct "
        "voice at 1 kHz: calculated about minus 7 dB, measured minus 35, and minus 8 after the faults were repaired. "
        "All measured on DubVoxBox. The load is the average in each test, before the program was built for speed and with only the effects running.",
    )
    d.parts.append(f'<rect x="{LEFT}" y="56" width="26" height="14" rx="3" fill="{FILLS["digital"]}" stroke="{KINDS["digital"][0]}" stroke-width="1.5"/>')
    d.text(LEFT + 34, 68, "expected")
    d.parts.append(f'<rect x="{LEFT + 130}" y="56" width="26" height="14" rx="3" fill="{FILLS["analog"]}" stroke="{KINDS["analog"][0]}" stroke-width="1.5"/>')
    d.text(LEFT + 164, 68, "measured")

    def row(y, name, note, low, high, ends, expected, measured):
        def at(value):
            return LEFT + (value - low) / (high - low) * (RIGHT - LEFT)

        d.text(24, y - 6, name, size=15, bold=True)
        d.text(24, y + 15, note, color=SOFT)
        d.wire((LEFT, y), (RIGHT, y))
        for value, text in ends:
            d.wire((at(value), y - 6), (at(value), y + 6))
            d.text(at(value), y + 24, text, anchor="middle", color=SOFT)
        for kind, marks, top, label_y in (("digital", expected, y - 22, y - 32), ("analog", measured, y + 4, y + 42)):
            for a, b, text in marks:
                middle, width = (at(a) + at(b)) / 2, max(10, at(b) - at(a))
                d.parts.append(
                    f'<rect x="{middle - width / 2:g}" y="{top}" width="{width:g}" height="18" rx="3" '
                    f'fill="{FILLS[kind]}" stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
                )
                d.text(middle, label_y, text, size=15, anchor="middle", bold=True, color=INK)

    row(150, "Time needed for the sound", "part of the time it has;\nabove 100 % there are holes", 0, 160, ((0, "0"), (100, "100 %")),
        ((80, 100, "estimated 80 to 100"),), ((126, 137, "126 to 137"),))
    row(276, "Pedal with the heel down", "reading, 0 to 255;\nits knob at minimum", 0, 255, ((0, "0"), (255, "255")),
        ((52, 52, "calculated 52"),), ((75, 75, "75"),))
    row(392, "Echo against the direct voice", "at 1 kHz", -40, 0, ((-40, "−40 dB"), (0, "0 dB")),
        ((-7.5, -6.7, "calculated, about −7"),), ((-35.2, -35.2, "−35, with faults"), (-7.9, -7.9, "−8, repaired")))
    d.text(24, 482, "Measured on DubVoxBox. The first row: the average in each test, with only the effects running,\nbefore the program was built for speed.", color=SOFT)
    return d

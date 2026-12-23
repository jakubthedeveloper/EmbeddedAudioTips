"""One MIDI byte: the bits, the current in the cable and the voltage at the RX pin. A drawing, not a recording.

Current on for 0, start bit, stop bit and speed: MIDI specification CA-033.
"""

from sketch import GLOW, SOFT, Drawing

LEFT, STEP = 178, 58
BITS = (1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1)  # rest, start, 0x90 from the lowest bit, stop, rest
NAMES = {0: "rest", 1: "start", 10: "stop", 11: "rest"}


def draw():
    d = Drawing(
        900, 488,
        "Turned over twice, so it comes out right",
        "Three rows for one MIDI byte, the first byte of a note on channel 1, hexadecimal 90. Row 1, what the keyboard sends: at "
        "rest 1, a start bit 0, then 0 0 0 0 1 0 0 1, a stop bit 1, and rest again. Row 2, the current in the cable: on "
        "for every 0 and off for every 1 and at rest, so it is upside down. Row 3, the RX pin: 0 volts while the "
        "current flows and 3.3 volts while it does not, so it has the same shape as the bits again. At rest the pin is at "
        "3.3 volts, which is what a serial input expects. One bit lasts 32 microseconds, the whole byte 320. "
        "A drawing, not a recording.",
    )
    for n, bit in enumerate(BITS):
        if bit == 0:
            d.parts.append(f'<rect x="{LEFT + n * STEP}" y="84" width="{STEP}" height="290" fill="{GLOW}" fill-opacity="0.45"/>')
        x = LEFT + (n + 0.5) * STEP
        d.text(x, 76, NAMES.get(n, ""), anchor="middle", color=SOFT)
        d.text(x, 112, str(bit), size=18, anchor="middle", bold=True)
    d.text(24, 110, "The keyboard\nsends", size=15, bold=True)
    _row(d, 170, 230, [1 - b for b in BITS], "analog")
    d.text(24, 190, "Current in\nthe cable", size=15, bold=True)
    d.text(LEFT - 10, 175, "on", anchor="end", color=SOFT)
    d.text(LEFT - 10, 235, "off", anchor="end", color=SOFT)
    _row(d, 290, 350, BITS, "plain")
    d.text(24, 325, "RX pin", size=15, bold=True)
    d.text(LEFT - 10, 295, "3.3 V", anchor="end", color=SOFT)
    d.text(LEFT - 10, 355, "0 V", anchor="end", color=SOFT)
    d.text(24, 404, "First flip: current flows for a 0. Second flip: the light pulls the pin down.", size=15, bold=True)
    d.text(24, 428, "At rest the pin is at 3.3 V, as a serial input expects, so the program has nothing to invert.", size=15, bold=True)
    d.text(24, 462, "The first byte of a note on channel 1, lowest bit first. One bit lasts 32 µs. A drawing, not a recording.", color=SOFT)
    return d


def _row(d, high, low, values, kind):
    points = []
    for n, value in enumerate(values):
        y = high if value else low
        points += [(LEFT + n * STEP, y), (LEFT + (n + 1) * STEP, y)]
    d.wire(*points, kind=kind)

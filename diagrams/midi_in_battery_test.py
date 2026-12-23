"""The MIDI IN tested with three AA batteries instead of a keyboard, and where DIN pins 4 and 5 are.

Pin positions: Same Sky SDS-50J drawing. Voltages: 6N137 datasheet limits, the rest calculated.
"""

import math

from sketch import INK, KINDS, PANEL, SOFT, TINTS, Drawing

BLUE = KINDS["analog"][0]
TESTS = (
    ("1. No battery", "", "3.3 V", "0 V", "at rest the pin is high", "digital"),
    ("2. Battery on", "+ to pin 4, − to pin 5", "under 0.6 V", "1.1 to 1.7 V", "the light gets across", "analog"),
    ("3. Battery turned round", "+ to pin 5, − to pin 4", "3.3 V", "about −0.7 V", "the 1N4148 protects the LED", "analog"),
)


def draw():
    d = Drawing(
        900, 790,
        "Test the MIDI IN with a battery first",
        "Top: where the pins of a five-pin DIN socket are, with the notch on top. From the front, from left to right: 3, 5, "
        "2, 4, 1, so pin 5 is on the left of pin 2 and pin 4 on the right. From the solder side it is a mirror image: 1, "
        "4, 2, 5, 3. A plug seen from its pins looks like the solder side of the socket. Middle: the test circuit. The box is on, the keyboard is not connected, and the wire "
        "to the RX pin is disconnected. Three AA batteries, 4.5 volts, go through an extra 220 ohm resistor to "
        "DIN pins 4 and 5. Never leave out the extra resistor. Meter A is between chip pin 6 and box ground, black on ground, "
        "meter B across the LED, red on chip pin 2 and black on chip pin 3. Bottom: three readings. 1, no battery: A 3.3 volts, B 0 volts. 2, plus to pin "
        "4: A under 0.6 volts, B 1.1 to 1.7 volts, the light gets across. 3, plus to pin 5: A 3.3 volts, B about "
        "minus 0.7 volts, the 1N4148 protects the LED. If A shows 5 volts, stop and do not connect the RX pin. If B shows about 0.7 volts in 2, "
        "the 1N4148 is turned round. If B shows about minus 0.7 volts in 2, pins 4 and 5 are swapped. If B shows about minus 4.5 volts in 3, the 1N4148 is missing. Datasheet limits and calculated values.",
    )
    _face(d, 110, 150, ("3", "5", "2", "4", "1"))
    d.text(196, 122, "Socket from the front", size=15, bold=True)
    d.text(196, 146, "pin 5 on the left,\npin 4 on the right")
    _face(d, 480, 150, ("1", "4", "2", "5", "3"))
    d.text(566, 122, "Socket from the solder side", size=15, bold=True)
    d.text(566, 146, "pin 4 on the left, pin 5 on the right.\nA plug seen from its pins looks\nthe same.")
    d.text(24, 262, "The box is on, the keyboard is not connected, and the wire to the RX pin is disconnected.", size=15, bold=True)
    top, low = 325, 425
    d.box(80, 375, 104, 50, "4.5 V", "3 × AA", kind="power")
    d.wire((80, 350), (80, top), (163, top), kind="analog")
    d.wire((80, 400), (80, low), (265, low), kind="analog")
    d.resistor((163, top), (207, top), "extra 220 Ω")
    d.text(208, top + 30, "never leave it out", anchor="middle", bold=True)
    d.wire((207, top), (265, top), kind="analog")
    d.text(265, top - 16, "DIN 4", anchor="middle")
    d.text(265, low + 26, "DIN 5", anchor="middle")
    d.parts.append(f'<rect x="540" y="292" width="130" height="164" rx="7" fill="{TINTS["analog"]}" stroke="{BLUE}" stroke-width="2"/>')
    d.text(605, 313, "6N137", size=15, anchor="middle", bold=True)
    d.resistor((308, top), (352, top), "220 Ω")
    d.wire((265, top), (308, top), kind="analog")
    d.wire((352, top), (570, top), (570, 350), kind="analog")
    d.wire((265, low), (570, low), (570, 400), kind="analog")
    d.terminal(265, top, "", kind="analog")
    d.terminal(265, low, "", kind="analog")
    d.diode((400, 385), (400, 365))
    d.wire((400, low), (400, 386), kind="analog")
    d.wire((400, 364), (400, top), kind="analog")
    d.text(386, 380, "1N4148", anchor="end")
    d.diode((570, 365), (570, 385))
    d.wire((570, 350), (570, 364), kind="analog")
    d.wire((570, 386), (570, 400), kind="analog")
    d.wire((480, top), (480, 352), kind="analog")
    d.wire((480, 398), (480, low), kind="analog")
    d.box(480, 375, 84, 46, "meter B", kind="analog")
    for x in (400, 480):
        d.dot(x, top, kind="analog")
        d.dot(x, low, kind="analog")
    d.text(555, top - 8, "2", anchor="middle", color=SOFT)
    d.text(555, low + 20, "3", anchor="middle", color=SOFT)
    d.wire((590, 367), (626, 367), kind="analog", arrow=True)
    d.wire((590, 383), (626, 383), kind="analog", arrow=True)
    d.wire((670, 350), (780, 350), kind="digital")
    d.text(684, 342, "6", anchor="middle", color=SOFT)
    d.text(684, 418, "5", anchor="middle", color=SOFT)
    d.wire((670, low), (740, low))
    d.wire((740, 350), (740, 366))
    d.wire((740, 412), (740, low))
    d.dot(740, 350, kind="digital")
    d.box(740, 389, 84, 46, "meter A", kind="analog")
    d.ground(740, low)
    d.text(768, 446, "box ground")
    d.terminal(780, 350, "", kind="digital")
    d.terminal(824, 350, "", kind="digital")
    d.text(842, 355, "RX")
    d.text(806, 330, "disconnected", anchor="middle")

    for n, (title, battery, a, b, meaning, kind) in enumerate(TESTS):
        x = 160 + n * 290
        d.text(x, 502, title, size=16, anchor="middle", bold=True)
        d.text(x, 524, battery, size=15, anchor="middle")
        d.box(x, 562, 200, 54, f"A: {a}", kind=kind)
        d.parts.pop()
        d.text(x, 557, f"A: {a}", size=15, anchor="middle", bold=True)
        d.text(x, 578, f"B: {b}", size=15, anchor="middle")
        d.text(x, 610, meaning, size=15, anchor="middle")
    for n, line in enumerate((
        "A shows 5 V: stop, and don't connect the RX pin.",
        "B shows about 0.7 V in 2: the 1N4148 is turned round.",
        "B shows about −0.7 V in 2: pins 4 and 5 are swapped.",
        "B shows about −4.5 V in 3: the 1N4148 is missing.",
    )):
        d.text(24, 650 + n * 24, line, size=15, bold=True)
    d.text(24, 756, "Datasheet limits and calculated values, for the 6N137 with 1 kΩ to 3.3 V.\n"
           "The 1 kΩ and the supply of the chip aren't drawn. Meter B has its red probe on chip pin 2, meter A its black one on ground.", color=SOFT)
    return d


def _face(d, cx, cy, pins):
    d.parts.append(f'<circle cx="{cx}" cy="{cy}" r="68" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>')
    d.parts.append(f'<path d="M{cx - 10},{cy - 67}v14h20v-14" fill="none" stroke="{INK}" stroke-width="2"/>')
    for n, pin in enumerate(pins):
        angle = math.radians(180 - n * 45)
        x, y = cx + 44 * math.cos(angle), cy + 44 * math.sin(angle)
        fill = BLUE if pin in "45" else PANEL
        d.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="5.5" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
        tx, ty = cx + 25 * math.cos(angle), cy + 25 * math.sin(angle)
        d.text(round(tx, 1), round(ty + 5, 1), pin, size=16 if pin in "45" else 14, anchor="middle", bold=pin in "45")

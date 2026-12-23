"""A MIDI output from an ESP32: two resistors and a five-pin DIN socket.

Values from the car tempo project, where it worked with a volca sample. Pin positions as in midi_in_battery_test.py.
"""

import math

from sketch import INK, KINDS, PANEL, SOFT, Drawing

BLUE = KINDS["analog"][0]
RADIUS, CX, CY = 112, 700, 196


def draw():
    d = Drawing(
        900, 470,
        "MIDI out: two resistors and a socket",
        "Three wires from an ESP32 to a five-pin DIN socket, drawn from the solder side with the notch on top. From there the pins are, "
        "from left to right, 1, 4, 2, 5, 3. The 3.3 volt pin goes through 47 ohms to DIN pin 4. GPIO25 goes through 47 ohms to DIN pin 5. "
        "Ground goes to DIN pin 2. Pins 1 and 3 stay free. From the front the socket is a mirror image: 3, 5, 2, 4, 1. "
        "Use the 3.3 volt pin, never 5 volts, and connect the wires with USB unplugged. This circuit worked with a volca sample.",
    )
    d.parts.append(f'<circle cx="{CX}" cy="{CY}" r="{RADIUS}" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>')
    d.parts.append(f'<path d="M{CX - 13},{CY - RADIUS + 1}v18h26v-18" fill="none" stroke="{INK}" stroke-width="2"/>')
    d.text(CX, CY - 40, "solder side", anchor="middle", color=SOFT)
    places = {}
    for n, pin in enumerate("14253"):
        angle = math.radians(180 - n * 45)
        places[pin] = (round(CX + 76 * math.cos(angle)), round(CY + 76 * math.sin(angle)))
    high, ground, low = places["4"][1], 338, 398
    d.box(110, 316, 150, 224, "ESP32", "power it over USB", kind="digital")
    d.wire((186, high), places["4"], kind="analog")
    d.wire((186, low), (places["5"][0], low), places["5"], kind="analog")
    d.wire((186, ground), (CX, ground), places["2"])
    for y, name in ((high, "3V3"), (ground, "GND"), (low, "GPIO25")):
        d.text(200, y - 9, name, size=15, bold=True)
    for y in (high, low):
        d.resistor((390, y), (434, y), "47 Ω")
    for pin, (x, y) in places.items():
        used = pin in "425"
        d.parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{BLUE if pin in "45" else INK if used else PANEL}" stroke="{INK}" stroke-width="1.5"/>')
        angle = math.atan2(y - CY, x - CX)
        d.text(round(CX + 50 * math.cos(angle)), round(CY + 50 * math.sin(angle) + 5), pin, size=16, anchor="middle", bold=used)
    d.text(24, 72, "Connect the wires with USB unplugged.\nUse the 3.3 V pin, never 5 V.", size=15, bold=True)
    d.text(24, 126, "From the front the socket is a mirror image,\nand the pins are 3, 5, 2, 4, 1.")
    d.text(24, 452, "Pins 1 and 3 stay free. This circuit worked with a volca sample.", color=SOFT)
    return d

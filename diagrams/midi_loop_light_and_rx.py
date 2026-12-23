"""The MIDI current loop, the optocoupler and the RX pin.

Loop, resistors and the diode: MIDI specification CA-033, 5 V sender. Chip pins and supply: Vishay 6N137 datasheet.
Output pulled up to 3.3 V: kuba-esp32-dco README. The 1 kilohm is an example inside the datasheet's range.
"""

from sketch import INK, KINDS, PAPER, SILVER, SOFT, TINTS, Drawing

BLUE = KINDS["analog"][0]
TOP, LOW, SHIELD = 170, 300, 385
STEPS = (
    ("1", "For a 0 the keyboard closes its switch, and current runs out of pin 4 and back into pin 5."),
    ("2", "The current lights the LED inside the chip."),
    ("3", "The light closes the switch on the other side. No wire goes across, only light."),
    ("4", "The closed switch pulls the RX pin down to about 0 V."),
    ("5", "No current, no light: the switch opens and the 1 kΩ holds the RX pin at 3.3 V."),
)


def draw():
    d = Drawing(
        900, 690,
        "From the cable through the light to the RX pin",
        "Circuit in two halves. Left, the keyboard's MIDI OUT with a 5 volt supply: 5 volts through 220 ohms to DIN "
        "pin 4, DIN pin 5 through 220 ohms to a switch that goes to the keyboard's ground, and DIN pin 2 on the "
        "keyboard's ground. The MIDI cable joins 4 to 4, 5 to 5 and 2 to 2. Right, the box: DIN pin 4 through 220 ohms "
        "to chip pin 2, the plus side of the LED in a 6N137 optocoupler. The other side of the LED, chip pin 3, goes to DIN pin "
        "5. A 1N4148 diode lies across the LED the other way round, with its bar on the side of the 220 ohms. DIN "
        "pin 2 is connected to nothing. Light goes from the LED to a switch between chip pin 6 and chip pin 5, the "
        "box ground. Chip pin 6 goes to the RX pin, and 1 kilohm goes from there to 3.3 volts, never to 5 volts. Chip pin 8 gets "
        "5 volts from the box, 100 nanofarads go from pin 8 to pin 5, pin 7 stays free. "
        + " ".join(f"{n}: {t}" for n, t in STEPS)
        + " The 1 kilohm is an example, the datasheet allows 330 ohms to 4 kilohms.",
    )
    # keyboard
    _area(d, 24, 66, 216, 372)
    d.text(40, 92, "Keyboard, MIDI OUT", size=15, bold=True)
    d.text(44, TOP - 14, "5 V", bold=True)
    d.resistor((44, TOP), (220, TOP), "220 Ω")
    d.wire((44, TOP), (110, TOP), kind="analog")
    d.wire((154, TOP), (240, TOP), kind="analog")
    d.resistor((70, LOW), (220, LOW), "220 Ω")
    d.wire((167, LOW), (240, LOW), kind="analog")
    d.wire((123, LOW), (70, LOW), (70, 318), kind="analog")
    _switch(d, 70, 318, 362)
    d.wire((70, 362), (70, SHIELD), (240, SHIELD))
    d.dot(70, SHIELD)
    d.ground(70, SHIELD)
    d.text(98, 424, "keyboard's ground")
    _number(d, 48, 336, "1")
    # cable
    d.wire((240, TOP), (385, TOP), kind="analog")
    d.wire((300, TOP), (324, TOP), kind="analog", arrow=True)
    d.wire((385, LOW), (240, LOW), kind="analog")
    d.wire((324, LOW), (300, LOW), kind="analog", arrow=True)
    d.wire((240, SHIELD), (385, SHIELD))
    d.text(312, 92, "MIDI cable", size=15, anchor="middle", bold=True)
    for y, pin in ((TOP, "4"), (LOW, "5"), (SHIELD, "2")):
        kind = "plain" if pin == "2" else "analog"
        d.terminal(240, y, "", kind=kind)
        d.text(256, y - 12, f"DIN {pin}")
    # box
    _area(d, 385, 66, 491, 372)
    d.text(401, 92, "The box, MIDI IN", size=15, bold=True)
    for y, pin in ((TOP, "4"), (LOW, "5"), (SHIELD, "2")):
        d.terminal(385, y, "", kind="plain" if pin == "2" else "analog")
        d.text(371, y - 12, pin, anchor="end")
    d.text(401, SHIELD + 5, "connected to nothing,")
    d.text(401, SHIELD + 24, "never to the box ground")
    d.parts.append(f'<rect x="572" y="112" width="170" height="226" rx="7" fill="{TINTS["analog"]}" stroke="{BLUE}" stroke-width="2"/>')
    d.text(657, 134, "6N137", size=15, anchor="middle", bold=True)
    d.wire((722, 112), (722, 84), kind="power")
    d.text(714, 100, "5 V", anchor="end", bold=True)
    d.text(722, 130, "8", anchor="middle", color=SOFT)
    d.resistor((390, TOP), (500, TOP), "220 Ω")
    d.wire((390, TOP), (423, TOP), kind="analog")
    d.wire((467, TOP), (610, TOP), (610, 205), kind="analog")
    d.wire((390, LOW), (610, LOW), (610, 262), kind="analog")
    d.diode((520, 245), (520, 225))
    d.wire((520, LOW), (520, 246), kind="analog")
    d.wire((520, 224), (520, TOP), kind="analog")
    d.text(506, 240, "1N4148", anchor="end")
    d.dot(520, TOP, kind="analog")
    d.dot(520, LOW, kind="analog")
    d.diode((610, 205), (610, 262))
    d.text(588, TOP - 8, "2", anchor="middle", color=SOFT)
    d.text(588, LOW + 20, "3", anchor="middle", color=SOFT)
    _number(d, 588, 234, "2")
    d.wire((632, 226), (672, 226), kind="analog", arrow=True)
    d.wire((632, 244), (672, 244), kind="analog", arrow=True)
    _number(d, 652, 204, "3")
    d.wire((742, 190), (700, 190), (700, 212))
    _switch(d, 700, 212, 256)
    d.wire((700, 256), (700, 350))
    d.ground(700, 350)
    d.text(728, 372, "box ground")
    d.text(754, 182, "6", anchor="middle", color=SOFT)
    d.text(714, 354, "5", color=SOFT)
    d.wire((742, 190), (850, 190), kind="digital")
    d.dot(800, 190, kind="digital")
    d.resistor((800, 118), (800, 190))
    d.text(788, 160, "1 kΩ", anchor="end")
    d.text(800, 106, "3.3 V, never 5 V", anchor="middle", bold=True)
    d.terminal(850, 190, "", kind="digital")
    d.text(850, 218, "RX pin", anchor="middle", bold=True)
    _number(d, 780, 214, "4")
    _number(d, 828, 156, "5")
    d.text(24, 466, "Small gray numbers are the pins of the chip. 100 nF goes from pin 8 to pin 5. Pin 7 stays free.", color=SOFT)
    for n, (number, line) in enumerate(STEPS):
        y = 500 + n * 28
        _number(d, 36, y, number)
        d.text(58, y + 5, line, size=15)
    d.text(24, 652, "Drawn for a keyboard with a 5 V output. The loop is from the MIDI specification, the chip from its datasheet.\n"
           "1 kΩ is an example: the datasheet allows 330 Ω to 4 kΩ.", color=SOFT)
    return d


def _area(d, x, y, width, height):
    d.parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="{SILVER}" fill-opacity="0.55"/>')


def _switch(d, x, top, bottom):
    d.parts.append(f'<path d="M{x},{bottom}L{x + 17},{top + 4}" stroke="{INK}" stroke-width="2.5"/>')
    d.parts.append(f'<circle cx="{x}" cy="{top}" r="3.5" fill="{INK}"/><circle cx="{x}" cy="{bottom}" r="3.5" fill="{INK}"/>')


def _number(d, x, y, number):
    d.parts.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{INK}"/>')
    d.text(x, y + 5, number, anchor="middle", bold=True, color=PAPER)

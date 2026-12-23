"""The bench test of a pin: the ESP32 pulls it gently down and up, and a meter shows if anything pulls back.

ESP32 datasheet v5.3, table 5-3: the inner pull resistors are typically 45 kilohms. The readings are what follows from the
circuit, they were not measured. The test program is on the page.
"""

from sketch import KINDS, PAPER, SOFT, Drawing

ROWS = (
    ("about 0 V", "about 3.3 V", "Nothing pulls. At UP, press every button except reset.", True),
    ("clearly above 0 V", "about 3.3 V", "Something pulls up: a light, a resistor, another chip.", False),
    ("about 0 V", "clearly below 3.3 V", "Something pulls down: a light, a resistor, another chip.", False),
    ("in between, or jumps", "in between, or jumps", "A chip that sends, a knob, or a loose wire.", False),
)


def draw():
    d = Drawing(
        900, 632,
        "Pull gently, and see if something pulls back",
        "Top: the ESP32 runs the test program. Inside it, one of two weak resistors, about 45 kilohms each, pulls the pin to "
        "ground for 5 seconds and then the other pulls it to 3.3 volts for 5 seconds. The pin goes to the board, where something unknown may "
        "hang on it. A meter set to DC volts is connected between the pin and ground. Bottom: what the meter shows while the "
        "monitor says DOWN, while it says UP, and what it means. About 0 volts and about 3.3 volts: nothing pulls, so at UP press "
        "every button except reset. Clearly above 0 volts and about 3.3 volts: something pulls up, a light, a resistor or another "
        "chip. About 0 volts and clearly below 3.3 volts: something pulls down, a light, a resistor or another chip. In between or "
        "jumping at both: a chip that sends, a knob, or a loose wire. The same reading both times, or it jumps: treat the pin as "
        "taken and don't connect your part to it. A pin that passes can still go to a chip that only listens, be read at start, "
        "belong to memory or be used in your program. Expected readings from the circuit, not measured. Nothing of your own is connected to the pin.",
    )
    d.box(200, 158, 300, 168, "", kind="digital")
    d.text(66, 102, "ESP32 with the test program", size=15, bold=True)
    d.terminal(128, 134, "3.3 V", kind="power")
    d.ground(128, 200)
    d.wire((134, 134), (180, 134))
    d.resistor((180, 134), (246, 134))
    d.wire((128, 200), (180, 200))
    d.resistor((180, 200), (246, 200))
    d.text(213, 172, "about 45 kΩ each", anchor="middle", color=SOFT)
    # The switch that the program moves
    d.dot(252, 134)
    d.dot(252, 200)
    d.wire((300, 166), (258, 196))
    d.text(262, 138, "UP")
    d.text(262, 218, "DOWN")
    d.dot(300, 166, kind="analog")
    d.wire((300, 166), (650, 166), kind="analog")
    d.parts.append(f'<circle cx="350" cy="166" r="5" fill="{PAPER}" stroke="{KINDS["analog"][0]}" stroke-width="2"/>')
    d.text(364, 154, "the pin", size=15, bold=True)
    d.dot(500, 166, kind="analog")
    d.wire((500, 166), (500, 186), kind="analog")
    d.box(500, 208, 130, 44, "Meter", "DC volts")
    d.wire((500, 230), (500, 240))
    d.ground(500, 240)
    d.box(750, 166, 200, 76, "The board", "Is anything here\nthat pulls?")

    d.text(118, 308, "Meter at DOWN", size=15, anchor="middle", bold=True)
    d.text(310, 308, "Meter at UP", size=15, anchor="middle", bold=True)
    d.text(424, 308, "What it means", size=15, bold=True)
    for number, (down, up, meaning, free) in enumerate(ROWS):
        y = 340 + number * 42
        kind = "analog" if free else "plain"
        for x, value in ((118, down), (310, up)):
            d.box(x, y, 180, 34, "", kind=kind)
            d.text(x, y + 5, value, size=15, anchor="middle", bold=free)
        d.text(424, y + 5, meaning, size=15, bold=free)
    y = 340 + len(ROWS) * 42
    d.box(214, y, 372, 34, "", kind="power")
    d.text(214, y + 5, "the same both times, or it jumps", size=15, anchor="middle", bold=True)
    d.text(424, y + 5, "Treat the pin as taken. Don't connect your part to it.", size=15, bold=True)
    d.text(24, 564, "A pin that passes can still go to a chip that only listens, be read at start, belong to memory\n"
           "or be used in your program.", size=15, bold=True)
    d.text(24, 612, "Expected readings, from the circuit, not measured. Nothing of your own is connected to the pin.", color=SOFT)
    return d

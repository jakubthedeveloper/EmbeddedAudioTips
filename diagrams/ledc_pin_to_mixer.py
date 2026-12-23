"""From two ESP32 pins to a line input, from the listening setup in the README of the synthesizer."""

from sketch import PAPER, SOFT, Drawing

UP, DOWN, MID = 150, 250, 200
NODE, POT, GROUND = 390, 590, 345


def square(d, x, y, height, kind="analog"):
    step = 13
    points = [(x, y)]
    for n in range(3):
        a = x + 2 * n * step
        points += [(a, y - height), (a + step, y - height), (a + step, y), (a + 2 * step, y)]
    d.wire(*points, kind=kind)


def draw():
    d = Drawing(
        900, 540,
        "From two pins to the line input of a mixer",
        "Circuit. GPIO18 and GPIO19 of the ESP32, each switching between 0 and 3.3 volts, go through 10 kilohms each to one "
        "common point. There the two waves are mixed, around 1.65 volts when both play. From that point a capacitor of 4.7 "
        "microfarads, plus on the side of the resistors, goes to the upper end of a potentiometer of 100 kilohms. Its "
        "lower end is on ground. After the capacitor the wave swings around 0 volts. The wiper, the middle lug, goes to the tip of the output jack and to "
        "a line input. The sleeve of the jack goes to ground and to GND of the ESP32. With the knob all the way up the "
        "output is up to 3.3 volts from top to bottom, more than line level, so start with the knob all the way down. Never connect "
        "headphones or a loudspeaker straight to a pin. Not for a microphone input with phantom power.",
    )
    d.text(24, 82, "ESP32", size=16, bold=True)
    for y, name in ((UP, "GPIO18"), (DOWN, "GPIO19")):
        d.resistor((200, y), (NODE, y))
        d.wire((125, y), (273, y), kind="analog")
        d.wire((317, y), (NODE, y), kind="analog")
        d.terminal(120, y, name, kind="analog")
        d.text(295, y - 18, "10 kΩ", size=16, anchor="middle")
        square(d, 140, y - 12, 24)
    d.wire((NODE, UP), (NODE, DOWN), kind="analog")
    d.capacitor((NODE, MID), (POT, MID))
    middle = (NODE + POT) / 2
    d.wire((NODE, MID), (middle - 5, MID), kind="analog")
    d.wire((middle + 5, MID), (POT, MID), kind="analog")
    d.dot(NODE, MID, kind="analog")
    d.text(middle - 16, MID - 10, "+", size=18, anchor="end", bold=True)
    d.text(middle, MID - 28, "4.7 µF", size=16, anchor="middle")
    d.text(NODE - 14, MID + 5, "mixed", anchor="end", color=SOFT)
    d.text(NODE + 12, MID + 34, "around 1.65 V\nwhen both play", color=SOFT)
    d.text(POT + 22, MID + 5, "around 0 V", color=SOFT)

    d.resistor((POT, MID), (POT, GROUND))
    wiper = (MID + GROUND) / 2
    d.wire((POT, MID), (POT, wiper - 22), kind="analog")
    d.wire((745, wiper), (POT + 9, wiper), kind="analog", arrow=True)
    d.text(POT - 18, wiper - 3, "VOLUME", size=15, anchor="end", bold=True)
    d.text(POT - 18, wiper + 17, "100 kΩ", size=16, anchor="end")
    d.text(675, wiper - 10, "middle lug", anchor="middle")
    d.terminal(750, wiper, "tip", side="right", kind="analog")
    d.text(750, wiper - 46, "Output jack,", size=15, bold=True)
    d.text(750, wiper - 26, "to a line input", size=15, bold=True)

    d.terminal(120, GROUND, "GND")
    d.wire((125, GROUND), (745, GROUND))
    d.terminal(750, GROUND, "sleeve", side="right")
    d.dot(POT, GROUND)
    d.ground(POT, GROUND)

    d.text(24, 424, "Start with VOLUME all the way down. At the top it gives up to 3.3 V from top to bottom,\nmore than line level.", size=16, bold=True)
    d.text(24, 480, "Never connect headphones or a loudspeaker straight to a pin.", size=16, bold=True)
    d.text(24, 510, "Only for a line input, not for a microphone input, where phantom power (48 V) could be on. The + of the capacitor faces the pins.", color=SOFT)
    return d

"""A test of the pad input with a 9 V battery and a meter, before it is connected. The voltages are calculated.

100k and 10k from the RudeBox README. The diode voltage is for the BAT85S of tip 13.
"""

from sketch import SOFT, Drawing

TESTS = (
    ("1. No diodes yet", "+ to the tip", "0.8 V", "the resistors are fine", "digital"),
    ("2. Diodes in", "+ to the tip", "0.2 V", "diode A works", "analog"),
    ("3. Battery turned round", "+ to the sleeve", "−0.2 V", "diode B works too", "analog"),
)


def draw():
    d = Drawing(
        900, 596,
        "Test the pad input before you connect it",
        "Above, a circuit: a 9 volt battery between the pad tip and the pad sleeve, 100 kilohms from the tip to the "
        "measuring point, and 10 kilohms, 1 nanofarad and two diodes from there to ground: A with its bar to ground, B with its bar to the signal. A meter set to DC volts sits "
        "between that point and ground, with the black probe always on ground. The wire to LINE IN is disconnected and the box is unplugged. Below, three "
        "readings. 1, without the diodes, plus to the tip: about 0.8 volts, the resistors are fine. If it is not, stop and do not put the diodes in. 2, with the diodes: "
        "about 0.2 volts, diode A works. 3, with the battery turned round: about minus 0.2 volts, diode B works too. "
        "Still 0.8 volts in 2: diode A does not conduct or sits the wrong way round. Still minus 0.8 volts in 3: the same "
        "for diode B. 0.00 volts: a short, or no contact. Calculated for a 9 volt battery, 100 kilohms in series, 10 "
        "kilohms to ground and BAT85S diodes; a large Schottky diode can read well under 0.2 volts.",
    )
    d.text(24, 62, "The box is unplugged, USB too, and the wire to LINE IN is disconnected.", size=15, bold=True)
    rail, ground = 125, 225
    d.box(75, 175, 100, 50, "9 V", "battery", kind="power")
    d.wire((75, 150), (75, rail), (155, rail))
    d.wire((75, 200), (75, ground), (155, ground))
    d.terminal(160, rail, "")
    d.terminal(160, ground, "")
    d.text(160, rail - 16, "pad tip", anchor="middle")
    d.text(160, ground + 26, "pad sleeve", anchor="middle")
    d.resistor((165, rail), (300, rail), "100 kΩ")
    d.wire((300, rail), (655, rail), kind="analog")
    d.wire((165, ground), (610, ground))
    d.resistor((300, rail), (300, ground), "10 kΩ")
    d.capacitor((400, rail), (400, ground), "1 nF")
    d.diode((480, rail), (480, ground), schottky=True)
    d.diode((530, ground), (530, rail), schottky=True)
    d.text(462, 162, "A", size=16, anchor="end", bold=True)
    d.text(548, 192, "B", size=16, bold=True)
    d.wire((610, rail), (610, 150))
    d.wire((610, 200), (610, ground))
    d.box(610, 175, 86, 50, "meter", "DC volts", kind="analog")
    for x in (300, 400, 480, 530, 610):
        d.dot(x, rail, kind="analog")
    for x in (300, 400, 480, 530):
        d.dot(x, ground)
    d.ground(400, ground)
    d.capacitor((655, rail), (725, rail), "100 nF")
    d.wire((655, rail), (685, rail), kind="analog")
    d.wire((695, rail), (725, rail), kind="analog")
    d.terminal(730, rail, "", kind="analog")
    d.terminal(790, rail, "LINE IN", side="right", kind="analog")
    d.text(760, rail + 32, "disconnected", anchor="middle")

    for n, (title, battery, reading, meaning, kind) in enumerate(TESTS):
        x = 160 + n * 290
        d.text(x, 300, title, size=16, anchor="middle", bold=True)
        d.text(x, 323, battery, size=15, anchor="middle")
        d.box(x, 358, 150, 44, f"about {reading}", kind=kind)
        d.text(x, 403, meaning, size=15, anchor="middle")
    for n, line in enumerate((
        "Reading 1 isn't about 0.8 V: stop, and don't put the diodes in.",
        "Still 0.8 V in 2: diode A doesn't conduct, or it sits the wrong way round.",
        "Still −0.8 V in 3: the same for diode B.",
        "0.00 V: a short, or no contact.",
    )):
        d.text(24, 446 + n * 24, line, size=15, bold=True)
    d.text(24, 554, "Calculated: 9 V battery, 100 kΩ in series, 10 kΩ to ground, BAT85S. A large Schottky can read well under 0.2 V.\n"
           "The black probe of the meter stays on ground in all three.", color=SOFT)
    return d

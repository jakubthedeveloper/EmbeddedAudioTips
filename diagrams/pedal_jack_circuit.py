"""The pedal input of DubVoxBox (docs/analog/README.md, Pedal input; docs/building.md)."""

from sketch import SOFT, Drawing

RAIL, NODE, CAP, CHIP = 210, 450, 640, 790
GROUND = 330


def draw():
    d = Drawing(
        900, 492,
        "Three small parts between the pedal and the converter",
        "Circuit. 3.3 volts, from the converter's own supply, goes through the pull-up resistor, 3.9 kilohms, to a "
        "point that is joined to the tip of the jack. From this point 620 ohms go to the input of the converter, an "
        "ADS7830, and 100 nanofarads go from that input to ground. The sleeve of the jack goes to ground. The pedal is "
        "plugged in between tip and sleeve and works as a variable resistor, small with the heel down and large with "
        "the toe down: 1 and 12 kilohms, measured on the plug of an M-Audio EX-P with its switch on M-Audio and its "
        "sensitivity knob at minimum. The two extra contacts of the jack, which close when it is empty, stay "
        "unconnected. The jack is only for a pedal without its own power. Never use 5 volts for the pull-up, and never "
        "connect 3.3 volts to the jack without a resistor.",
    )
    # The pedal, outside the box
    d.resistor((130, RAIL), (130, GROUND))
    d.wire((130, RAIL), (130, 248), kind="analog")
    d.wire((102, 292), (158, 248), arrow=True)
    d.wire((130, RAIL), (285, RAIL), kind="analog")
    d.wire((130, GROUND), (285, GROUND))
    d.text(24, 160, "Pedal", size=16, bold=True)
    d.text(24, 180, "a variable resistor", color=SOFT)
    d.text(164, 252, "heel down: 1 kΩ\ntoe down: 12 kΩ")

    # The box
    d.wire((295, RAIL), (NODE, RAIL), kind="analog")
    d.wire((295, GROUND), (CAP, GROUND))
    d.terminal(290, RAIL, "", kind="analog")
    d.terminal(290, GROUND, "")
    d.text(290, RAIL - 16, "Jack tip", anchor="middle", bold=True)
    d.text(290, GROUND + 26, "Jack sleeve", anchor="middle", bold=True)

    d.wire((NODE, 88), (NODE, 100), kind="power")
    d.resistor((NODE, 100), (NODE, RAIL))
    d.terminal(NODE, 84, "3.3 V, the converter's own supply", side="right", kind="power")
    d.text(NODE + 20, 150, "Pull-up, 3.9 kΩ", size=16, bold=True)

    d.resistor((NODE, RAIL), (CAP, RAIL))
    middle = (NODE + CAP) / 2
    d.wire((NODE, RAIL), (middle - 22, RAIL), kind="analog")
    d.wire((middle + 22, RAIL), (CHIP - 80, RAIL), kind="analog", arrow=True)
    d.text(middle, RAIL + 30, "620 Ω", size=16, anchor="middle")
    d.capacitor((CAP, RAIL), (CAP, GROUND))
    d.text(CAP + 24, 275, "100 nF", size=16)
    d.dot(NODE, RAIL, kind="analog")
    d.dot(CAP, RAIL, kind="analog")
    d.box(CHIP, RAIL, 160, 62, "Converter", "ADS7830, 0 to 255", kind="digital")
    d.dot(NODE, GROUND)
    d.ground(NODE, GROUND)

    d.text(24, 402, "Never connect 3.3 V to the jack without a resistor, and never use 5 V for the pull-up.", size=15, bold=True)
    d.text(24, 426, "Only for a pedal without its own power. The jack's extra contacts, which close when it is empty, stay free.", size=15)
    d.text(24, 456, "1 and 12 kΩ: measured on the plug of an M-Audio EX-P, its switch on M-Audio, its sensitivity knob at\n"
           "minimum. Other pedals can differ.", color=SOFT)
    return d

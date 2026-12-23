"""Samplotron's output and ground wiring, from docs/documentation.md in its repository."""

from sketch import INK, KINDS, PANEL, PAPER, SOFT, Drawing

STAR = (500, 400)


def draw():
    d = Drawing(
        900, 570,
        "Five ground wires, one point, and the box apart",
        "The wiring inside Samplotron. One headphone channel of the audio board goes to one end "
        "of the volume potentiometer, and its middle contact goes to the tip of the output jack. "
        "Five ground wires meet at one star point: headphone ground, the ESP32 GND pin, the minus "
        "of the isolator's 5 V output, the other end of the potentiometer and the sleeve of the output jack. "
        "The metal box is not connected, and the jack does not touch it. A crossed-out wire from the star point to the box shows "
        "an earlier version, where noise from the screen got into the output. The minus of the 9 V "
        "adapter does not go to the star point. The wiring of the screen is not shown. This is only for a "
        "low-voltage box with a separate adapter. With mains voltage inside, the metal case must "
        "go to protective earth.",
    )
    d.parts.append(
        f'<rect x="40" y="66" width="760" height="420" rx="12" fill="none" stroke="{SOFT}" stroke-width="7"/>'
    )
    # The hole for the jack: its metal does not touch the wall.
    d.parts.append(f'<rect x="792" y="172" width="16" height="126" fill="{PAPER}"/>')
    d.text(60, 98, "metal box", size=15, color=SOFT, bold=True)

    d.parts.append(
        f'<rect x="80" y="122" width="190" height="210" rx="7" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'
    )
    d.text(96, 148, "Audio board", size=15, bold=True)
    d.text(96, 167, "with the ESP32", size=14, color=SOFT)
    for y, name, kind in ((195, "headphone tip", "analog"), (245, "headphone ground", "plain"), (300, "ESP32 GND pin", "plain")):
        d.terminal(270, y, name, kind=kind)
    d.parts.append(
        f'<rect x="80" y="368" width="190" height="84" rx="7" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'
    )
    d.text(96, 393, "Isolator output, 5 V", size=15, bold=True)
    d.terminal(270, 430, "minus")
    d.text(80, 471, "the 9 V adapter's minus does not go here", size=14)
    d.box(400, 126, 190, 70, "OLED screen", "source of the noise,\nwiring not shown")

    pot = 500
    d.wire((275, 195), (pot, 195), kind="analog")
    d.resistor((pot, 195), (pot, 305))
    d.wire((pot, 194), (pot, 228), kind="analog")
    d.text(pot - 18, 255, "volume", size=14, anchor="end")
    d.wire((640, 195), (600, 195), (600, 250), (pot + 9, 250), kind="analog", arrow=True)
    d.wire((640, 195), (795, 195), kind="analog")
    d.terminal(800, 195, "tip", side="right", kind="analog")
    d.terminal(800, 275, "sleeve", side="right")
    d.text(780, 140, "output jack,", size=15, anchor="end", bold=True)
    d.text(780, 159, "not touching the box", size=14, anchor="end")

    d.wire((pot, 305), STAR)
    d.wire((275, 245), (370, 245), STAR)
    d.wire((275, 300), (330, 300), STAR)
    d.wire((275, 430), (380, 430), STAR)
    d.wire((795, 275), (690, 275), STAR)
    d.parts.append(f'<circle cx="{STAR[0]}" cy="{STAR[1]}" r="10" fill="{INK}"/>')
    d.text(STAR[0] + 24, STAR[1] + 12, "star point", size=16, bold=True)

    d.wire((STAR[0], 410), (STAR[0], 483), kind="power")
    d.parts.append(f'<path d="M488,436l24,24M512,436l-24,24" stroke="{KINDS["power"][0]}" stroke-width="4"/>')
    d.text(524, 453, "an earlier version, now removed:\nit let the screen's noise into the output", size=14)

    d.wire((40, 530), (74, 530), kind="analog")
    d.text(82, 535, "sound", size=14, color=SOFT)
    d.wire((160, 530), (194, 530))
    d.text(202, 535, "ground", size=14, color=SOFT)
    d.text(300, 525, "Only for a low-voltage box with a separate adapter.", size=14, bold=True)
    d.text(300, 545, "With mains voltage inside, the metal case must go to protective earth.", size=14)
    return d

"""The clamps of RudeBox (README.md, Pad input wiring) and the codec send of DubVoxBox (docs/analog/README.md)."""

from sketch import SOFT, Drawing

SOURCE, JACK, CODEC = 120, 590, 800


def signal(d, y, start, *parts):
    """The signal wire, broken where a (left, right) part stands on it, with the parts' leads in its colour."""
    x = start
    for left, right, body in parts:
        middle = (left + right) / 2
        d.wire((x, y), (middle - body / 2, y), kind="analog")
        x = middle + body / 2
    d.wire((x, y), (CODEC - 50, y), kind="analog", arrow=True)


def board(d, y):
    d.capacitor((655, y), (715, y))
    d.box(CODEC, y, 100, 44, "Codec", kind="digital")


def finish(d, y, source):
    d.terminal(SOURCE, y, source, kind="analog")
    d.terminal(JACK, y, "", kind="analog")
    d.text(JACK, y - 22, "LINE IN", anchor="middle")


def draw():
    d = Drawing(
        900, 580,
        "Two ways to keep a codec input safe",
        "Two simplified circuits. For the drum pad, the pad tip goes through 100 kilohms to a point from which 10 "
        "kilohms and two Schottky diodes in opposite directions go to ground, and then through 100 nanofarads to LINE "
        "IN. The diodes open at about 0.2 to 0.3 volts. For the voice, the op-amp goes through 1 microfarad, with the plus side to "
        "the op-amp, and 12 kilohms to a point from which 15 kilohms go to ground, and then to LINE IN. The codec gets "
        "about 42 percent of the voltage, quiet or loud. In both, the board's own capacitor stands between "
        "LINE IN and the codec. The capacitors block the steady voltage. Never connect the divider straight to the "
        "codec pin. The pad's 1 nanofarad filter is left out. The diode voltage and the 42 percent, which includes "
        "the codec's own 20 kilohms, are calculated.",
    )
    pad, voice, drop = 126, 366, 92

    d.text(24, 72, "Drum pad: two clamps", size=15, bold=True)
    d.resistor((150, pad), (220, pad), "100 kΩ")
    d.capacitor((495, pad), (555, pad), "100 nF")
    board(d, pad)
    signal(d, pad, SOURCE, (150, 220, 44), (495, 555, 10), (655, 715, 10))
    finish(d, pad, "Pad tip")
    d.resistor((255, pad), (255, pad + drop), "10 kΩ")
    d.diode((365, pad), (365, pad + drop), schottky=True)
    d.diode((445, pad + drop), (445, pad), schottky=True)
    d.wire((255, pad + drop), (445, pad + drop))
    for x in (255, 365, 445):
        d.dot(x, pad, kind="analog")
    d.dot(365, pad + drop)
    d.ground(365, pad + drop)
    d.text(490, pad + 55, "Closed for a small voltage. Open at about\n0.2-0.3 V and send the rest to ground.")

    d.text(24, 312, "Voice: a voltage divider", size=15, bold=True)
    d.capacitor((150, voice), (220, voice), "1 µF")
    d.text(168, voice - 6, "+", anchor="middle")
    d.resistor((255, voice), (335, voice), "12 kΩ")
    board(d, voice)
    signal(d, voice, SOURCE, (150, 220, 10), (255, 335, 44), (655, 715, 10))
    finish(d, voice, "Op-amp")
    d.resistor((445, voice), (445, voice + drop), "15 kΩ")
    d.dot(445, voice, kind="analog")
    d.ground(445, voice + drop)
    d.text(540, voice + 55, "Always passes the same share, about 42 %,\nof a quiet voice and of a loud one.")

    for y in (pad, voice):
        d.text(688, y - 22, "board's own", anchor="middle", color=SOFT)
    d.text(24, 520, "Connect the divider on the LINE IN side of the board's capacitor, never straight to the codec pin.", bold=True)
    d.text(24, 546, "Simplified: the pad's 1 nF filter is left out. Calculated: the diode voltage, and the 42 %, which includes\n"
           "the codec's own 20 kΩ.", color=SOFT)
    return d

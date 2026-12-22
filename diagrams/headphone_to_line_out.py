"""One headphone channel to a line output, from the wiring table in Samplotron's docs/documentation.md."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 460,
        "One headphone channel becomes a line output",
        "The tip of a stereo plug in the headphone socket goes to one outer lug of the volume potentiometer, the "
        "loud end. The wiper, the middle lug, goes to the tip of the output jack. The other outer lug, the quiet end, goes to "
        "the star point. The sleeve of the headphone plug, the GND pin of the ESP32, the sleeve of the output jack "
        "and the minus of the isolator's 5 V output each have their own wire to the star point. The minus of the 9 V "
        "adapter does not go there. The star point is not connected to the metal box. The ring stays unconnected.",
    )
    pot, star = 440, 345
    d.text(24, 66, "Stereo plug in the headphone socket", size=15, bold=True)
    d.text(876, 66, "Output jack, to the mixer", size=15, bold=True, anchor="end")
    d.terminal(150, 100, "tip (left)", kind="analog")
    d.terminal(150, 150, "ring (right)")
    d.text(168, 155, "not connected", color=SOFT)
    d.terminal(150, 215, "sleeve")
    d.wire((155, 100), (pot, 100), (pot, 121), kind="analog")
    d.resistor((pot, 120), (pot, 215))
    d.wire((pot, 119), (pot, 145), kind="analog")  # over the lead, which resistor() draws in ink
    d.text(pot - 24, 163, "VOLUME\npotentiometer", anchor="end")
    d.text(pot + 14, 132, "loud end")
    d.text(pot + 14, 211, "quiet end")
    d.wire((745, 167), (pot + 9, 167), kind="analog", arrow=True)
    d.text(620, 157, "wiper (middle lug)", anchor="middle")
    d.terminal(750, 167, "tip", side="right", kind="analog")
    d.terminal(750, 215, "sleeve", side="right")

    d.wire((pot, 215), (pot, star))
    d.wire((155, 215), (pot, star))
    d.wire((745, 215), (pot, star))
    d.text(24, star - 28, "Audio board", size=15, bold=True)
    d.terminal(150, star, "ESP32 GND pin")
    d.wire((155, star), (pot, star))
    d.text(876, star - 28, "Isolator output, 5 V", size=15, bold=True, anchor="end")
    d.terminal(750, star, "minus", side="right")
    d.wire((745, star), (pot, star))
    d.text(876, star + 32, "the 9 V adapter's minus does not go here", anchor="end")
    d.dot(pot, star)
    d.ground(pot, star)
    d.text(pot, 394, "star point", size=15, bold=True, anchor="middle")
    d.text(pot, 418, "not connected to the metal box", anchor="middle", color=SOFT)
    return d

"""VOLUME and the output stage (U1C) of the DubVoxBox analog board, from its docs/analog/README.md."""

import math

from gain_knob_and_its_curve import op_amp, plus, vref
from sketch import SOFT, Drawing


def shape(d, x, y, sign):
    """One period that is not symmetric, so it shows which way up it is."""
    f = lambda t: math.sin(t) + 0.5 * math.sin(2 * t) if t < math.pi else 0.45 * math.sin(t)
    d.wire(*[(x - 30 + i, round(y - sign * 17 * f(2 * math.pi * i / 60), 1)) for i in range(61)], kind="analog")


def draw():
    d = Drawing(
        940, 420,
        "VOLUME, and an amplifier to drive the cable",
        "The output of SUM, pin 7, goes through 10 uF, plus to pin 7, to the top of the VOLUME knob. Its other end is on ground. The "
        "wiper goes through 1 uF and 100 k, plus of the capacitor to the 100 k, to the minus input of the output stage, pin 9, and 100 k leads from its "
        "output, pin 8, back to pin 9. The plus input, pin 10, is at 4.9 V. Pin 8 goes through 10 uF, plus to pin 8, and 100 ohm to "
        "the output jack, with 100 k to ground. The wave comes out of SUM upside down, and the output stage turns it "
        "the right way up again.",
    )
    y, w = 170, 235
    d.text(24, y + 5, "from SUM", bold=True)
    d.wire((100, y), (155, y), kind="analog")
    d.capacitor((155, y), (165, y), "10 µF")
    plus(d, 160, y)
    d.wire((165, y), (225, y), (225, 213), kind="analog")
    d.resistor((225, 213), (225, 257))
    d.wire((225, 257), (225, 280))
    d.text(205, 240, "VOLUME", anchor="end", bold=True)
    d.text(205, 259, "10 to 50 k", anchor="end")
    d.ground(225, 280)
    d.wire((290, w), (234, w), kind="analog", arrow=True)
    d.capacitor((290, w), (300, w), "1 µF")
    plus(d, 295, w, side="right")
    d.wire((300, w), (358, w), kind="analog")
    d.resistor((358, w), (402, w), "100 k")
    d.wire((402, w), (490, w), kind="analog")
    d.dot(450, w, kind="analog")
    op_amp(d, 490, w + 25, top="−", bottom="+", pins=("9", "10", "8"))
    d.wire((490, w + 50), (460, w + 50), (460, w + 68), kind="power")
    vref(d, 460, w + 68)
    d.wire((450, w), (450, 150), (508, 150), kind="analog")
    d.resistor((508, 150), (552, 150), "100 k")
    out = w + 25
    d.wire((552, 150), (610, 150), (610, out), kind="analog")
    d.wire((580, out), (650, out), kind="analog")
    d.dot(610, out, kind="analog")
    d.capacitor((650, out), (660, out), "10 µF")
    plus(d, 655, out)
    d.wire((660, out), (713, out), kind="analog")
    d.resistor((713, out), (757, out), "100 Ω")
    d.wire((757, out), (845, out), kind="analog")
    d.dot(800, out, kind="analog")
    d.wire((800, out), (800, 280), kind="analog")
    d.resistor((800, 280), (800, 324))
    d.wire((800, 324), (800, 340))
    d.text(782, 307, "100 k", anchor="end")
    d.ground(800, 340)
    d.terminal(850, out, "", kind="analog")
    d.text(864, out - 3, "output\njack", bold=True)
    shape(d, 130, 105, -1)
    d.text(170, 110, "upside down", color=SOFT)
    shape(d, 780, 190, 1)
    d.text(820, 195, "right way up", color=SOFT)
    d.text(24, 400, "Small parts are left out. Waves: an illustration.", color=SOFT)
    return d

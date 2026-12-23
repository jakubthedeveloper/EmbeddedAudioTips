"""The gain stage of the DubVoxBox analog board (U1A), with its newest values, from its docs/analog/README.md."""

import math

from sketch import INK, KINDS, PANEL, SOFT, Drawing


def op_amp(d, x, y, top="+", bottom="−", pins=("", "", ""), name=""):
    """A triangle whose tip is at (x + 90, y); the inputs are at (x, y - 25) and (x, y + 25). pins: top, bottom, tip."""
    d.parts.append(
        f'<path d="M{x},{y - 50}V{y + 50}L{x + 90},{y}Z" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'
    )
    d.text(x + 9, y - 20, top, size=16, bold=True)
    d.text(x + 9, y + 31, bottom, size=16, bold=True)
    d.text(x + 24, y + 5, name, bold=True)
    d.text(x - 6, y - 31, pins[0], anchor="end", color=SOFT)
    d.text(x - 6, y + 19, pins[1], anchor="end", color=SOFT)
    d.text(x + 92, y - 8, pins[2], color=SOFT)


def plus(d, x, y, side="left"):
    """The plus side of an electrolytic capacitor centred on (x, y): left or right of it, or on top."""
    dx, dy = {"left": (-15, 24), "right": (15, 24), "top": (-22, -7)}[side]
    d.text(x + dx, y + dy, "+", size=17, anchor="middle", bold=True)


def vref(d, x, y):
    d.text(x, y + 18, "4.9 V", anchor="middle", bold=True, color=KINDS["power"][0])


def draw():
    d = Drawing(
        940, 470,
        "GAIN: one knob sets how much bigger",
        "Left, the gain stage. The input goes through 100 nF to the plus input, pin 3, which 470 k ties to the 4.9 V "
        "reference. The output, pin 1, goes back to the minus input, pin 2, through 10 k. From pin 2, 3.3 k, the 100 k "
        "GAIN knob and 47 uF, plus to the knob, lead to ground. Right, the calculated gain: 0.8 dB, or 1.1 times, with the knob at 100 k; "
        "1.5 dB at 50 k; 4.9 dB at 10 k; and 12.1 dB, or 4 times, at 0. Small parts are left out of the drawing.",
    )
    x, y = 270, 165
    top, minus = y - 25, y + 25
    d.terminal(75, top, "in", kind="analog")
    d.capacitor((130, top), (140, top), "100 nF")
    d.wire((80, top), (130, top), kind="analog")
    d.wire((140, top), (x, top), kind="analog")
    d.dot(195, top, kind="analog")
    d.wire((195, top), (195, 162), kind="analog")
    d.resistor((195, 162), (195, 206))
    d.wire((195, 206), (195, 226), kind="power")
    d.text(180, 188, "470 k", anchor="end")
    vref(d, 195, 226)
    op_amp(d, x, y, pins=("3", "2", "1"))
    d.wire((x + 90, y), (455, y), kind="analog", arrow=True)
    d.text(462, y + 5, "out")
    d.dot(400, y, kind="analog")
    d.wire((x, minus), (245, minus), (245, 275))
    d.wire((400, y), (400, 275), kind="analog")
    d.resistor((245, 275), (400, 275), "10 k")
    d.dot(245, 275)
    d.resistor((245, 275), (245, 335), "3.3 k")
    d.resistor((245, 335), (245, 392))
    d.text(276, 370, "GAIN knob, 100 k", bold=True)
    d.parts.append(f'<path d="M224,378L266,349M266,349l-9,1M266,349l-4,8" stroke="{INK}" stroke-width="2" fill="none"/>')
    d.capacitor((245, 392), (245, 428), "47 µF")
    plus(d, 245, 410, side="top")
    d.ground(245, 428)
    d.text(24, 450, "Small parts are left out.", color=SOFT)

    c = d.chart(590, 110, 905, 380, (0, 100), (0, 13))
    d.text(590 - 40, 70, "How much bigger (calculated)", size=16, bold=True)
    c.y_axis({0: "0 dB", 3: "3", 6: "6", 9: "9", 12: "12"}, "")
    c.x_axis({0: "100 k", 50: "50 k", 90: "10 k", 100: "0"}, "resistance of the knob, turning it up →")
    gain = lambda k: 20 * math.log10(1 + 10 / (3.3 + k))
    c.curve([(100 - k / 2, gain(k / 2)) for k in range(200, -1, -1)])
    for k, label, dx, dy in ((100, "1.1 times", 8, -12), (50, "1.2 times", 0, -14), (10, "1.75 times", -10, -8), (0, "4 times", -10, -7)):
        d.dot(c.x(100 - k), c.y(gain(k)), kind="analog")
        d.text(c.x(100 - k) + dx, c.y(gain(k)) + dy, label, anchor="start" if k == 100 else "middle" if k == 50 else "end")
    return d

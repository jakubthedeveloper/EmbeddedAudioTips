"""Peak voltage at the codec against peak voltage before the protection. Calculated for DubVoxBox.

The op-amp rests at 4.90 V (measured, docs/analog/README.md, Hum). The 3.4 V assumes that it stops 1.5 V above
ground, typical for the old die of the TL074AC (TI SLOS080W, section 5.8). The new die gets almost to ground
(section 5.7), and section 9.1.1 allows both in the same part number.
"""

from clamps_or_divider_wave import LIMIT, SERIES, TO_GROUND, clamped, divided
from sketch import KINDS, SOFT, Drawing

ASSUMED, TO_THE_GROUND = 3.4, 4.9
END, TOP = 6, 3


def thin(d, c, start, end):
    (x1, y1), (x2, y2) = start, end
    d.parts.append(f'<path d="M{c.x(x1):g},{c.y(y1):g}L{c.x(x2):g},{c.y(y2):g}" '
                   f'stroke="{KINDS["analog"][0]}" stroke-width="1"/>')


def draw():
    d = Drawing(
        900, 560,
        "The divider protects only up to a known voltage",
        "A calculated chart of the highest voltage at the codec input against the highest voltage before the protection, "
        "from 0 to 6 volts, both counted from rest. The limit of the codec input is 1.95 volts. The two clamps stay "
        "at about 0.3 volts all the way. The divider rises in a straight line. If the op-amp stops 1.5 volts above "
        "ground, which is assumed, it pushes 3.4 volts and the codec gets 1.4 volts. If it goes all the way to ground, "
        "it pushes 4.9 volts and the codec gets about 2.0 volts, slightly over the limit. The limit is reached at "
        "4.7 volts with the codec's own 20 kilohms, and at 3.5 volts without them, shown as a thinner line.",
    )
    share = TO_GROUND / (SERIES + TO_GROUND)
    c = d.chart(90, 170, 640, 440, (0, END), (0, TOP))
    c.y_axis({0: "0", 1: "1 V", 2: "2 V", 3: "3 V"}, "highest voltage at the codec input")
    c.x_axis({n: f"{n} V" if n else "0" for n in range(END + 1)}, "highest voltage before the protection")
    for volts, label, anchor, shift in (
        (ASSUMED, "3.4 V, assumed: the op-amp\nstops 1.5 V above ground", "end", 6),
        (TO_THE_GROUND, "4.9 V: the op-amp goes\nall the way to ground", "start", -6),
    ):
        d.wire((c.x(volts), c.bottom), (c.x(volts), 112))
        d.text(c.x(volts) + shift, 80, label, anchor=anchor)

    limit = c.y(LIMIT)
    d.wire((c.left, limit), (c.right, limit), kind="power")
    d.text(c.right + 12, limit + 5, "limit, 1.95 V")
    thin(d, c, (0, 0), (TOP / share, TOP))
    d.text(c.x(TOP / share) + 10, c.y(TOP) + 5, "divider without the codec's 20 kΩ")
    c.curve([(0, 0), (END, divided(END))])
    d.text(c.right + 12, c.y(divided(END)) + 5, "divider with the codec's 20 kΩ")
    c.curve([(n / 20, clamped(n / 20)) for n in range(END * 20 + 1)], kind="plain")
    d.text(c.right + 12, c.y(clamped(END)) + 5, "two clamps")

    d.dot(c.x(LIMIT / share), limit, kind="power")
    d.text(c.x(ASSUMED) - 10, limit - 12, "3.5 V: the limit without the 20 kΩ", anchor="end")
    d.dot(c.x(LIMIT / divided(1)), limit, kind="power")
    d.text(c.x(TO_THE_GROUND) + 10, limit + 24, "4.7 V: the limit with the codec's 20 kΩ\n4.9 V: about 2.0 V, slightly over")
    d.dot(c.x(ASSUMED), c.y(divided(ASSUMED)), kind="analog")
    d.text(c.x(ASSUMED) + 12, c.y(divided(ASSUMED)) + 18, "1.4 V")
    d.dot(c.x(TO_THE_GROUND), c.y(divided(TO_THE_GROUND)), kind="analog")
    d.text(24, 504, "Calculated for 12 kΩ in series, 15 kΩ to ground and an op-amp that rests at 4.90 V, with BAT85S diodes as the\n"
           "example. Peaks counted from rest. The limit is for an ES8388 that is switched on, with a 3.3 V supply and its\n"
           "input resting at 1.65 V.", color=SOFT)
    return d

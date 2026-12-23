"""Why the voice needs a reference voltage. Voltages measured in DubVoxBox, docs/analog/README.md, section Hum;
the room at the output is 1.5 V from each end of the supply, typical in the TL074AC datasheet (SLOS080W p15)."""

import math

from sketch import INK, KINDS, SILVER, SOFT, Drawing

SUPPLY, VREF, EDGE, SWING = 8.85, 4.90, 1.5, 2.0


def draw():
    d = Drawing(
        900, 450,
        "Lift the voice to where the chip can work",
        "Two charts of the same tone, 2 V up and 2 V down, against a chip that runs between ground and 8.85 V. On the "
        "left the tone swings around 0 V, so almost all of it lies outside the room that the chip's output has, and is "
        "lost. On the right it swings around the reference, 4.9 V, and fits into that room, from 1.5 V to 7.35 V."
        " The supply and the reference were measured. The room is calculated with a typical 1.5 V from each end, and the tone is an "
        "illustration.",
    )
    for left, title, middle in ((90, "Around ground (0 V)", 0), (540, "Around the reference (4.9 V)", VREF)):
        c = d.chart(left, 110, left + 330, 385, (0, 1), (-2.6, 10))
        d.text(left, 72, title, size=16, bold=True)
        d.parts.append(
            f'<rect x="{left}" y="{c.y(SUPPLY - EDGE):.1f}" width="330" '
            f'height="{c.y(EDGE) - c.y(SUPPLY - EDGE):.1f}" fill="{SILVER}"/>'
        )
        c.y_axis({0: "0 V", SUPPLY: "8.85 V"}, "")
        d.wire((left, c.y(0)), (left + 330, c.y(0)))
        d.wire((left, c.y(SUPPLY)), (left + 330, c.y(SUPPLY)))
        d.text(left + 325, c.y(SUPPLY) - 8, "supply of the chip", anchor="end")
        points = [(i / 200, middle + SWING * math.sin(6 * math.pi * i / 200)) for i in range(201)]
        if middle:
            d.wire((left, c.y(VREF)), (left + 330, c.y(VREF)), kind="power")
            d.text(left - 9, c.y(VREF) + 4, "4.9 V", anchor="end", color=SOFT)
            c.curve(points)
            d.text(left + 165, c.y(EDGE) - 8, "the whole wave fits", anchor="middle", bold=True)
            d.text(left + 325, c.y(0) - 8, "ground", anchor="end")
        else:
            d.text(left + 165, c.y(5.3), "room for the sound", anchor="middle", color=INK)
            path = " ".join(f"{c.x(x):.1f},{c.y(y):.1f}" for x, y in points)
            d.parts.append(
                f'<polyline points="{path}" fill="none" stroke="{KINDS["analog"][0]}" stroke-width="2" opacity="0.45" '
                'stroke-dasharray="3 4"/>'
            )
            d.text(left + 165, c.y(-2.6) + 2, "outside the room: almost all of it is lost", anchor="middle", bold=True)
    d.text(
        24, 420,
        "Supply and reference: measured. Shaded room at the output: calculated, a typical 1.5 V from\n"
        "each end. The tone is an illustration.",
        color=SOFT,
    )
    return d

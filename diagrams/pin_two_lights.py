"""GPIO22 of the Audio Kit V2.2 with the CLIP LED of DubVoxBox: one pin, two lights, three states.

Audio Kit V2.2 schematic, sheet "Power" (VDD3V3, R14, LED4, IO22); DubVoxBox docs/analog/README.md (CLIP LED) and
docs/platform/FACTS.md (GPIO22). The path of the current comes from the wiring, it was not measured.
"""

from sketch import GLOW, INK, KINDS, LIT, PAPER, SOFT, Drawing

TOP, PIN, BOTTOM = 124, 262, 400
STATES = (
    (172, "The program hasn't set it yet", "lets go", "both glow", "through both"),
    (472, "The program sets it LOW", "0 V", "only the one on the board", "upper"),
    (772, "The program sets it HIGH", "3.3 V", "only the one on the panel", "lower"),
)


def resistor(d, x, y, color):
    d.parts.append(
        f'<rect x="{x - 8}" y="{y - 20}" width="16" height="40" fill="{PAPER}" stroke="{color}" stroke-width="2"/>'
    )


def light(d, x, y, color, fill, strength):
    """An LED drawn downwards, the way the current goes. strength: 0 dark, 0.4 a glow, 1 on."""
    if strength:
        d.parts.append(f'<circle cx="{x}" cy="{y}" r="{16 + 8 * strength:g}" fill="{fill}" opacity="{0.25 + 0.2 * strength:g}"/>')
    d.parts.append(
        f'<path d="M{x - 11},{y - 9}H{x + 11}L{x},{y + 9}Z" fill="{PAPER}"/>'
        f'<path d="M{x - 11},{y - 9}H{x + 11}L{x},{y + 9}Z" fill="{fill if strength else PAPER}" '
        f'fill-opacity="{strength or 1:g}" stroke="{color}" stroke-width="2"/>'
        f'<path d="M{x - 11},{y + 9}H{x + 11}" stroke="{color}" stroke-width="2"/>'
    )


def draw():
    d = Drawing(
        900, 514,
        "One pin, two lights",
        "The same wiring drawn three times. From 3.3 volts the way goes down through the resistor R14 and LED4, both on "
        "the audio board, to the pin GPIO22 of the ESP32. From the pin it goes on through 680 ohms and the red panel light to "
        "ground. On the left the program hasn't set the pin yet, so the pin lets go. Current runs from 3.3 volts through "
        "both lights to ground and both glow. In the middle the program sets the pin LOW, 0 volts. Current runs from 3.3 volts "
        "into the pin, only the light on the board is on, and the panel light is dark. On the right the program sets the pin HIGH, "
        "3.3 volts. Current runs from the pin to ground, only the panel light is on. LED4 and R14 are from the schematic of "
        "the ESP32 Audio Kit V2.2, 680 ohms and the panel light are in my box. Currents not measured.",
    )
    for x, title, level, result, path in STATES:
        upper, lower = path in ("through both", "upper"), path in ("through both", "lower")
        d.text(x, 74, title, size=15, anchor="middle", bold=True)
        for y1, y2, on in ((TOP, PIN, upper), (PIN, BOTTOM, lower)):
            d.wire((x, y1), (x, y2), kind="analog" if on else "digital")
        up, down = KINDS["analog" if upper else "digital"][0], KINDS["analog" if lower else "digital"][0]
        d.terminal(x, TOP - 6, "3.3 V", side="right", kind="analog" if upper else "digital")
        resistor(d, x, 158, up)
        d.text(x + 20, 163, "R14")
        glow = 0.45 if path == "through both" else 1
        light(d, x, 212, up, GLOW, glow if upper else 0)
        d.text(x + 34, 210, "LED4,\non the board")
        d.wire((x - 58, PIN), (x, PIN), kind="analog" if path != "through both" else "digital")
        d.dot(x, PIN, kind="analog")
        d.box(x - 96, PIN, 92, 54, "GPIO22", level, kind="digital")
        resistor(d, x, 308, down)
        d.text(x + 20, 313, "680 Ω")
        light(d, x, 362, down, LIT, glow if lower else 0)
        d.text(x + 34, 367, "panel light")
        d.ground(x, BOTTOM)
        d.text(x, 446, result, size=15, anchor="middle")
    d.text(24, 482, "Solid light blue: where the current runs. LED4 and R14: from the schematic of the ESP32 Audio Kit V2.2.\n"
           "680 Ω and the panel light: my box. Currents not measured.", color=SOFT)
    return d

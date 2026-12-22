"""Four checks with a multimeter: what is joined to ground and what must not touch the box."""

from sketch import INK, PAPER, SOFT, Drawing


def draw():
    d = Drawing(
        900, 510,
        "Four checks with a meter that beeps",
        "Only for a low-voltage box with a separate adapter. Never remove the earth wire of a "
        "mains device. Power off and every cable unplugged. With one probe on the star point the "
        "meter should beep on the sleeve of the output jack and on the ground contact of the "
        "volume knob. If it does not, a ground wire is missing. On bare metal of the box it "
        "should be silent. If it beeps, something joins ground to the box, so take jacks, knobs "
        "and screws off the box one at a time until the beep stops. With one probe on bare metal "
        "of the box it should be silent on each contact of the power socket. If it beeps, keep "
        "the socket off the box and do not connect the box to the star point.",
    )
    d.text(24, 62, "Only for a low-voltage box with a separate adapter.", size=15, bold=True)
    d.text(24, 83, "Never remove the earth wire of a mains device.", size=15, bold=True)
    d.text(24, 108, "Power off, every cable unplugged.", size=15, color=SOFT)
    d.text(500, 122, "should", size=14, color=SOFT, anchor="middle")
    d.text(590, 122, "if not", size=14, color=SOFT)
    d.box(90, 245, 120, 60, "Star point", "first probe")
    d.box(90, 445, 120, 60, "Metal box", "first probe")
    rows = (
        (165, "Output jack", "sleeve", "beep", "a ground wire is missing"),
        (245, "Volume knob", "ground contact", "beep", "a ground wire is missing"),
        (340, "Metal box", "bare metal, not paint", "stay silent", "something joins ground to the box:\ntake off jacks, knobs and screws\none at a time until the beep stops"),
        (445, "Power socket", "each contact in turn", "stay silent", "keep the socket off the box, and\ndon't connect the box to the star point"),
    )
    for y, name, note, wanted, otherwise in rows:
        start = {165: 229, 245: 245, 340: 261, 445: 445}[y]
        d.wire((150, start), (190, start), (190, y), (228, y), kind="plain" if wanted == "beep" else "power", arrow=True)
        d.box(320, y, 180, 58, name, note)
        fill, ink = (INK, PAPER) if wanted == "beep" else (PAPER, INK)
        d.parts.append(
            f'<rect x="445" y="{y - 17}" width="110" height="34" rx="17" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
        )
        d.text(500, y + 5, wanted, size=15, anchor="middle", bold=True, color=ink)
        lines = otherwise.count("\n")
        d.text(590, y + 5 - lines * 9, otherwise, size=14)
    return d

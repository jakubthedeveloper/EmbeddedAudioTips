"""Register 0x02 of the ES8388 with the value 0xAA, bit by bit. ES8388 datasheet revision 5.0, section 6.1.3."""

from sketch import INK, SOFT, Drawing

PAIRS = (
    ("logic", "reset"),
    ("state machine", "reset"),
    ("clock", "stopped"),
    ("reference", "off"),
)
LEFT, STEP = 150, 88


def draw():
    d = Drawing(
        900, 330,
        "One number, eight switches",
        "The value 0xAA in register 0x02 of the ES8388, written as eight bits: 1 0 1 0 1 0 1 0. From left to right they "
        "are the logic, the state machine, the clock and the reference voltage, each one first for recording and then "
        "for playing. All four recording bits are 1, which means reset, reset, stopped and off. All four playing bits "
        "are 0, which means working. In this register nothing on the playing side is switched off, but on my board "
        "this value added noise.",
    )
    d.text(24, 66, "Register 0x02 = 0xAA. A 1 switches a part off.", color=SOFT)
    for number, (name, state) in enumerate(PAIRS):
        middle = LEFT + (2 * number + 0.5) * STEP
        d.text(middle, 104, name, size=15, anchor="middle", bold=True)
        d.wire((middle - STEP / 2 - 30, 114), (middle + STEP / 2 + 30, 114))
        for side in range(2):
            x = LEFT + (2 * number + side) * STEP
            d.box(x, 148, 66, 50, "0" if side else "1", kind="plain" if side else "analog")
            d.text(x, 196, "playing" if side else "recording", anchor="middle", color=INK)
            d.text(x, 216, "works" if side else state, anchor="middle", color=SOFT)
    d.text(24, 264, "In this register nothing on the playing side is switched off. On my board this value still added noise.")
    d.text(24, 292, "ES8388, datasheet revision 5.0. In another chip the same number means something else.", color=SOFT)
    return d

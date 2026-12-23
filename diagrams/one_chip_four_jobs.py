"""The four jobs of the TL074 on the DubVoxBox analog board, from its docs/analog/README.md."""

from sketch import KINDS, PANEL, SOFT, Drawing


def draw():
    d = Drawing(
        940, 440,
        "One chip with four amplifiers, one job for each",
        "A TL074 holds four amplifiers. Amplifier 1, REFERENCE, makes a steady 4.9 V for the other three. The signal "
        "path: microphone and DI box, amplifier 2 GAIN, then a split. One way goes through the DRY switch to "
        "amplifier 3, SUM. The other way goes to the codec and the ESP32, which make echo and reverb, and comes back "
        "to SUM. After SUM comes the VOLUME knob, then amplifier 4, OUTPUT, and the mixer.",
    )
    row = 235
    d.box(480, 105, 420, 56, "1  REFERENCE", "a steady 4.9 V that the other three stand on", kind="power")
    for x in (290, 500, 670):
        d.wire((x, 133), (x, row - 32), kind="power", arrow=True)
    d.box(82, row, 116, 60, "Microphone", "and DI box")
    d.wire((140, row), (195, row), kind="analog", arrow=True)
    d.box(255, row, 120, 60, "2  GAIN", "makes it bigger", kind="analog")
    d.wire((315, row), (440, row), kind="analog", arrow=True)
    d.dot(345, row, kind="analog")
    d.text(388, row - 12, "DRY switch", anchor="middle")
    d.box(500, row, 120, 60, "3  SUM", "adds the two", kind="analog")
    d.wire((560, row), (640, row), kind="analog", arrow=True)
    d.parts.append(
        f'<circle cx="598" cy="{row}" r="13" fill="{PANEL}" stroke="{KINDS["analog"][0]}" stroke-width="2"/>'
        f'<path d="M598,{row}L606,{row - 9}" stroke="{KINDS["analog"][0]}" stroke-width="2"/>'
    )
    d.text(598, row + 34, "VOLUME", anchor="middle")
    d.box(705, row, 130, 60, "4  OUTPUT", "drives the cable", kind="analog")
    d.wire((770, row), (824, row), kind="analog", arrow=True)
    d.box(872, row, 96, 60, "Mixer", "via DI box")
    d.wire((345, row), (345, 336), kind="analog", arrow=True)
    d.box(388, 366, 190, 60, "Codec and ESP32", "echo and reverb", kind="digital")
    d.wire((483, 366), (520, 366), (520, row + 31), kind="analog", arrow=True)
    d.wire((24, 420), (58, 420), kind="analog")
    d.text(66, 424, "sound", color=SOFT)
    d.wire((149, 420), (183, 420), kind="power")
    d.text(191, 424, "steady voltage", color=SOFT)
    return d

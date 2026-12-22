"""Where each test of the DubVoxBox hum hunt acted, from docs/analog/README.md."""

from sketch import INK, PAPER, SOFT, Drawing


def draw():
    d = Drawing(
        900, 470,
        "Eight tests, and where each one acted",
        "The box as a chain. Input jack, gain stage, sum, volume and mixer lie in the top row. "
        "Below them the Audio Kit board holds the codec input, the ESP32 and the codec output, "
        "which feeds the sum. The hum stopped in two tests only: with the ESP32 held in reset, "
        "and with the wire from the codec output to the sum removed. In the last test the codec "
        "output went straight to the mixer, with its wire to the sum and the box output unplugged, "
        "and the hum was there.",
    )
    top, bottom = 130, 285
    _board(d, 172, 76, 622, 108, "analog board")
    _board(d, 262, 232, 430, 108, "Audio Kit board")

    d.box(75, top, 90, 54, "Input", "jack", kind="analog")
    d.box(245, top, 100, 54, "GAIN", "op-amp", kind="analog")
    d.box(610, top, 100, 54, "SUM", "op-amp", kind="analog")
    d.box(732, top, 96, 54, "VOLUME", "knob", kind="analog")
    d.box(846, top, 76, 54, "Mixer")
    d.wire((120, top), (195, top), kind="analog", arrow=True)
    d.wire((295, top), (560, top), kind="analog", arrow=True)
    d.text(430, top - 10, "direct voice", size=14, anchor="middle", color=SOFT)
    d.wire((660, top), (684, top), kind="analog", arrow=True)
    d.wire((780, top), (808, top), kind="analog", arrow=True)

    d.box(320, bottom, 90, 54, "Codec", "input", kind="digital")
    d.box(445, bottom, 104, 54, "ESP32", "makes echo", kind="digital")
    d.box(610, bottom, 110, 54, "Codec", "output, jack J2", kind="digital")
    d.dot(320, top, kind="analog")
    d.wire((320, top), (320, bottom - 27), kind="analog", arrow=True)
    d.wire((365, bottom), (393, bottom), kind="digital", arrow=True)
    d.wire((497, bottom), (555, bottom), kind="digital", arrow=True)
    d.wire((610, bottom - 27), (610, top + 27), kind="analog", arrow=True)
    d.wire((665, bottom), (846, bottom), (846, top + 27), arrow=True)
    d.text(708, bottom + 22, "test 8: only this cable,\nwith the wire of test 6\nand the box output\nunplugged", size=14)

    d.box(90, bottom, 120, 54, "Power", "mains adapter", kind="power")
    d.wire((150, bottom), (262, bottom), kind="power", arrow=True)
    d.wire((90, bottom - 27), (90, 210), (220, 210), (220, 184), kind="power", arrow=True)
    d.box(445, 390, 130, 50, "ADS7830", "reads the knobs", kind="digital")
    d.wire((445, 365), (445, bottom + 27), kind="digital", arrow=True)

    _test(d, 150, bottom - 27, 1)
    _test(d, 146, top, 2)
    _test(d, 367, 390, 3)
    _test(d, 393, bottom - 27, 4, silent=True)
    _test(d, 160, 210, 5)
    _test(d, 610, 208, 6, silent=True)
    _test(d, 519, bottom, 7)
    _test(d, 846, 225, 8)

    d.legend(30, 445, "analog", "digital", "power")
    _test(d, 455, 441, "", silent=False)
    d.text(474, 446, "the hum stayed", size=14)
    _test(d, 625, 441, "", silent=True)
    d.text(644, 446, "the hum stopped", size=14)
    return d


def _board(d, x, y, width, height, label):
    d.parts.append(
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="10" fill="none" '
        f'stroke="{SOFT}" stroke-width="1"/>'
    )
    d.text(x + width - 10, y + height - 8, label, size=14, anchor="end", color=SOFT)


def _test(d, x, y, number, silent=False):
    fill, ink = (INK, PAPER) if silent else (PAPER, INK)
    d.parts.append(
        f'<circle cx="{x}" cy="{y}" r="13" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
    )
    d.text(x, y + 5, str(number), size=15, anchor="middle", bold=True, color=ink)

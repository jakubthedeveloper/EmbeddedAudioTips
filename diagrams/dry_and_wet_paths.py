"""The two paths of DubVoxBox, from section 4 of its SPEC.md."""

from sketch import Drawing


def draw():
    d = Drawing(
        900, 330,
        "The voice stays analog, only the echo is digital",
        "A microphone feeds a gain stage. One path goes straight through the dry switch to the "
        "sum. The other goes through the codec and the ESP32, which returns only the effects "
        "to the same sum. The volume knob follows the sum and leads to the output.",
    )
    top, bottom = 105, 235
    d.box(80, top, 100, 54, "Mic")
    d.box(220, top, 100, 54, "GAIN", "op-amp", kind="analog")
    d.box(445, top, 130, 54, "DRY switch", kind="analog")
    d.box(660, top, 90, 54, "SUM", "op-amp", kind="analog")
    d.box(780, top, 100, 54, "VOLUME", "knob", kind="analog")
    d.wire((130, top), (170, top), kind="analog", arrow=True)
    d.wire((270, top), (380, top), kind="analog", arrow=True)
    d.wire((510, top), (615, top), kind="analog", arrow=True)
    d.wire((705, top), (730, top), kind="analog", arrow=True)

    d.wire((830, top), (862, top), kind="analog", arrow=True)
    d.text(868, top + 5, "out", size=14)

    d.box(295, bottom, 90, 54, "ADC", "codec", kind="digital")
    d.box(450, bottom, 130, 54, "ESP32", "delay and reverb", kind="digital")
    d.box(605, bottom, 90, 54, "DAC", "codec", kind="digital")
    d.dot(295, top, kind="analog")
    d.wire((295, top), (295, bottom - 27), kind="analog", arrow=True)
    d.wire((340, bottom), (385, bottom), kind="digital", arrow=True)
    d.wire((515, bottom), (560, bottom), kind="digital", arrow=True)
    d.wire((650, bottom), (675, bottom), (675, top + 27), kind="analog", arrow=True)
    d.text(687, 185, "echo and reverb only", size=14)
    d.legend(30, 300, "analog", "digital")
    return d

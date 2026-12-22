"""The two paths of DubVoxBox, from section 4 of its SPEC.md."""

from sketch import Drawing


def draw():
    d = Drawing(
        900, 330,
        "The voice stays analog, only the echo is digital",
        "A microphone feeds a gain stage. One path goes straight through the dry switch to the "
        "sum. The other goes through the codec and the ESP32, which returns only the effects "
        "to the same sum. The volume knob follows the sum.",
    )
    top, bottom = 105, 235
    d.box(80, top, 100, 54, "Mic", "through a DI")
    d.box(220, top, 100, 54, "GAIN", "op-amp", kind="analog")
    d.box(460, top, 130, 54, "DRY switch", kind="analog")
    d.box(690, top, 90, 54, "SUM", "op-amp", kind="analog")
    d.box(820, top, 100, 54, "VOLUME", "knob", kind="analog")
    d.wire((130, top), (170, top), kind="analog", arrow=True)
    d.wire((270, top), (395, top), kind="analog", arrow=True)
    d.wire((525, top), (645, top), kind="analog", arrow=True)
    d.wire((735, top), (770, top), kind="analog", arrow=True)

    d.box(325, bottom, 90, 54, "ADC", "codec", kind="digital")
    d.box(480, bottom, 130, 54, "ESP32", "delay and reverb", kind="digital")
    d.box(635, bottom, 90, 54, "DAC", "codec", kind="digital")
    d.dot(325, top, kind="analog")
    d.wire((325, top), (325, bottom - 27), kind="analog", arrow=True)
    d.wire((370, bottom), (415, bottom), kind="digital", arrow=True)
    d.wire((545, bottom), (590, bottom), kind="digital", arrow=True)
    d.wire((680, bottom), (705, bottom), (705, top + 27), kind="analog", arrow=True)
    d.text(717, 185, "echo and reverb only", size=12)
    d.legend(30, 300, "analog", "digital")
    return d

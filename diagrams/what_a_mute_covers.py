"""Which parts the codec's mute can silence. The chain is DubVoxBox's: ESP32, codec, analog board."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 260,
        "A mute covers only what comes before it",
        "A chain from the ESP32 to the codec with its mute, then an analog board, then the mixer. The "
        "mute stops what comes from the ESP32. Only the mixer can keep out a noise made by the output of "
        "the codec or by the analog board.",
    )
    y = 110
    d.box(110, y, 130, 56, "ESP32", "the numbers", kind="digital")
    d.box(330, y, 130, 56, "Codec", "MUTE is here", kind="digital")
    d.box(560, y, 150, 56, "Analog board", "after the mute", kind="analog")
    d.box(790, y, 130, 56, "Mixer", "keep it down")
    d.wire((175, y), (265, y), kind="digital", arrow=True)
    d.wire((395, y), (485, y), kind="analog", arrow=True)
    d.wire((635, y), (725, y), kind="analog", arrow=True)
    for left, right, label in ((45, 325, "the mute stops this"), (335, 635, "only the mixer keeps this out")):
        d.wire((left, 160), (left, 172), (right, 172), (right, 160))
        d.text((left + right) / 2, 194, label, size=14, anchor="middle", bold=True)
    d.text(24, 240, "So the mixer goes up last, after the device is on.", size=14, color=SOFT)
    return d

"""The two ways out of the codec on the Audio Kit V2.2, from its schematic (sheet 3) and Samplotron's include/pins.h."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 370,
        "Two ways out of the same board",
        "The codec feeds two outputs. The headphone socket gets the signal before the amplifiers: tip is left, "
        "ring is right and sleeve is ground. It goes through a volume potentiometer to the mixer. The speaker "
        "terminals come after two Class-D amplifiers that run from 5 volts, and they are for a speaker only. "
        "Pin GPIO21 held low keeps these amplifiers off.",
    )
    top, bottom = 110, 235
    d.box(90, (top + bottom) / 2, 120, 70, "Codec", "makes the\nsound signal")
    middle = (top + bottom) / 2
    d.wire((150, middle - 12), (190, middle - 12), (190, top), (395, top), kind="analog", arrow=True)
    d.wire((150, middle + 12), (190, middle + 12), (190, bottom), (225, bottom), kind="analog", arrow=True)

    d.box(480, top, 170, 66, "Headphone socket", "left, right, ground", kind="analog")
    d.wire((565, top), (605, top), kind="analog", arrow=True)
    d.box(665, top, 120, 66, "VOLUME", "potentiometer", kind="analog")
    d.wire((725, top), (765, top), kind="analog", arrow=True)
    d.box(820, top, 110, 66, "Mixer", "line input")

    d.box(300, bottom, 150, 66, "Two amplifiers", "Class-D, 5 V", kind="power")
    d.wire((375, bottom), (395, bottom), kind="power", arrow=True)
    d.box(480, bottom, 170, 66, "Speaker terminals", "no ground here", kind="power")
    d.wire((565, bottom), (765, bottom), kind="power", arrow=True)
    d.box(820, bottom, 110, 66, "Speaker", "only this")

    d.wire((300, 312), (300, bottom + 33), kind="digital", arrow=True)
    d.text(300, 332, "GPIO21 low = amplifiers off", size=14, anchor="middle")
    d.text(480, 332, "The headphone socket still works with them off.", size=14, color=SOFT)
    return d

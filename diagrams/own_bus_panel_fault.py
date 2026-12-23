"""The same fault in the panel, with one pair of wires and with two. Follows from the design, not a test."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 420,
        "A panel wire touches ground, and you switch the box on",
        "What follows from the design, not a test. Left, one pair of I2C wires for the panel and the "
        "codec: the panel blocks the wires, the codec gets no settings, and there is no sound. Right, two pairs: the "
        "panel blocks only its own wires, so the knobs don't work, but the codec gets its settings and the box can "
        "play, if the program does not wait for the panel.",
    )
    d.text(30, 74, "One pair for both", size=16, bold=True)
    d.box(90, 200, 110, 70, "ESP32")
    d.wire((145, 200), (215, 200), (215, 130), (270, 130), kind="plain")
    d.wire((215, 200), (215, 270), (270, 270), kind="plain")
    d.dot(215, 200)
    d.box(345, 130, 150, 70, "Panel", "holds a wire down", kind="power")
    d.box(345, 270, 150, 70, "Codec", "gets no settings", kind="plain")
    _cross(d, 180, 200)
    d.text(30, 344, "Knobs: don't work", size=15)
    d.text(30, 370, "Sound: none", size=15, bold=True)

    d.wire((450, 60), (450, 384), kind="digital")

    d.text(480, 74, "A pair for each", size=16, bold=True)
    d.box(540, 200, 110, 210, "ESP32")
    d.wire((595, 130), (720, 130), kind="plain")
    d.wire((595, 270), (720, 270), kind="analog", arrow=True)
    d.box(795, 130, 150, 70, "Panel", "holds a wire down", kind="power")
    d.box(795, 270, 150, 70, "Codec", "gets its settings", kind="analog")
    _cross(d, 658, 130)
    d.text(480, 344, "Knobs: don't work", size=15)
    d.text(480, 370, "Sound: plays, if the program doesn't wait for the panel", size=15, bold=True)

    d.text(30, 404, "Follows from the design, not a test.", size=14, color=SOFT)
    return d


def _cross(d, x, y):
    d.box(x, y, 28, 28, "", kind="plain")
    d.wire((x - 8, y - 8), (x + 8, y + 8))
    d.wire((x - 8, y + 8), (x + 8, y - 8))

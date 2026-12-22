"""Why ground wires meet in one point: a shared ground wire against a star. An illustration."""

from sketch import SOFT, Drawing

PARTS = ("Screen", "Volume", "Output")


def draw():
    d = Drawing(
        900, 400,
        "One shared ground wire, or one point",
        "Two ways to connect the ground of a screen, a volume knob and an output jack to the "
        "minus of the supply. With one shared wire the current of the screen flows past the "
        "ground of the knob and of the jack. With a star every part has its own wire to one "
        "point, so the current of the screen does not pass the others.",
    )
    _parts(d, 0)
    d.text(30, 74, "Shared wire", size=16, bold=True)
    for x in (90, 215, 340):
        d.wire((x, 152), (x, 240))
        d.dot(x, 240)
    d.wire((90, 240), (400, 240), (400, 290))
    d.wire((90, 164), (102, 164), (102, 228), (388, 228), (388, 288), kind="power", arrow=True)
    d.box(375, 316, 110, 48, "Supply", "minus")
    d.text(30, 290, "The screen's current passes\nthe ground of the output.", size=15)

    d.wire((450, 60), (450, 350), kind="plain")
    _parts(d, 450)
    d.text(480, 74, "Star", size=16, bold=True)
    for x in (540, 665, 790):
        d.wire((x, 152), (x, 180), (665, 250))
    d.dot(665, 250)
    d.wire((665, 250), (665, 292))
    d.wire((552, 156), (552, 172), (652, 228), kind="power")
    d.wire((652, 228), (652, 290), kind="power", arrow=True)
    d.box(665, 316, 110, 48, "Supply", "minus")
    d.text(684, 262, "star point", size=15, bold=True)
    d.text(480, 262, "The screen's\ncurrent has\nits own wire.", size=15)

    d.wire((30, 376), (64, 376))
    d.text(72, 381, "ground wire", size=14, color=SOFT)
    d.wire((190, 376), (224, 376), kind="power")
    d.text(232, 381, "current of the screen", size=14, color=SOFT)
    d.text(870, 381, "illustration", size=14, anchor="end", color=SOFT)
    return d


def _parts(d, shift):
    for x, name in zip((90, 215, 340), PARTS):
        note = {"Screen": "noisy", "Volume": "knob", "Output": "jack"}[name]
        d.box(x + shift, 125, 104, 54, name, note)

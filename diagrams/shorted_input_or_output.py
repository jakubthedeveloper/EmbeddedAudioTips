"""The shorting test on DubVoxBox: what it was meant to be and what it was. From docs/analog/README.md, Hum."""

from sketch import Drawing


def draw():
    d = Drawing(
        900, 370,
        "Two shorts, two very different answers",
        "The box with its IN and OUT jacks and the mixer, twice. With the IN jack joined to ground the "
        "box still hums, so the hum does not come from the input cable. With the OUT jack joined to "
        "ground there is silence, but that silences anything the box makes.",
    )
    for y, title, shorted, heard, meaning in (
        (120, "IN shorted, its source unplugged: the real test", 180, "hum", "so it is not the\ninput cable"),
        (280, "OUT shorted: my mistake", 460, "silence", "it silences anything\nthe box makes"),
    ):
        d.text(24, y - 44, title, size=15, bold=True)
        d.box(180, y, 60, 50, "IN", "jack")
        d.box(320, y, 180, 50, "the box", "makes the hum", kind="analog")
        d.box(460, y, 60, 50, "OUT", "jack")
        d.box(660, y, 100, 50, "Mixer")
        d.wire((210, y), (230, y))
        d.wire((410, y), (430, y), kind="analog")
        d.wire((490, y), (610, y), kind="analog", arrow=True)
        d.wire((shorted, y + 25), (shorted, y + 46))
        d.ground(shorted, y + 46)
        d.text(730, y - 6, heard, size=17, bold=True)
        d.text(730, y + 16, meaning, size=15)
    return d

"""How the input behind a reversed DI box looks to the microphone. From the loading notes in docs/analog of DubVoxBox."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 370,
        "Backwards, a DI box makes the input a hundred times heavier to drive",
        "A microphone feeds two different inputs through a reversed 1:10 DI box. The line input of my audio board has 20,000 ohms, and the "
        "microphone sees 200 ohms through the transformer, which is too heavy a load and makes it quieter. "
        "The GAIN stage of my box has 470,000 ohms and the microphone sees 4,700 ohms, which is an easy load. "
        "Calculated for a typical 1:10 box.",
    )
    _row(d, 125, "sees 200 Ω", "LINE IN", "of the ESP32 board\n20,000 Ω", "Heavy load:", "quieter, and the\ntone may change", "plain")
    _row(d, 245, "sees 4,700 Ω", "GAIN input", "of my analog board\n470,000 Ω", "Easy load:", "almost all of the\nvoltage stays", "analog")
    d.text(
        24, 334,
        "Ω (ohm) says how hard an input is to drive: the fewer ohms, the heavier the load.\n"
        "Calculated for a typical 1:10 box.",
        color=SOFT,
    )
    return d


def _row(d, y, sees, name, note, verdict, detail, kind):
    d.box(95, y, 130, 56, "Microphone")
    d.wire((160, y), (315, y), kind=kind, arrow=True)
    d.text(95, y + 50, sees, size=16, anchor="middle", bold=True)
    d.box(385, y, 140, 72, "DI box", "backwards\nohms ÷ 100")
    d.wire((455, y), (510, y), kind=kind, arrow=True)
    d.box(595, y, 170, 78, name, note, kind=kind)
    d.text(700, y - 12, verdict, size=16, bold=True)
    d.text(700, y + 10, detail)

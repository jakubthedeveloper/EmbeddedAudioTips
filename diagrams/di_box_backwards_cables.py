"""How to connect a microphone through a reversed passive DI box. Input impedance from docs/analog of DubVoxBox."""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 350,
        "From the microphone to the input, step by step",
        "A dynamic microphone without phantom power goes through a microphone cable to a female to female XLR adapter, "
        "with holes on both sides, because the cable and the XLR of the DI box both end with pins. The adapter goes to the XLR "
        "of a passive DI box with its PAD switch off and GROUND LIFT off at the start. A mono jack cable goes from the jack of the DI box to an "
        "input with a high impedance, 470,000 ohms in my box, with a GAIN knob turned down at the start. The mixer is turned down too.",
    )
    y = 135
    d.box(88, y, 128, 64, "Microphone", "dynamic")
    d.box(330, y, 128, 64, "XLR adapter", "female to female")
    d.box(548, y, 136, 64, "Passive DI box", "backwards")
    d.box(800, y, 152, 64, "Input", "with a GAIN knob", kind="analog")
    d.wire((152, y), (266, y), kind="analog", arrow=True)
    d.wire((394, y), (480, y), kind="analog", arrow=True)
    d.wire((616, y), (724, y), kind="analog", arrow=True)
    d.text(209, y - 44, "microphone\ncable", anchor="middle")
    d.text(437, y - 12, "plugs in", anchor="middle")
    d.text(670, y - 44, "mono\njack cable", anchor="middle")
    for x, title, note in (
        (24, "Not a microphone", "that needs phantom\npower: a DI box\ncan't pass it on."),
        (266, "Holes on both sides:", "the XLR of my DI box\nhas pins, and so has\nthe cable."),
        (480, "PAD off,", "or the signal gets\nsmaller again.\nGROUND LIFT off\nat the start."),
        (724, "High impedance:", "470,000 Ω in my box.\nStart with GAIN and\nthe mixer turned down."),
    ):
        d.text(x, 205, title, size=15, bold=True)
        d.text(x, 226, note)
    d.text(24, 318, "The advice about the switches is general: check the labels on your own DI box.", color=SOFT)
    return d

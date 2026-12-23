"""From the knob to the sound: the same parts in both boxes, then a filter and a dead zone in two orders.

RudeBox README.md ("Potentiometer wiring"), src/synth_control_input.cpp and include/app_config.h;
DubVoxBox docs/building.md, lib/fx_core/src/controls/knob_conditioner.cpp and fx_config.h.
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 456,
        "A filter and a dead zone, in a different order",
        "Signal path. In both boxes the knob's middle contact goes through 680 ohms in series to the "
        "ADS7830 converter, which gives a number from 0 to 255. A 100 nF capacitor goes from the converter's input to "
        "ground and stops fast noise. Then the "
        "program takes over. RudeBox, my drum: filter first, 12 percent of the way at each reading, "
        "then the dead zone, which waits until the change is 2 steps and jumps there, then the sound. "
        "DubVoxBox, my echo: the dead zone first, a value that follows one step behind the readings, then the "
        "filter, which gets there in 160 ms, then the sound.",
    )
    y = 118
    d.text(24, 66, "Parts, the same in both boxes", size=15, bold=True)
    d.box(100, y, 130, 58, "Knob", "gives a voltage", kind="plain")
    d.wire((165, y), (205, y), kind="plain", arrow=True)
    d.box(305, y, 200, 78, "680 ohm + 100 nF", "capacitor goes to ground,\nstops fast noise", kind="plain")
    d.wire((405, y), (445, y), kind="plain", arrow=True)
    d.box(550, y, 210, 58, "Converter, ADS7830", "gives a number, 0 to 255", kind="digital")
    d.wire((655, y), (860, y), (860, 186), (40, 186), kind="digital")
    d.text(675, y - 12, "the reading")

    rows = (
        (270, "RudeBox, my drum", ("Filter", "12 % of the way\nat each reading"),
         ("Dead zone", "waits for 2 steps,\nthen jumps there"), 210),
        (390, "DubVoxBox, my echo", ("Dead zone", "follows 1 step behind\nthe reading"),
         ("Filter", "glides there\nin 160 ms"), 210),
    )
    d.wire((40, 186), (40, 390), kind="digital")
    for y, name, first, second, width in rows:
        d.text(60, y - 46, name, size=15, bold=True)
        d.wire((40, y), (110, y), kind="digital", arrow=True)
        for x, (label, note) in ((215, first), (505, second)):
            d.box(x, y, width, 76, label, note, kind="analog" if label == "Dead zone" else "digital")
        d.wire((320, y), (400, y), kind="digital", arrow=True)
        d.wire((610, y), (690, y), kind="digital", arrow=True)
        d.text(702, y + 5, "the sound")
    return d

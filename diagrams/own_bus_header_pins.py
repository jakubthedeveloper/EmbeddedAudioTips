"""The six pins on header P2 of the ESP32 Audio Kit V2.2: what the board connects to them, and what my boxes use.

Audio Kit V2.2 schematic, sheets "Audio" and "Power" (P2, KEYS, LED4, LED5, AMP); RudeBox include/app_config.h;
DubVoxBox lib/fx_device/src/device_config.h; Samplotron include/pins.h.
"""

from sketch import SOFT, Drawing

ROWS = (
    ("GPIO21", "switch of the speaker amplifiers", "kept off (on in RudeBox)", "digital"),
    ("GPIO22", "a small LED", "panel light, or MIDI in", "digital"),
    ("GPIO19", "a small LED and KEY3", "not used", "digital"),
    ("GPIO23", "KEY4", "SDA of the panel", "analog"),
    ("GPIO18", "KEY5", "SCL of the panel", "analog"),
    ("GPIO5", "KEY6, and read by the ESP32 at start", "signal from the expander (sampler)", "digital"),
)


def draw():
    d = Drawing(
        900, 440,
        "Six pins on header P2, and none is quite empty",
        "The six pins of header P2 on the ESP32 Audio Kit V2.2, in the order of its schematic. Pin 1, GPIO21, switches the "
        "speaker amplifiers; my boxes keep them off, except RudeBox, which turns them on. Pin 2, GPIO22, has a small LED on the board; my "
        "boxes use it for the panel light or MIDI in. Pin 3, GPIO19, has a small LED and the button KEY3; not used. Pin 4, GPIO23, has "
        "the button KEY4 and is SDA of the panel. Pin 5, GPIO18, has the button KEY5 and is SCL of the panel. Pin 6, GPIO5, has the "
        "button KEY6 and is read by the ESP32 at start; in the sampler it takes a signal from the expander, the chip that reads the keys. "
        "Don't press KEY4 and KEY5 while the panel is in use, because they pull its wires toward ground.",
    )
    d.text(40, 74, "P2", size=15, anchor="middle", bold=True)
    d.text(122, 74, "Pin", size=15, anchor="middle", bold=True)
    d.text(200, 74, "On the board already", size=15, bold=True)
    d.text(560, 74, "In my boxes", size=15, bold=True)
    for number, (pin, board, use, kind) in enumerate(ROWS):
        y = 108 + number * 50
        d.text(40, y + 5, str(number + 1), size=15, anchor="middle", color=SOFT)
        d.box(122, y, 110, 36, pin, kind=kind)
        d.text(200, y + 5, board, size=15)
        d.text(560, y + 5, use, size=15, bold=kind == "analog")
    d.text(24, 404, "KEY4 and KEY5 pull the panel's wires toward ground. Don't press them while you play.", size=15)
    d.text(24, 426, "Pins and numbers from the schematic of the Audio Kit V2.2. Other boards can differ.", size=14, color=SOFT)
    return d

"""GPIO21 in an early Samplotron: the reset of the screen and the switch of the speaker amplifiers on one pin.

Samplotron cdfdfff: include/pins.h (PA_EN = 21, OLED_RES = 21), README.md (OLED wiring), src/display_ssd1309.cpp.
Audio Kit V2.2 schematic, sheet "Audio" (IO21, ShutDown). Later: PA_EN is held LOW, src/codec_es8388.cpp.
"""

from sketch import FILLS, GLOW, PANEL, RULE, SOFT, Drawing

ROWS = (
    (232, "HIGH", "works", "on", True, False),
    (288, "LOW", "held in reset", "off", False, True),
)


def draw():
    d = Drawing(
        900, 424,
        "Two jobs, one switch",
        "GPIO21 of the ESP32 goes to two parts at once: to the reset input of the screen, named OLED_RES in the program, and to the "
        "switch of the speaker amplifiers, named PA_EN. A table shows both levels. With the pin HIGH the screen works and the "
        "amplifiers are on. With the pin LOW the screen is held in reset and the amplifiers are off. What I need now is a screen that "
        "works and amplifiers that are off. No level of the pin gives both. From the wiring and the program of an early version of my "
        "sampler, on the ESP32 Audio Kit V2.2.",
    )
    d.box(118, 100, 160, 60, "ESP32", "GPIO21", kind="digital")
    d.wire((200, 100), (362, 100), kind="analog", arrow=True)
    d.wire((290, 100), (290, 154), (610, 154), (610, 100), (656, 100), kind="analog", arrow=True)
    d.dot(290, 100, kind="analog")
    d.box(470, 100, 210, 60, "Screen", "OLED_RES, reset")
    d.box(764, 100, 210, 60, "Speaker amplifiers", "PA_EN, on or off")

    d.text(118, 200, "The pin", size=15, anchor="middle", bold=True)
    d.text(470, 200, "Screen", size=15, anchor="middle", bold=True)
    d.text(764, 200, "Amplifiers", size=15, anchor="middle", bold=True)
    for y, level, screen, amps, good_screen, good_amps in ROWS:
        d.text(118, y + 6, level, size=16, anchor="middle")
        for x, text, good in ((470, screen, good_screen), (764, amps, good_amps)):
            d.parts.append(
                f'<rect x="{x - 105}" y="{y - 20}" width="210" height="40" rx="7" fill="{GLOW if good else PANEL}" '
                f'stroke="{FILLS["analog"] if good else RULE}" stroke-width="2"/>'
            )
            d.text(x, y + 6, text, size=16, anchor="middle", bold=good)
    d.text(24, 350, "Blue: what I need now, a screen that works and amplifiers that are off.", size=16)
    d.text(24, 374, "No level of the pin gives both.", size=16, bold=True)
    d.text(24, 406, "From the wiring and the program of an early version of my sampler, on the ESP32 Audio Kit V2.2.", color=SOFT)
    return d

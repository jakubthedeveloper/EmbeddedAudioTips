"""Where the clip light of DubVoxBox takes its reading, and which stages it does not see.

From docs/analog/README.md of DubVoxBox: "Circuit", "Levels" and "CLIP LED".
"""

from sketch import INK, LIT, SOFT, Drawing



def draw():
    d = Drawing(
        900, 470,
        "The light looks at the numbers from the codec",
        "Signal path of DubVoxBox. The voice goes through GAIN and splits. The upper path is "
        "analog: DRY switch, SUM, VOLUME, out. The lower path goes through two resistors that make "
        "it smaller, the codec input and the ESP32, which sends only echo and reverb through the "
        "codec output to SUM. The clip light is driven by the ESP32 and is set by the numbers that "
        "come from the codec input. It comes on at about 2.4 V peak after GAIN, and GAIN "
        "itself clips at about the same level (both calculated). SUM has its own ceiling and is not "
        "watched. The light is a red LED on GPIO22, through 680 ohms to ground.",
    )
    top, low = 120, 270
    d.text(24, top + 5, "voice", size=14)
    d.wire((62, top), (100, top), kind="analog", arrow=True)
    d.box(155, top, 110, 54, "GAIN", "op-amp", kind="analog")
    d.wire((210, top), (400, top), kind="analog", arrow=True)
    d.box(460, top, 120, 54, "DRY switch", kind="analog")
    d.wire((520, top), (645, top), kind="analog", arrow=True)
    d.box(695, top, 100, 54, "SUM", "op-amp", kind="analog")
    d.wire((745, top), (768, top), kind="analog", arrow=True)
    d.box(812, top, 88, 54, "VOLUME", "knob", kind="analog")
    d.wire((856, top), (880, top), kind="analog", arrow=True)
    d.text(866, top - 10, "out", size=14)
    d.text(155, top - 38, "own ceiling, at about the light's level", size=14, anchor="middle", color=SOFT)
    d.text(695, top - 38, "own ceiling, not watched", size=14, anchor="middle", color=SOFT)

    d.dot(250, top, kind="analog")
    d.text(264, top + 48, "the light comes on at about\n2.4 V peak here (calculated)", size=14)
    d.wire((250, top), (250, 212), kind="analog")
    d.wire((250, 212), (110, 212), (110, low - 27), kind="analog", arrow=True)
    d.box(110, low, 130, 54, "2 resistors", "make it smaller", kind="analog")
    d.wire((175, low), (215, low), kind="analog", arrow=True)
    d.box(265, low, 100, 54, "Codec", "input", kind="digital")
    d.wire((315, low), (425, low), kind="digital", arrow=True)
    d.box(490, low, 130, 54, "ESP32", "echo, reverb", kind="digital")
    d.wire((555, low), (597, low), kind="digital", arrow=True)
    d.box(645, low, 96, 54, "Codec", "output", kind="digital")
    d.wire((693, low), (720, low), (720, top + 27), kind="analog", arrow=True)
    d.text(730, 212, "echo and\nreverb only", size=14)

    d.wire((370, 350), (370, low + 8), arrow=True)
    d.text(370, 370, "the light looks here,", size=15, anchor="middle", bold=True)
    d.text(370, 390, "at every number", size=15, anchor="middle", bold=True)
    d.wire((490, low + 27), (490, 336))
    d.resistor((490, 336), (490, 392))
    d.text(512, 369, "680 ohm", size=14)
    d.text(502, 322, "GPIO22", size=14)
    d.wire((490, 392), (490, 412), (560, 412))
    d.parts.append(f'<circle cx="573" cy="412" r="12" fill="{LIT}" stroke="{INK}" stroke-width="2"/>')
    d.text(596, 417, "CLIP light, a red LED to ground", size=14)
    d.legend(30, 446, "analog", "digital")
    d.text(310, 450, "Both levels are calculated.", size=14, color=SOFT)
    return d

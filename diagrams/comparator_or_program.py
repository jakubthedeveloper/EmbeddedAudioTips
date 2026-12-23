"""Two ways to drive the clip light of DubVoxBox. Only the lower one was built.

From docs/analog/README.md of DubVoxBox, "CLIP LED", with its reasons against
an analog threshold.
"""

from sketch import INK, LIT, SOFT, Drawing

NEW, THERE = "analog", "plain"


def light(d, x, y):
    d.parts.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{LIT}" stroke="{INK}" stroke-width="2"/>')


def facts(d, y, rows):
    for number, (question, answer) in enumerate(rows):
        d.text(600, y + number * 46, question, size=14, color=SOFT)
        d.text(600, y + 19 + number * 46, answer, size=15, bold=True)


def draw():
    d = Drawing(
        900, 498,
        "Two ways to drive the same light",
        "Comparator, an idea that was not built: the voice after GAIN goes to a comparator, a trimmer "
        "sets its threshold, a resistor and a capacitor hold the light, and at least these are new "
        "parts. The threshold is set with a screwdriver and a meter, and the light works even when "
        "the program stops. Program, as in my box: the voice after GAIN goes through two resistors, the "
        "codec and the ESP32, which are already there, to the light. The threshold is one number in the code, "
        "but when the program stops, the light can't be trusted. A block diagram, not a schematic.",
    )
    y = 118
    d.text(24, 74, "Comparator (not built)", size=15, bold=True)
    d.text(24, y + 5, "after GAIN", size=14)
    d.wire((100, y), (140, y), arrow=True)
    d.box(200, y, 120, 54, "Comparator", "too loud?", kind=NEW)
    d.box(200, y + 98, 120, 54, "Trimmer", "threshold", kind=NEW)
    d.wire((200, y + 71), (200, y + 27), arrow=True)
    d.wire((260, y), (325, y), arrow=True)
    d.box(400, y, 150, 54, "R and C", "keep the light on", kind=NEW)
    d.wire((475, y), (535, y), arrow=True)
    light(d, 548, y)
    facts(d, 98, (
        ("To set the threshold", "turn the trimmer and measure"),
        ("New parts besides the LED", "at least a chip, a trimmer, R and C"),
        ("If the program stops, the light", "still works"),
    ))
    d.wire((24, 258), (876, 258))

    y = 338
    d.text(24, 290, "Program (my box)", size=15, bold=True)
    d.text(24, y + 5, "after GAIN", size=14)
    d.wire((98, y), (118, y), arrow=True)
    d.box(166, y, 96, 54, "2 resistors", "less level", kind=THERE)
    d.wire((214, y), (234, y), arrow=True)
    d.box(298, y, 128, 54, "Codec", "sound to numbers", kind=THERE)
    d.wire((362, y), (382, y), arrow=True)
    d.box(449, y, 134, 54, "ESP32", "too loud? and hold", kind=THERE)
    d.wire((516, y), (536, y), arrow=True)
    light(d, 548, y)
    facts(d, 302, (
        ("To set the threshold", "change one number"),
        ("New parts besides the LED", "none"),
        ("If the program stops, the light", "can't be trusted"),
    ))
    for x, kind, label in ((24, NEW, "a new part"), (150, THERE, "already in the box for the echo")):
        d.box(x + 14, 446, 28, 18, "", kind=kind)
        d.text(x + 38, 451, label, size=14, color=SOFT)
    d.text(24, 480, "Block diagram, not a schematic. The LED's own resistor is needed both ways and not drawn.", size=14, color=SOFT)
    return d

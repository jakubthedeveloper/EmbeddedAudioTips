"""Three turns between a soldering iron and a measurement.

DubVoxBox docs/analog/README.md, section Codec path check: the entries of 2026-12-21.
"""

from sketch import SOFT, Drawing

TURNS = (
    ("", "By ear: little noise,\nbut still a bit too quiet", "16 to 17.5 dB louder",
     "than at the start, but high tones\n12 dB weaker than low ones"),
    ("2nd capacitor out", "", "No change", "Single tones show the same\nloss at the codec's input"),
    ("3rd capacitor out", "", "High tones are back", "Even within 0.5 dB,\nfrom 63 Hz to 16 kHz"),
)


def draw():
    d = Drawing(
        900, 420,
        "One echo, three turns",
        "Three turns on the way to an echo with all its high tones. Turn 1: I put in a 20k resistor instead of 3.6k and took the first capacitor "
        "out. By ear there was little noise, but the echo was still a bit too quiet. AI measured 16 to 17.5 dB more than at the "
        "start, and high tones still about 12 dB weaker than low ones. Turn 2: I took the second capacitor out. AI measured no change, and single "
        "tones showed the same loss at the codec's input. Turn 3: I took the third capacitor out. AI measured that the high tones "
        "were back, even within 0.5 dB from 63 Hz to 16 kHz. Turn 1 changed two things at once. The louder echo "
        "probably came from the resistor work, but that isn't proven.",
    )
    d.text(24, 118, "Me", size=15, bold=True)
    d.text(24, 138, "solder", color=SOFT)
    d.text(24, 288, "AI", size=15, bold=True)
    d.text(24, 308, "measures", color=SOFT)
    for i, (change, heard, result, detail) in enumerate(TURNS):
        x = 233 + i * 268
        d.text(x, 72, f"Turn {i + 1}", size=15, bold=True, anchor="middle")
        _first(d, x, heard) if i == 0 else d.box(x, 130, 236, 90, change, kind="analog")
        d.box(x, 300, 236, 90, result, detail, kind="digital")
        d.wire((x, 175), (x, 255), arrow=True)
        if i < 2:
            d.wire((x + 118, 300), (x + 134, 300), (x + 134, 216), (x + 238, 216), (x + 238, 175), arrow=True)
    d.text(24, 384, "Turn 1 changed two things at once. The louder echo probably came from the resistor work, but that isn't proven.", color=SOFT)
    return d


def _first(d, x, heard):
    """The first turn has two changes, on two lines."""
    d.box(x, 130, 236, 90, "", kind="analog")
    d.text(x, 107, "20k instead of 3.6k,\n1st capacitor out", size=15, bold=True, anchor="middle")
    d.text(x, 147, heard, anchor="middle", color=SOFT)

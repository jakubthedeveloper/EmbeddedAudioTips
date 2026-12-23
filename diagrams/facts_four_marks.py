"""Four marks for a number in the notes, each with a real line from DubVoxBox.

docs/analog/README.md: the empty pedal jack (measured 255), the heel (calculated 52), the DI box ("model and turns ratio
not recorded yet", a typical one gives about +20 dB). docs/platform/FACTS.md: GPIO34 to 39 are input-only, ESP32 datasheet p61.
"""

from sketch import SOFT, Drawing

ROWS = (
    ("measured", "a meter, a recording, a test", "An empty pedal jack reads 255.", "The setup was different,\nor the test was wrong.", "analog"),
    ("calculated", "a formula and its inputs", "The pedal reads about 52\nwith the heel down.\nMeasured later: 75.", "One of the inputs is not\nwhat you think.", "digital"),
    ("datasheet", "a document and its page", "GPIO34 to 39 can only listen.\nESP32 datasheet, page 61.", "It describes another version\nof the part or the board.", "digital"),
    ("assumed", "nobody has checked it", "My DI box, used in reverse, adds\nabout 20 dB without load,\nlike a typical one.", "Anything. Check it before\nyou build on it.", "power"),
)


def draw():
    d = Drawing(
        900, 448,
        "Four marks for a number",
        "A table with four rows: the mark and what stands behind it, a line from my notes, and how it can still be wrong. "
        "Measured, a meter, a recording or a test: an empty pedal jack reads 255. It can be wrong if the setup was different or "
        "the test was wrong. Calculated, a formula and its inputs: the pedal reads about 52 with the heel down, and measured later it was 75. It can be wrong "
        "if one of the inputs is not what you think. Datasheet, a document and its page: GPIO34 to 39 can only listen, ESP32 "
        "datasheet, page 61. It can be wrong if it describes another version of the part or the board. Assumed, nobody has "
        "checked it: my DI box, used in reverse, adds about 20 dB without load, like a typical one. Anything can be wrong, so "
        "check it before you build on it.",
    )
    d.text(36, 76, "The mark", size=15, bold=True)
    d.text(320, 76, "A line from my notes", size=15, bold=True)
    d.text(634, 76, "How it can still be wrong", size=15, bold=True)
    for number, (mark, behind, line, wrong, kind) in enumerate(ROWS):
        y = 126 + number * 80
        d.box(158, y, 256, 60, mark, behind, kind=kind)
        d.text(320, y + 7 - 10 * line.count("\n"), line, size=15)
        d.text(634, y - 3, wrong, size=15)
    d.text(24, 430, "Lines from the notes of DubVoxBox, my echo box, in simpler words.", color=SOFT)
    return d

"""Where to look before a pin gets a wire, with one find from each place.

Audio Kit V2.2 schematic (LED4 on IO22, K1 and Q5 on IO0); ESP32 datasheet v5.3, sections 2 and 3 (strapping pins,
input-only pins, table 2-6 for the PSRAM); ESP32-A1S specification V2.3, figure 7
(PSRAM_CS on GPIO16, PSRAM_CLK on GPIO17); DubVoxBox docs/platform/FACTS.md; Samplotron cdfdfff include/pins.h.
"""

from sketch import SOFT, Drawing

ROWS = (
    ("The board", "its schematic, every sheet", "GPIO22: a small light", "It can light up your part\nbefore the program runs."),
    ("The processor", "its datasheet", "GPIO0, 2, 5, 12, 15:\nread at start", "Held the wrong way, some of them\nstop the box from starting."),
    ("The module", "the drawing in its datasheet", "GPIO16, 17:\nextra memory", "The program can crash. The drawing\nof my board doesn't mention it."),
    ("The program", "your list of pins, the libraries", "GPIO21: two names,\none number", "Two parts hang on one switch\nand nothing warns you."),
)


def draw():
    d = Drawing(
        900, 446,
        "Four places where a pin can be taken",
        "A table with four rows: where to look, what I found there, and why it matters. 1, the board: search its schematic, every "
        "sheet. GPIO22 has a small light, which can light up your part before the program runs. 2, the processor: its datasheet. "
        "GPIO0, 2, 5, 12 and 15 are read at start, and some of them, held the wrong way, stop the box from starting. 3, the "
        "module: the drawing in its datasheet. It shows extra memory on GPIO16 and 17. If you use these pins, the program can "
        "crash, and the drawing of my board doesn't mention it. 4, the program: your list of pins and the libraries. GPIO21 had two names and one number, so two "
        "parts hang on one switch and nothing warns you. The numbers are for the classic ESP32 and the ESP32 Audio Kit V2.2.",
    )
    d.text(36, 76, "Where to look", size=15, bold=True)
    d.text(320, 76, "What I found", size=15, bold=True)
    d.text(600, 76, "Why it matters", size=15, bold=True)
    for number, (place, what, found, why) in enumerate(ROWS):
        y = 130 + number * 80
        d.box(158, y, 256, 60, f"{number + 1}. {place}", what)
        d.wire((288, y), (314, y), arrow=True)
        label, _, note = found.partition(": " if ": " in found else ":\n")
        d.box(446, y, 256, 60, label, note.replace("\n", " "), kind="analog")
        d.text(600, y - 4, why, size=15)
    d.text(24, 430, "Classic ESP32 on the ESP32 Audio Kit V2.2. Other chips and boards have other numbers.", color=SOFT)
    return d

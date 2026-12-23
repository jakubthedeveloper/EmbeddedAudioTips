"""How to read the result of the bench program on the page: two rounds at each speed, and the file on the computer.

Follows from how the program works, not measured. A and B stand for checksums.
"""

from sketch import FILLS, INK, KINDS, ON_FILL, SOFT, Drawing

ROWS = (
    ("AA", "AA", "AA", "A", "20 MHz is fine for these files."),
    ("AA", "AA", "AB", "A", "20 MHz is too fast here. Use 10."),
    ("AB", "AB", "BC", "A", "Slower is not enough. Check the\nwires, the slot and the card."),
    ("AA", "AA", "AA", "B", "The file on the card is different.\nCopy it again."),
)
XS = (90, 220, 350, 480)


def draw():
    d = Drawing(
        900, 482,
        "Same letter, same checksum",
        "A table with four results of the test. The program reads the files twice at 4, 10 and 20 megahertz, and the last column is the "
        "original on the computer. The same letter means the same checksum. 1, all the same: 20 megahertz is fine for these files. 2, only 20 "
        "megahertz differs: it is too fast here, use 10. 3, the two rounds differ also at 4 megahertz: slower is not enough, check the "
        "wires, the slot and the card. 4, all the same on the card, but different on the computer: the file on the card is different, copy it again. A read error or a missing "
        "file counts as a different letter. On the computer, compare file by file with the list from the first round. Follows from how the program works, not measured.",
    )
    for x, name in zip(XS, ("4 MHz", "10 MHz", "20 MHz", "computer")):
        d.text(x, 74, name, size=15, anchor="middle", bold=True)
    d.text(570, 74, "What it means", size=15, bold=True)
    for number, (*cells, meaning) in enumerate(ROWS):
        y = 122 + number * 72
        for x, letters in zip(XS, cells):
            left = x - 23 * len(letters)
            for place, letter in enumerate(letters):
                kind = "analog" if letter == "A" else "power"
                d.parts.append(
                    f'<rect x="{left + place * 46 + 2:g}" y="{y - 21}" width="42" height="42" rx="6" fill="{FILLS[kind]}" '
                    f'stroke="{KINDS[kind][0]}" stroke-width="1.5"/>'
                )
                d.text(left + place * 46 + 23, y + 6, letter, size=17, anchor="middle", bold=True, color=ON_FILL[kind])
        d.text(570, y + (5 if "\n" not in meaning else -4), meaning, size=15, bold=number == 0)
    d.text(24, 414, "Two letters are two rounds at one speed. A read error or a missing file counts as a different letter.", color=INK)
    d.text(24, 436, "Computer: compare file by file with the list from the first round.", color=INK)
    d.text(24, 460, "Follows from how the program works, not measured.", color=SOFT)
    return d

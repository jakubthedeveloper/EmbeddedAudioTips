"""The order of the keys in Samplotron: the numbers that the program printed, and the notes from its table.

The measured order is in docs/documentation.md ("Matrix keypad"), the table in include/keypad_mapping.h.
"""

from sketch import FILLS, KINDS, PANEL, SOFT, Drawing

MEASURED = (1, 5, 9, 13, 2, 6, 10, 14, 3, 7, 11, 15, 4, 8, 12, 16)
NOTES = (36, 40, 44, 48, 37, 41, 45, 49, 38, 42, 46, 50, 39, 43, 47, 51)  # indexed by number - 1
SIZE, STEP = 58, 68


def grid(d, left, top, labels, order):
    """Sixteen keys. order lists the places of the first four labels in a row,."""
    def middle(place):
        return left + place % 4 * STEP + SIZE / 2, top + place // 4 * STEP + SIZE / 2

    for place, label in enumerate(labels):
        x, y = middle(place)
        first = place in order
        d.parts.append(
            f'<rect x="{x - SIZE / 2:g}" y="{y - SIZE / 2:g}" width="{SIZE}" height="{SIZE}" rx="7" '
            f'fill="{FILLS["analog"] if first else PANEL}" stroke="{KINDS["analog" if first else "digital"][0]}" stroke-width="2"/>'
        )
        d.text(x, y + 6, str(label), size=18, anchor="middle", bold=first)


def draw():
    d = Drawing(
        900, 470,
        "The keys came out in columns, a table puts them in rows",
        "Two drawings of the same keypad with sixteen keys. On the left the number that the program printed for each key: "
        "1, 5, 9, 13 in the top row, then 2, 6, 10, 14, then 3, 7, 11, 15 and 4, 8, 12, 16, so 1, 2, 3, 4 run down the "
        "first column. In the middle a table: number 1 is note 36, number 5 is note 37, number 9 is note 38, number 13 is note 39 and so "
        "on. On the right the note of each key after the table: 36 to 39 in the top row, 40 to 43, 44 to 47 and 48 to 51 in "
        "the bottom row. Measured on my keypad, another one may give another order.",
    )
    top = 96
    d.text(40, 74, "The number that was printed", size=16, bold=True)
    grid(d, 40, top, MEASURED, [MEASURED.index(n) for n in (1, 2, 3, 4)])
    d.text(598, 74, "The MIDI note it plays", size=16, bold=True)
    notes = [NOTES[number - 1] for number in MEASURED]
    grid(d, 598, top, notes, [notes.index(n) for n in (36, 37, 38, 39)])

    d.text(454, 74, "The table", size=16, anchor="middle", bold=True)
    for row, number in enumerate(MEASURED[:4]):
        y = top + 40 + row * 42
        d.text(396, y, str(number), size=18, anchor="end")
        d.wire((412, y - 6), (472, y - 6), kind="analog", arrow=True)
        d.text(488, y, str(NOTES[number - 1]), size=18, bold=True)
    d.text(454, top + 40 + 4 * 42, "and so on", anchor="middle", color=SOFT)

    d.text(40, 396, "Blue: 1, 2, 3, 4 run down.", size=15)
    d.text(598, 396, "Blue: 36, 37, 38, 39 run across.", size=15)
    d.text(24, 430, "How to measure it: press one key at a time, in the order in which the notes should go up.", size=15)
    d.text(24, 454, "Measured on my keypad. Another keypad, or other wiring, can give another order.", color=SOFT)
    return d

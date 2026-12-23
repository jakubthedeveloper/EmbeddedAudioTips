"""Three held keys make a fourth one appear, and a diode at every key stops it. Drawn from how a matrix works."""

from sketch import GLOW, INK, KINDS, PAPER, SOFT, Drawing

LOW_ROW = 1  # the second row is the one the program asks


def switch(d, x, y, held, kind):
    """A key in a horizontal wire, 40 wide, from x to x + 40."""
    d.parts.append(
        f'<path d="M{x:g},{y:g}L{x + 40:g},{y if held else y - 17:g}" stroke="{KINDS[kind][0]}" stroke-width="3"/>'
    )
    for end in (x, x + 40):
        d.parts.append(f'<circle cx="{end:g}" cy="{y:g}" r="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')


def band(d, *points):
    path = " ".join(f"{x:g},{y:g}" for x, y in points)
    d.parts.append(f'<polyline points="{path}" fill="none" stroke="{GLOW}" stroke-width="13" stroke-linejoin="round"/>')


def low_diode(d, start, end):
    """A diode that carries the LOW, in the colour of the way it is on."""
    before = len(d.parts)
    d.diode(start, end)
    d.parts[before] = d.parts[before].replace(INK, KINDS["analog"][0])


def matrix(d, left, diodes):
    columns = (left + 60, left + 235)
    rows = (230, 365)
    drop = 72  # a key starts this much above its row
    reach = 95  # and ends this much to the right of its column
    names = (("A", "B"), ("C", "D"))

    top = 128
    if not diodes:
        band(
            d, (columns[1], top), (columns[1], rows[0] - drop), (columns[1] + reach, rows[0] - drop),
            (columns[1] + reach, rows[0]), (columns[0] + reach, rows[0]), (columns[0] + reach, rows[0] - drop),
            (columns[0], rows[0] - drop), (columns[0], rows[1] - drop), (columns[0] + reach, rows[1] - drop),
            (columns[0] + reach, rows[1]), (left, rows[1]),
        )
    else:
        band(
            d, (columns[0], top), (columns[0], rows[1] - drop), (columns[0] + reach, rows[1] - drop),
            (columns[0] + reach, rows[1]), (left, rows[1]),
        )
    for number, y in enumerate(rows):
        d.wire((left, y), (columns[1] + reach + 15, y), kind="analog" if number == LOW_ROW or not diodes else "plain")
        d.text(left - 6, y - 10, f"row {number + 1}", bold=number == LOW_ROW)
        if number == LOW_ROW:
            d.text(left - 6, y + 22, "LOW", size=15, bold=True)
    for number, x in enumerate(columns):
        low = number == 0 or not diodes
        d.wire((x, top), (x, rows[1] - drop), kind="analog" if low else "plain")
        d.text(x, top - 26, f"column {number + 1}", anchor="middle", bold=low)
        d.text(x, top - 8, "LOW" if low else "HIGH", size=15, anchor="middle", bold=True)
    for row, y in enumerate(rows):
        for column, x in enumerate(columns):
            held = names[row][column] != "D"
            low = held if not diodes else names[row][column] in "AC"  # LOW up to the diode
            kind = "analog" if low else "plain"
            level = y - drop
            d.dot(x, level, kind="analog" if (column == 0 or not diodes) else "plain")
            d.wire((x, level), (x + 27, level), kind=kind)
            switch(d, x + 27, level, held, kind)
            d.wire((x + 67, level), (x + reach, level), kind=kind)
            if diodes and names[row][column] == "C":
                low_diode(d, (x + reach, level), (x + reach, y))
            elif diodes:
                d.diode((x + reach, level), (x + reach, y))
                if low:
                    d.wire((x + reach, level), (x + reach, (level + y) / 2 - 10), kind="analog")
            else:
                d.wire((x + reach, level), (x + reach, y), kind=kind)
            d.dot(x + reach, y, kind="analog" if row == LOW_ROW or not diodes else "plain")
            d.text(x + 47, level + 27, names[row][column], size=17, anchor="middle", bold=True)
            d.text(x + 47, level + 45, "held" if held else "open", anchor="middle", color=SOFT)


def draw():
    d = Drawing(
        900, 512,
        "Three keys held, and a fourth one appears",
        "Two drawings of the same four keys: A and B in row 1, C and D in row 2, A and C in column 1, B and D in column 2. "
        "A, B and C are held, D is open, and the program has pulled row 2 LOW. Without diodes there is a way from column 2 "
        "through B, along row 1, through A, down column 1 and through C to row 2. Column 2 is LOW and the program thinks that D is "
        "pressed. With a diode at every key, its bar pointing to the row, column 1 is still LOW through C, but the way back through A is blocked. Column 2 stays "
        "HIGH and D is not pressed. One or two held keys never make a third one.",
    )
    d.text(40, 70, "Without diodes: D looks pressed", size=16, bold=True)
    d.text(490, 70, "With a diode at every key: D is not pressed", size=16, bold=True)
    matrix(d, 40, diodes=False)
    matrix(d, 490, diodes=True)
    d.text(40, 420, "Column 2 finds a way to row 2", size=15)
    d.text(40, 441, "through B, A and C.", size=15)
    d.text(490, 420, "The diode at A lets nothing through from row 1", size=15)
    d.text(490, 441, "to column 1, so column 2 stays HIGH.", size=15)
    d.text(490, 462, "The bar of each diode points to the row.", size=15)
    d.text(24, 495, "One or two held keys never make a third one. It takes three corners of a rectangle.", color=SOFT)
    return d

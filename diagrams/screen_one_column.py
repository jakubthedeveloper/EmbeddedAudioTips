"""One column of the oscilloscope screen, dot by dot: the old line, erased, the grid repaired, the new line. Calculated."""

from screen_caught_half_way import BLACK, EDGE, GRID, GRID_Y, H, LINE, W, Link, draw_column, draw_grid, erase_column, wave
from sketch import FILLS, INK, KINDS, PAPER, SILVER, SOFT, Drawing

COLUMN = 96  # next to a vertical grid line
LEFT, COLUMNS, ROWS, CELL = COLUMN - 6, 13, 21, 15
OLD, NEW = wave(110, 1000, 0.36), wave(110, 1000, 0.23)


def states():
    """What each dot shows before the column, after the erasing, after the grid and after the drawing."""
    old_line, link = Link(), Link()
    draw_grid(old_line)
    for x in range(W):
        draw_column(old_line, OLD, x)
    shown = {(x, y): ("old", what) for _, x, y, what in old_line.log}
    for x in range(COLUMN):
        erase_column(link, OLD, x)
        draw_column(link, NEW, x)
    marks = [len(link.log)]
    erase_column(link, OLD, COLUMN)
    erased = marks[0] + sum(1 for *_, what in link.log[marks[0]:] if what == BLACK)
    marks += [erased, len(link.log)]
    draw_column(link, NEW, COLUMN)
    marks.append(len(link.log))
    pictures, done = [], 0
    for mark in marks:
        for _, x, y, what in link.log[done:mark]:
            shown[x, y] = ("new", what)
        done = mark
        pictures.append(dict(shown))
    return pictures


def draw():
    d = Drawing(
        900, 520, "One column of the screen, dot by dot",
        "Four close-ups of the same 13 by 21 dots, with a marked column in the middle. 1: the columns on the left already "
        "have the new line, the marked one and those on the right still have the old line. 2: in the marked column the piece with "
        "the old line is black, and an arrow points at the gap in the grid. 3: an arrow points at the dot of the grid that is back. 4: the new "
        "line is drawn in this column and joined to the one before it. Then the next column. The old and the new line have the same "
        "color on the real screen. The darker dots are the dim edge of the line. Drawn with the rules of the program for an example wave.",
    )
    colors = {
        ("old", LINE): SILVER, ("old", EDGE): KINDS["digital"][0], ("new", LINE): FILLS["analog"], ("new", EDGE): KINDS["analog"][0],
        ("old", GRID): SOFT, ("new", GRID): SOFT,
    }
    top_row = (OLD[COLUMN] + NEW[COLUMN]) // 2 - ROWS // 2
    captions = ("1. The old line", "2. Erase it", "3. Repair the grid", "4. Draw the new line")
    for number, (shown, caption) in enumerate(zip(states(), captions)):
        left, top = 24 + number * 219, 84
        d.text(left, 70, caption, size=16, bold=True)
        d.parts.append(f'<rect x="{left}" y="{top}" width="{COLUMNS * CELL}" height="{ROWS * CELL}" fill="{INK}"/>')
        for row in range(ROWS):
            for column in range(COLUMNS):
                color = colors.get(shown.get((LEFT + column, top_row + row)))
                if color:
                    d.parts.append(f'<rect x="{left + column * CELL + 1}" y="{top + row * CELL + 1}" width="{CELL - 2}" '
                                   f'height="{CELL - 2}" fill="{color}"/>')
        x = left + (COLUMN - LEFT) * CELL
        d.parts.append(f'<rect x="{x - 1}" y="{top - 5}" width="{CELL + 2}" height="{ROWS * CELL + 10}" fill="none" '
                       f'stroke="{KINDS["analog"][0]}" stroke-width="2.5"/>')
        if number in (1, 2):  # the one dot that differs between these two panels
            y = top + (GRID_Y[4] - top_row) * CELL
            fill = "none" if number == 1 else FILLS["digital"]
            d.parts.append(f'<rect x="{x + 1.5}" y="{y + 1.5}" width="{CELL - 3}" height="{CELL - 3}" fill="{fill}" '
                           f'stroke="{PAPER}" stroke-width="1.5"/>')
            d.parts.append(f'<path d="M{x + 30},{y - 44}L{x + 12},{y - 8}" stroke="{PAPER}" stroke-width="2"/>')
            d._arrow_head((x + 30, y - 44), (x + 10, y - 4), PAPER)
            d.text(x + 20, y - 52, "gap" if number == 1 else "dot is back", size=15, color=PAPER)
    for x, color, label in ((24, FILLS["analog"], "new line"), (150, SILVER, "old line"), (272, SOFT, "grid")):
        d.parts.append(f'<rect x="{x}" y="424" width="16" height="16" fill="{color}" stroke="{INK}"/>')
        d.text(x + 24, 437, label, size=15)
    d.text(350, 437, "On the real screen both lines have the same color.", size=15, color=SOFT)
    d.text(24, 472, "The darker dots are the dim edge of the line.", size=15, color=SOFT)
    d.text(24, 498, "Then the next column, 480 times. Drawn with the rules of my program for an example wave.", size=15, color=SOFT)
    return d

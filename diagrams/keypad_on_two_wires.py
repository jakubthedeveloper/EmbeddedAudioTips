"""A 4x4 keypad on an MCP23017, wired as in Samplotron, at the moment when row 2 is LOW and key 7 is held.

Pins from include/pins.h and src/input.cpp in Samplotron, the limits from the MCP23017 data sheet, revision D.
"""

from sketch import GLOW, INK, KINDS, PAPER, SOFT, Drawing

ROWS = (130, 185, 240, 295)
COLUMNS = (530, 620, 710, 800)
COLUMN_PINS = (340, 368, 396, 424)
CHIP_RIGHT = 420
ROW, COLUMN = 1, 2  # the row that is LOW and the column of the held key


def band(d, *points):
    path = " ".join(f"{x:g},{y:g}" for x, y in points)
    d.parts.append(f'<polyline points="{path}" fill="none" stroke="{GLOW}" stroke-width="12" stroke-linejoin="round"/>')


def draw():
    d = Drawing(
        900, 530,
        "Two wires to the ESP32, eight wires to the keypad",
        "An ESP32 is joined by two wires, SDA on GPIO23 and SCL on GPIO18, to an MCP23017 expander at address 0x27, "
        "powered from 3.3 V. The expander has eight wires to a keypad: GPB0 to GPB3 are rows 1 to 4, GPB4 to GPB7 are "
        "columns 1 to 4. At each crossing of a row and a column there is a key, numbered 1 to 16 row by row, as the program sees them. "
        "Row 2 is LOW and key 7 is held, so column 3 on GPB6 is LOW too. The other columns stay HIGH. "
        "Power the expander from 3.3 V, not 5 V, with the same ground as the ESP32. The current data sheet lists GPB7 as output only, so in a new build "
        "connect column 4 to GPA6.",
    )
    d.text(24, 60, "Rows, columns and numbers as the program sees them.", color=SOFT)
    # the lit path: GPB1, row 2, key 7, column 3, GPB6
    x, y = COLUMNS[COLUMN], ROWS[ROW]
    lit = ((CHIP_RIGHT, y), (x, y), (x, COLUMN_PINS[COLUMN]), (CHIP_RIGHT, COLUMN_PINS[COLUMN]))
    band(d, *lit)
    for number, y in enumerate(ROWS):
        d.wire((CHIP_RIGHT, y), (COLUMNS[-1] + 24, y), kind="analog" if number == ROW else "plain")
        d.text(COLUMNS[-1] + 32, y + 5, f"row {number + 1}", bold=number == ROW)
    for number, (x, y) in enumerate(zip(COLUMNS, COLUMN_PINS)):
        d.wire((x, ROWS[0] - 24), (x, y), (CHIP_RIGHT, y), kind="analog" if number == COLUMN else "plain")
        d.text(x, ROWS[0] - 33, f"column {number + 1}", anchor="middle", bold=number == COLUMN)
    for row, y in enumerate(ROWS):
        for column, x in enumerate(COLUMNS):
            held = (row, column) == (ROW, COLUMN)
            d.parts.append(
                f'<circle cx="{x}" cy="{y}" r="15" fill="{KINDS["analog"][0] if held else PAPER}" '
                f'stroke="{KINDS["analog"][0] if held else INK}" stroke-width="2"/>'
            )
            d.text(x, y + 5, str(row * 4 + column + 1), anchor="middle", bold=held, color=PAPER if held else INK)

    d.box(90, 250, 130, 190, "ESP32", kind="digital")
    d.box(330, 277, 180, 340, "", kind="analog")
    d.text(262, 262, "MCP23017", size=15, bold=True)
    d.text(262, 283, "expander", color=SOFT)
    d.text(262, 302, "address 0x27", color=SOFT)
    d.text(262, 321, "on 3.3 V", color=SOFT)
    for y, name in zip(ROWS + COLUMN_PINS, range(8)):
        d.text(CHIP_RIGHT - 10, y + 5, f"GPB{name}", anchor="end", bold=name in (1, 6))
    for y, name, pin in ((205, "SDA", "GPIO23"), (300, "SCL", "GPIO18")):
        d.wire((155, y), (240, y), kind="digital")
        d.text(197, y - 10, name, anchor="middle", bold=True)
        d.text(197, y + 20, pin, anchor="middle", color=SOFT)

    d.text(CHIP_RIGHT + 14, ROWS[ROW] - 12, "LOW", size=15, bold=True)
    d.text(CHIP_RIGHT + 14, COLUMN_PINS[COLUMN] - 8, "LOW", size=15, bold=True)
    d.text(24, 474, "The program pulls row 2 LOW. Key 7 is held, so it pulls column 3 LOW too.", size=15, bold=True)
    d.text(24, 497, "Power the expander from 3.3 V, not 5 V. It needs the same ground as the ESP32.", size=15)
    d.text(24, 519, "New build: column 4 on GPA6, because the current data sheet lists GPB7 as output only.", size=15)
    return d

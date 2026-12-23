"""A test for a fault that goes away with a computer: four ways to run the box, each with one thing more.

General knowledge, not a test from the project. The list of what a USB cable changes is in the page.
"""

from sketch import FILLS, INK, KINDS, PANEL, RULE, SOFT, TINTS, Drawing

COLUMNS = (316, 424, 532)
ROWS = (
    ("1. Its own supply", "no USB cable", (0, 0, 0), "Start here.\nThe fault should show."),
    ("2. A power bank", "in the USB socket", (1, 0, 0), "Look at the supply\nand its wires."),
    ("3. A computer", "serial monitor closed", (1, 1, 0), "Look at the ground and the\ncard wires, then the supply."),
    ("4. A computer", "serial monitor open", (1, 1, 1), "Look at what the box did\nbefore the save."),
)


def draw():
    d = Drawing(
        900, 478,
        "A test for your box: which way makes the fault go away?",
        "A test in four rows. Each way of running the box changes one thing more. 1, its own supply and no USB cable: nothing changed, start here, the fault should "
        "show. 2, a power bank in the USB socket: other power. If the fault is gone from here on, look at the supply and its wires. 3, a computer, serial monitor "
        "closed: other power and the ground of the computer. If the fault is gone from here on, look at the ground and the card wires, then the supply. 4, "
        "a computer with the serial monitor open: also a restart, on many boards. If it goes away only here, look at what the "
        "box did before the save. Unplug one supply before you connect another. Never leave both connected. First copy the card to a computer, and save several times in each way.",
    )
    for x, head in zip(COLUMNS, ("other\npower", "computer's\nground", "restart\n(often)")):
        d.text(x + 48, 66, head, size=15, anchor="middle", bold=True)
    d.text(656, 66, "If the fault is gone\nfrom this row on", size=15, bold=True)
    for number, (name, detail, changes, look) in enumerate(ROWS):
        y = 100 + number * 78
        d.parts.append(f'<rect x="24" y="{y}" width="852" height="70" rx="8" fill="{PANEL}" stroke="{RULE}"/>')
        d.text(40, y + 31, name, size=16, bold=True)
        d.text(40, y + 52, detail, color=SOFT)
        for x, changed in zip(COLUMNS, changes):
            kind = "analog" if changed else "digital"
            dash = "" if changed else f' stroke-dasharray="{KINDS["digital"][1]}"'
            d.parts.append(
                f'<rect x="{x}" y="{y + 16}" width="96" height="38" rx="5" fill="{FILLS["analog"] if changed else TINTS["digital"]}" '
                f'stroke="{KINDS[kind][0]}" stroke-width="2"{dash}/>'
            )
            d.text(x + 48, y + 40, "changed" if changed else "as before", anchor="middle", color=INK if changed else SOFT)
        d.text(656, y + (40 if "\n" not in look else 31), look, size=15)
    d.text(24, 440, "Unplug one supply before you connect another. Never leave both connected.", bold=True)
    d.text(24, 463, "First copy the card to a computer. Save several times in each way.", color=INK)
    return d

"""Where to read the clock when you measure the load of an audio program. An example with a load of 60 %."""

from sketch import FILLS, INK, KINDS, ON_FILL, SOFT, Drawing

LEFT, SLOT = 130, 245
WORK, WAIT = 0.6, 0.4


def row(d, top, title, start, result):
    d.text(24, top, title, size=16, bold=True)
    bars = top + 52
    for block in range(3):
        x = LEFT + block * SLOT
        for offset, share, label, kind in ((0, WAIT, "waits", None), (WAIT, WORK, "makes sound", "analog")):
            fill = FILLS[kind] if kind else "none"
            line = KINDS[kind or "digital"][0]
            d.parts.append(
                f'<rect x="{x + offset * SLOT + 1:g}" y="{bars}" width="{share * SLOT - 2:g}" height="38" rx="4" '
                f'fill="{fill}" stroke="{line}" stroke-width="1.5"/>'
            )
            d.text(x + (offset + share / 2) * SLOT, bars + 24, label, anchor="middle", color=INK if kind else SOFT)
    d.text(24, bars + 24, "program")
    begin, end = LEFT + SLOT + start * SLOT, LEFT + 2 * SLOT
    for x, label, anchor, shift in ((begin, "start", "start", 7), (end, "stop", "start", 7)):
        d.wire((x, bars - 24), (x, bars + 58))
        d.text(x + shift, bars - 12, label, anchor=anchor, bold=True)
    d.wire((begin, bars + 58), (end, bars + 58))
    d.text((begin + end) / 2, bars + 80, result, anchor="middle", bold=True)


def draw():
    d = Drawing(
        900, 410,
        "Read the clock around the work, not around the waiting",
        "An example program that waits for the input for 40 percent of each block and makes sound for 60 percent. "
        "Right: the clock starts after the waiting and stops when the sound is made, so it shows 60 percent. Wrong: "
        "the clock starts before the waiting, so it shows about 100 percent, as long as the program keeps up.",
    )
    d.text(24, 58, "An example, three blocks in a row", color=SOFT)
    row(d, 96, "Right: start the clock when the input is there", WAIT, "60 %, the real load")
    row(d, 262, "Wrong: start it before the waiting", 0, "about 100 %, as long as the program keeps up")
    return d

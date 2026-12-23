"""How one wrong word in the notes sent the search for a hum outside the box.

DubVoxBox docs/analog/README.md, commits 3ecb345, 3443ed3 and 37b5e76.
"""

from sketch import SOFT, Drawing


def draw():
    d = Drawing(
        900, 330,
        "One wrong word in the notes, and where it led",
        "Three rows. In the notes: input shorted, the hum is gone, so it comes from outside, so look at the mixer and its cables. "
        "Really done: output shorted, the hum is gone, but then any sound is gone, whatever makes it, so the test says nothing "
        "about the source. Done again: input shorted, the hum stays, so it comes neither from the input nor from its cable, so "
        "look inside the box, and that was right.",
    )
    rows = (
        (88, "In the notes", "digital", (("INPUT shorted", "the hum is gone"), ("It comes from outside", "not from the box"),
                                         ("Look at the mixer", "and at its cables"))),
        (178, "Really done", "plain", (("OUTPUT shorted", "the hum is gone"), ("Any sound is gone", "whatever makes it"),
                                       ("It says nothing", "about the source"))),
        (268, "Done again", "analog", (("INPUT shorted", "the hum stays"), ("Not from the input", "nor from its cable"),
                                       ("Look inside the box", "that was right"))),
    )
    for y, name, kind, boxes in rows:
        d.text(24, y + 5, name, size=15, bold=True)
        for i, (label, note) in enumerate(boxes):
            x = 240 + i * 250
            d.box(x, y, 206, 62, label, note, kind=kind)
            if i:
                d.wire((x - 147, y), (x - 103, y), kind=kind, arrow=True)
    return d
